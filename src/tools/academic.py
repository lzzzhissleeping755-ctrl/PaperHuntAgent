"""Academic literature search, citation graph, Open Access PDF, and local report PDF tools."""

from __future__ import annotations

import hashlib
import io
import json
import logging
import re
import subprocess
import sys
import tempfile
import time
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import requests
from pypdf import PdfReader

from src.config import PipelineConfig

logger = logging.getLogger(__name__)

S2_BASE = "https://api.semanticscholar.org/graph/v1"
ARXIV_API = "https://export.arxiv.org/api/query"
UNPAYWALL_BASE = "https://api.unpaywall.org/v2"
CORE_BASE = "https://api.core.ac.uk/v3"

GITHUB_URL_RE = re.compile(r"https?://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
ARXIV_ID_RE = re.compile(r"(\d{4}\.\d{4,5})(?:v\d+)?")
_PDF_DOWNLOAD_TIMEOUT_SEC = 60
_PDF_EXTRACT_TIMEOUT_SEC = 30
_PDF_EXTRACT_MAX_BYTES = 40 * 1024 * 1024  # 40 MB safety cap

_PDF_WORKER_SCRIPT = (
    "import json, sys\n"
    "from pypdf import PdfReader\n"
    "path = sys.argv[1]\n"
    "max_pages = int(sys.argv[2])\n"
    "reader = PdfReader(path)\n"
    "pages = []\n"
    "for idx, page in enumerate(reader.pages[:max_pages], start=1):\n"
    "    txt = (page.extract_text() or '').strip()\n"
    "    if txt:\n"
    "        pages.append({'page': idx, 'text': txt})\n"
    "sys.stdout.buffer.write(json.dumps(pages, ensure_ascii=False).encode('utf-8'))\n"
)


class AcademicTools:
    """Stateless wrapper around compliant academic APIs and local PDF reading."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(
            {"User-Agent": "PaperResearchPipeline/0.2 (Academic Research Tool)"}
        )
        self._pdf_cache: dict[str, list[dict[str, Any]]] = {}
        self._pdf_cache_dir = config.outputs_dir / "cache" / "pdf_text"

    def _s2_headers(self) -> dict[str, str]:
        headers: dict[str, str] = {}
        if self.config.semantic_scholar_api_key:
            headers["x-api-key"] = self.config.semantic_scholar_api_key
        return headers

    def _get_json(
        self, url: str, params: dict[str, Any] | None = None, headers: dict[str, str] | None = None
    ) -> dict[str, Any] | None:
        for attempt in range(2):
            try:
                resp = self.session.get(
                    url,
                    params=params,
                    headers=headers,
                    timeout=self.config.request_timeout,
                )
                if resp.status_code == 429 and attempt == 0:
                    time.sleep(2.0)
                    continue
                if resp.status_code == 200:
                    return resp.json()
                logger.debug("HTTP %s from %s", resp.status_code, url)
                return None
            except requests.RequestException as exc:
                logger.debug("Request error for %s: %s", url, exc)
                return None
        return None

    def _resolve_local_file(self, local_file_path: str | None) -> Path | None:
        if not local_file_path:
            return None
        p = Path(local_file_path)
        if p.exists() and p.is_file():
            return p
        rel = self.config.project_root / local_file_path
        if rel.exists() and rel.is_file():
            return rel
        return None

    def _extract_local_pages(self, path: Path, max_pages: int = 60) -> list[dict[str, Any]]:
        try:
            if path.suffix.lower() == ".pdf":
                reader = PdfReader(str(path))
                pages: list[dict[str, Any]] = []
                for idx, page in enumerate(reader.pages[:max_pages], start=1):
                    txt = (page.extract_text() or "").strip()
                    if txt:
                        pages.append({"page": idx, "text": txt})
                return pages
            raw = path.read_text(encoding="utf-8", errors="replace")
            chunk = 3000
            return [
                {"page": i + 1, "text": raw[i * chunk : (i + 1) * chunk]}
                for i in range(min(max_pages, max(1, (len(raw) + chunk - 1) // chunk)))
            ]
        except Exception as exc:
            logger.debug("Local file extraction failed for %s: %s", path, exc)
            return []

    def search_semantic_scholar(self, query: str, limit: int = 15) -> dict[str, Any]:
        limit = max(1, min(int(limit), 30))
        fields = (
            "paperId,title,abstract,year,venue,authors,externalIds,"
            "citationCount,openAccessPdf,url"
        )
        data = self._get_json(
            f"{S2_BASE}/paper/search",
            params={"query": query, "limit": limit, "fields": fields},
            headers=self._s2_headers(),
        )

        papers: list[dict[str, Any]] = []
        if data and data.get("data"):
            for item in data["data"]:
                ext = item.get("externalIds") or {}
                doi = ext.get("DOI") or (
                    f"10.48550/arXiv.{ext['ArXiv']}" if ext.get("ArXiv") else None
                )
                oa_pdf = (item.get("openAccessPdf") or {}).get("url")
                if not oa_pdf and ext.get("ArXiv"):
                    oa_pdf = f"https://arxiv.org/pdf/{ext['ArXiv']}.pdf"
                abstract = item.get("abstract") or ""
                gh_links = GITHUB_URL_RE.findall(abstract)
                papers.append(
                    {
                        "title": item.get("title", ""),
                        "doi": doi,
                        "arxiv_id": ext.get("ArXiv"),
                        "authors": [a.get("name", "") for a in (item.get("authors") or [])[:8]],
                        "year": item.get("year"),
                        "venue": item.get("venue") or ("arXiv" if ext.get("ArXiv") else "Unknown"),
                        "citation_count": item.get("citationCount", 0),
                        "abstract_snippet": abstract[:350],
                        "pdf_url": oa_pdf,
                        "github_repo": gh_links[0].rstrip(".,)") if gh_links else None,
                        "source": "semantic_scholar",
                    }
                )

        if len(papers) < max(3, limit // 2):
            arxiv_papers = self._search_arxiv(query=query, max_results=limit)
            seen_titles = {p["title"].lower().strip() for p in papers}
            for ap in arxiv_papers:
                if ap["title"].lower().strip() not in seen_titles:
                    papers.append(ap)
                    seen_titles.add(ap["title"].lower().strip())

        return {"query": query, "count": len(papers), "papers": papers[:limit]}

    def _search_arxiv(self, query: str, max_results: int = 10) -> list[dict[str, Any]]:
        try:
            resp = self.session.get(
                ARXIV_API,
                params={
                    "search_query": f"all:{query}",
                    "start": 0,
                    "max_results": max_results,
                    "sortBy": "relevance",
                    "sortOrder": "descending",
                },
                timeout=self.config.request_timeout,
            )
            if resp.status_code != 200:
                return []
            root = ET.fromstring(resp.text)
            ns = {"atom": "http://www.w3.org/2005/Atom"}
            results: list[dict[str, Any]] = []
            for entry in root.findall("atom:entry", ns):
                raw_id = (entry.findtext("atom:id", "", ns) or "").strip()
                m = ARXIV_ID_RE.search(raw_id)
                arxiv_id = m.group(1) if m else None
                title = " ".join((entry.findtext("atom:title", "", ns) or "").split())
                abstract = " ".join((entry.findtext("atom:summary", "", ns) or "").split())
                published = entry.findtext("atom:published", "", ns) or ""
                year = int(published[:4]) if published[:4].isdigit() else None
                authors = [
                    (a.findtext("atom:name", "", ns) or "").strip()
                    for a in entry.findall("atom:author", ns)
                ]
                gh_links = GITHUB_URL_RE.findall(abstract)
                results.append(
                    {
                        "title": title,
                        "doi": f"10.48550/arXiv.{arxiv_id}" if arxiv_id else None,
                        "arxiv_id": arxiv_id,
                        "authors": authors[:8],
                        "year": year,
                        "venue": "arXiv",
                        "citation_count": None,
                        "abstract_snippet": abstract[:350],
                        "pdf_url": f"https://arxiv.org/pdf/{arxiv_id}.pdf" if arxiv_id else None,
                        "github_repo": gh_links[0].rstrip(".,)") if gh_links else None,
                        "source": "arxiv",
                    }
                )
            return results
        except Exception as exc:
            logger.debug("arXiv search failed: %s", exc)
            return []

    def get_citation_network(self, doi: str, limit: int = 15) -> dict[str, Any]:
        limit = max(1, min(int(limit), 25))
        paper_id = self._normalize_s2_paper_id(doi)
        fields = (
            "title,year,venue,"
            "references.title,references.year,references.venue,references.authors,"
            "references.externalIds,references.abstract,"
            "citations.title,citations.year,citations.venue,citations.authors,"
            "citations.externalIds,citations.abstract"
        )
        data = self._get_json(
            f"{S2_BASE}/paper/{urllib.parse.quote(paper_id, safe=':')}",
            params={"fields": fields},
            headers=self._s2_headers(),
        )
        if not data:
            return {"doi": doi, "status": "not_found", "references": [], "citations": []}

        def _fmt(items: list[dict[str, Any]] | None) -> list[dict[str, Any]]:
            out = []
            for it in (items or [])[:limit]:
                if not it or not it.get("title"):
                    continue
                ext = it.get("externalIds") or {}
                item_doi = ext.get("DOI") or (
                    f"10.48550/arXiv.{ext['ArXiv']}" if ext.get("ArXiv") else None
                )
                out.append(
                    {
                        "title": it.get("title"),
                        "doi": item_doi,
                        "year": it.get("year"),
                        "venue": it.get("venue") or "Unknown",
                        "authors": [a.get("name", "") for a in (it.get("authors") or [])[:6]],
                        "abstract_snippet": (it.get("abstract") or "")[:250],
                    }
                )
            return out

        return {
            "seed_title": data.get("title"),
            "seed_year": data.get("year"),
            "references": _fmt(data.get("references")),
            "citations": _fmt(data.get("citations")),
        }

    def search_open_access_papers(
        self,
        doi: str | None = None,
        title: str = "",
        local_file_path: str | None = None,
    ) -> dict[str, Any]:
        """Phase 0 OA check: reads local research report PDF directly when provided, else queries OA APIs."""
        local_path = self._resolve_local_file(local_file_path)
        if local_path is not None:
            pages = self._extract_local_pages(local_path, max_pages=40)
            if pages:
                joined = "\n\n".join(f"[Page {p['page']}]\n{p['text']}" for p in pages)
                github_links = list(
                    dict.fromkeys(g.rstrip(".,)") for g in GITHUB_URL_RE.findall(joined))
                )
                return {
                    "status": "found",
                    "source": "Local Research Report PDF",
                    "pdf_url": str(local_path),
                    "github_links": github_links[:5],
                    "metadata": {"title": title or local_path.stem, "doi": doi},
                    "abstract": joined[:1200],
                    "text_excerpt": joined[:12000],
                }

        pdf_url: str | None = None
        source: str | None = None
        metadata: dict[str, Any] = {"title": title, "doi": doi}
        abstract_text = ""

        arxiv_id = self._extract_arxiv_id(doi or "")
        if arxiv_id:
            pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
            source = "arXiv"

        s2_paper = self._lookup_s2_paper(doi=doi, title=title)
        if s2_paper:
            ext = s2_paper.get("externalIds") or {}
            metadata.update(
                {
                    "title": s2_paper.get("title") or title,
                    "doi": ext.get("DOI") or doi,
                    "arxiv_id": ext.get("ArXiv") or arxiv_id,
                    "year": s2_paper.get("year"),
                    "venue": s2_paper.get("venue"),
                    "citation_count": s2_paper.get("citationCount"),
                    "authors": [a.get("name", "") for a in (s2_paper.get("authors") or [])[:10]],
                }
            )
            abstract_text = s2_paper.get("abstract") or ""
            oa_info = s2_paper.get("openAccessPdf") or {}
            if not pdf_url and oa_info.get("url"):
                pdf_url = oa_info["url"]
                source = "Semantic Scholar OA"
            if not pdf_url and ext.get("ArXiv"):
                pdf_url = f"https://arxiv.org/pdf/{ext['ArXiv']}.pdf"
                source = "arXiv"

        if not pdf_url and doi and self.config.unpaywall_email and not doi.startswith("10.48550/arXiv"):
            up_data = self._get_json(
                f"{UNPAYWALL_BASE}/{urllib.parse.quote(doi, safe='')}",
                params={"email": self.config.unpaywall_email},
            )
            if up_data and up_data.get("is_oa"):
                best = up_data.get("best_oa_location") or {}
                pdf_url = best.get("url_for_pdf") or best.get("url")
                if pdf_url:
                    source = "Unpaywall OA"

        if not pdf_url and title:
            arxiv_hits = self._search_arxiv(query=f'"{title}"', max_results=3)
            for hit in arxiv_hits:
                if self._titles_match(title, hit["title"]) and hit.get("pdf_url"):
                    pdf_url = hit["pdf_url"]
                    source = "arXiv"
                    if not abstract_text:
                        abstract_text = hit.get("abstract_snippet", "")
                    break

        if not pdf_url and title and self.config.core_api_key:
            core_data = self._get_json(
                f"{CORE_BASE}/search/works",
                params={"q": title, "limit": 3},
                headers={"Authorization": f"Bearer {self.config.core_api_key}"},
            )
            for hit in (core_data or {}).get("results") or []:
                if hit.get("downloadUrl") and self._titles_match(title, hit.get("title", "")):
                    pdf_url = hit["downloadUrl"]
                    source = "CORE OA"
                    break

        pdf_excerpt = ""
        github_links: list[str] = []
        if pdf_url:
            pages = self._download_and_extract_pdf_pages(pdf_url, max_pages=40)
            if pages:
                joined = "\n\n".join(f"[Page {p['page']}]\n{p['text']}" for p in pages)
                pdf_excerpt = joined[:12000]
                github_links = list(dict.fromkeys(GITHUB_URL_RE.findall(joined)))

        if abstract_text:
            for link in GITHUB_URL_RE.findall(abstract_text):
                clean = link.rstrip(".,)")
                if clean not in github_links:
                    github_links.append(clean)

        if pdf_url and (pdf_excerpt or abstract_text):
            return {
                "status": "found",
                "source": source or "Open Access",
                "pdf_url": pdf_url,
                "github_links": [g.rstrip(".,)") for g in github_links[:5]],
                "metadata": metadata,
                "abstract": abstract_text,
                "text_excerpt": pdf_excerpt or abstract_text,
            }

        status = "paywalled_only" if (s2_paper or doi) else "not_found"
        return {
            "status": status,
            "source": None,
            "pdf_url": None,
            "available_metadata": metadata,
            "abstract": abstract_text[:500] if abstract_text else "",
        }

    @staticmethod
    def _build_section_index(pages: list[dict[str, Any]]) -> dict[str, Any]:
        """Scan all extracted pages to locate Appendix, Prompt, Hyperparameter, and GitHub pages."""
        appendix_pages: list[int] = []
        prompt_pages: list[int] = []
        hyperparam_pages: list[int] = []
        github_pages: list[int] = []

        for p in pages:
            num = p["page"]
            low = p["text"].lower()
            if re.search(r"\bappendix\b|附录|supplementary", low):
                appendix_pages.append(num)
            if re.search(r"\bprompt\b|system prompt|instruction template|提示词", low):
                prompt_pages.append(num)
            if re.search(r"hyperparameter|implementation detail|temperature|max_round|超参数", low):
                hyperparam_pages.append(num)
            if "github.com/" in low:
                github_pages.append(num)

        return {
            "total_pages": len(pages),
            "appendix_pages": appendix_pages[:12],
            "prompt_pages": prompt_pages[:12],
            "hyperparameter_pages": hyperparam_pages[:12],
            "github_pages": github_pages[:10],
        }

    @classmethod
    def _select_pages_for_response(
        cls,
        pages: list[dict[str, Any]],
        section_index: dict[str, Any],
        start_page: int | None = None,
        end_page: int | None = None,
    ) -> list[dict[str, Any]]:
        """Return explicit page range if requested, else front pages + auto-detected Appendix/Prompt/GitHub pages."""
        if start_page is not None or end_page is not None:
            sp = max(1, int(start_page or 1))
            ep = min(len(pages), int(end_page or (sp + 7)))
            if ep - sp + 1 > 8:
                ep = sp + 7
            return [
                {"page": p["page"], "text": p["text"][:2500]}
                for p in pages
                if sp <= p["page"] <= ep
            ]

        selected_nums: list[int] = [p["page"] for p in pages[:8]]
        priority_late = (
            section_index["github_pages"]
            + section_index["prompt_pages"]
            + section_index["appendix_pages"]
            + section_index["hyperparameter_pages"]
        )
        for num in priority_late:
            if num not in selected_nums:
                selected_nums.append(num)
            if len(selected_nums) >= 14:
                break
        selected_set = set(selected_nums)
        return [
            {"page": p["page"], "text": p["text"][:1600]}
            for p in pages
            if p["page"] in selected_set
        ]

    def fetch_paper_sections(
        self,
        doi: str | None = None,
        title: str = "",
        pdf_url: str | None = None,
        local_file_path: str | None = None,
        start_page: int | None = None,
        end_page: int | None = None,
    ) -> dict[str, Any]:
        """Fetch page-numbered text & section index from a local report PDF or Open Access PDF (up to 60 pages)."""
        local_path = self._resolve_local_file(local_file_path)
        if local_path is not None:
            pages = self._extract_local_pages(local_path, max_pages=60)
            if pages:
                all_text = "\n".join(p["text"] for p in pages)
                github_links = list(
                    dict.fromkeys(g.rstrip(".,)") for g in GITHUB_URL_RE.findall(all_text))
                )
                section_index = self._build_section_index(pages)
                compact_pages = self._select_pages_for_response(
                    pages, section_index, start_page=start_page, end_page=end_page
                )
                return {
                    "status": "ok",
                    "pdf_url": str(local_path),
                    "total_pages_extracted": len(pages),
                    "section_index": section_index,
                    "github_links_in_pdf": github_links[:10],
                    "pages": compact_pages,
                }

        resolved_pdf = pdf_url
        if not resolved_pdf:
            oa = self.search_open_access_papers(doi=doi, title=title)
            resolved_pdf = oa.get("pdf_url")
            if not resolved_pdf:
                return {
                    "status": "not_found",
                    "pdf_url": None,
                    "pages": [],
                    "note": "No open-access PDF available for page-level static inspection.",
                }

        pages = self._download_and_extract_pdf_pages(resolved_pdf, max_pages=60)
        if not pages:
            return {
                "status": "extract_failed",
                "pdf_url": resolved_pdf,
                "pages": [],
                "note": "PDF URL was found but text extraction failed.",
            }

        all_text = "\n".join(p["text"] for p in pages)
        github_links = list(dict.fromkeys(g.rstrip(".,)") for g in GITHUB_URL_RE.findall(all_text)))
        section_index = self._build_section_index(pages)
        compact_pages = self._select_pages_for_response(
            pages, section_index, start_page=start_page, end_page=end_page
        )
        return {
            "status": "ok",
            "pdf_url": resolved_pdf,
            "total_pages_extracted": len(pages),
            "section_index": section_index,
            "github_links_in_pdf": github_links[:10],
            "pages": compact_pages,
        }

    def _lookup_s2_paper(self, doi: str | None, title: str) -> dict[str, Any] | None:
        fields = "title,abstract,year,venue,authors,externalIds,citationCount,openAccessPdf"
        if doi:
            pid = self._normalize_s2_paper_id(doi)
            data = self._get_json(
                f"{S2_BASE}/paper/{urllib.parse.quote(pid, safe=':')}",
                params={"fields": fields},
                headers=self._s2_headers(),
            )
            if data and data.get("title"):
                return data
        if title:
            search = self._get_json(
                f"{S2_BASE}/paper/search",
                params={"query": title, "limit": 3, "fields": fields},
                headers=self._s2_headers(),
            )
            for item in (search or {}).get("data") or []:
                if self._titles_match(title, item.get("title", "")):
                    return item
        return None

    @classmethod
    def _normalize_pdf_cache_key(cls, pdf_url: str) -> str:
        clean = pdf_url.strip()
        if "arxiv.org/pdf/" in clean.lower():
            m = ARXIV_ID_RE.search(clean)
            if m:
                return f"arxiv:{m.group(1)}"
        return f"url:{clean}"

    def _pdf_cache_path(self, key: str) -> Path:
        digest = hashlib.sha256(key.encode("utf-8")).hexdigest()[:20]
        return self._pdf_cache_dir / f"{digest}.json"

    def _load_pdf_cache(self, key: str) -> list[dict[str, Any]] | None:
        if key in self._pdf_cache:
            return self._pdf_cache[key]
        path = self._pdf_cache_path(key)
        if not path.exists():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if isinstance(data, list):
                self._pdf_cache[key] = data
                return data
        except Exception:
            return None
        return None

    def _save_pdf_cache(self, key: str, pages: list[dict[str, Any]]) -> None:
        self._pdf_cache[key] = pages
        try:
            self._pdf_cache_dir.mkdir(parents=True, exist_ok=True)
            self._pdf_cache_path(key).write_text(
                json.dumps(pages, ensure_ascii=False), encoding="utf-8"
            )
        except Exception as exc:
            logger.debug("Could not persist PDF cache for %s: %s", key, exc)

    def _extract_pdf_file_with_timeout(
        self, pdf_path: Path, max_pages: int, timeout_s: int = _PDF_EXTRACT_TIMEOUT_SEC
    ) -> list[dict[str, Any]]:
        """Run pypdf extraction in an isolated subprocess so hung PDFs are killed cleanly."""
        try:
            proc = subprocess.run(
                [sys.executable, "-c", _PDF_WORKER_SCRIPT, str(pdf_path), str(max_pages)],
                capture_output=True,
                timeout=timeout_s,
                check=False,
            )
        except subprocess.TimeoutExpired:
            logger.warning(
                "PDF text extraction timed out after %ds for %s; skipping PDF body.",
                timeout_s,
                pdf_path.name,
            )
            return []
        except Exception as exc:
            logger.warning("PDF subprocess extraction failed for %s: %s", pdf_path.name, exc)
            return []

        if proc.returncode != 0 or not proc.stdout:
            return []
        try:
            data = json.loads(proc.stdout.decode("utf-8", errors="replace"))
            return data if isinstance(data, list) else []
        except Exception:
            return []

    def _download_and_extract_pdf_pages(
        self, pdf_url: str, max_pages: int = 60
    ) -> list[dict[str, Any]]:
        key = self._normalize_pdf_cache_key(pdf_url)
        cached = self._load_pdf_cache(key)
        if cached is not None:
            logger.info("  [PDF Cache Hit] %s (%d pages)", key, len(cached))
            return cached[:max_pages]

        extract_cap = max(max_pages, 60)
        tmp_path: Path | None = None
        try:
            logger.info("  [PDF] Downloading %s ...", pdf_url)
            dl_start = time.monotonic()
            with self.session.get(
                pdf_url, timeout=(10, 15), stream=True
            ) as resp:
                if resp.status_code != 200:
                    return []
                total = 0
                with tempfile.NamedTemporaryFile(suffix=".pdf", delete=False) as tf:
                    tmp_path = Path(tf.name)
                    for chunk in resp.iter_content(chunk_size=65536):
                        if time.monotonic() - dl_start > _PDF_DOWNLOAD_TIMEOUT_SEC:
                            logger.warning(
                                "  [PDF] Download exceeded %ds wall-clock limit (%.1f MB so far): %s; skipping.",
                                _PDF_DOWNLOAD_TIMEOUT_SEC,
                                total / (1024 * 1024),
                                pdf_url,
                            )
                            return []
                        if not chunk:
                            continue
                        total += len(chunk)
                        if total > _PDF_EXTRACT_MAX_BYTES:
                            logger.warning(
                                "  [PDF] Exceeded %d MB safety limit: %s; skipping.",
                                _PDF_EXTRACT_MAX_BYTES // (1024 * 1024),
                                pdf_url,
                            )
                            return []
                        tf.write(chunk)
                if total < 1024:
                    return []

            logger.info(
                "  [PDF] Downloaded %.1f MB in %.1fs; extracting text ...",
                total / (1024 * 1024),
                time.monotonic() - dl_start,
            )
            pages = self._extract_pdf_file_with_timeout(
                tmp_path, max_pages=extract_cap, timeout_s=_PDF_EXTRACT_TIMEOUT_SEC
            )
            if pages:
                self._save_pdf_cache(key, pages)
            return pages[:max_pages]
        except Exception as exc:
            logger.warning("PDF download/extraction failed for %s: %s", pdf_url, exc)
            return []
        finally:
            if tmp_path is not None:
                try:
                    tmp_path.unlink(missing_ok=True)
                except Exception:
                    pass

    @staticmethod
    def _extract_arxiv_id(text: str) -> str | None:
        if "arxiv" not in text.lower() and not re.match(r"^\d{4}\.\d{4,5}", text.strip()):
            return None
        m = ARXIV_ID_RE.search(text)
        return m.group(1) if m else None

    @classmethod
    def _normalize_s2_paper_id(cls, identifier: str) -> str:
        clean = identifier.strip()
        arxiv_id = cls._extract_arxiv_id(clean)
        if arxiv_id and "10.48550/arXiv" in clean:
            return f"ARXIV:{arxiv_id}"
        if clean.lower().startswith("arxiv:"):
            return f"ARXIV:{clean.split(':', 1)[1]}"
        if clean.startswith("10."):
            return f"DOI:{clean}"
        return clean

    @staticmethod
    def _titles_match(a: str, b: str) -> bool:
        norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
        ta, tb = set(norm(a).split()), set(norm(b).split())
        if not ta or not tb:
            return False
        overlap = len(ta & tb) / max(1, min(len(ta), len(tb)))
        return overlap >= 0.7
