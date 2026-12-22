"""Academic literature search, citation graph, and Open Access PDF tools."""

from __future__ import annotations

import io
import logging
import re
import time
import urllib.parse
import xml.etree.ElementTree as ET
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


class AcademicTools:
    """Stateless wrapper around compliant academic APIs."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.session = requests.Session()
        self.session.headers.update(
            {"User-Agent": "PaperResearchPipeline/0.1 (Academic Research Tool)"}
        )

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

    def search_semantic_scholar(self, query: str, limit: int = 15) -> dict[str, Any]:
        """Search Semantic Scholar for papers; falls back to arXiv if rate-limited."""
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
                doi = ext.get("DOI") or (f"10.48550/arXiv.{ext['ArXiv']}" if ext.get("ArXiv") else None)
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

    def search_open_access_papers(self, doi: str | None = None, title: str = "") -> dict[str, Any]:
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
            pages = self._download_and_extract_pdf_pages(pdf_url, max_pages=10)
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

    def fetch_paper_sections(
        self, doi: str | None = None, title: str = "", pdf_url: str | None = None
    ) -> dict[str, Any]:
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

        pages = self._download_and_extract_pdf_pages(resolved_pdf, max_pages=18)
        if not pages:
            return {
                "status": "extract_failed",
                "pdf_url": resolved_pdf,
                "pages": [],
                "note": "PDF URL was found but text extraction failed.",
            }

        compact_pages = [{"page": p["page"], "text": p["text"][:1600]} for p in pages[:14]]
        all_text = "\n".join(p["text"] for p in pages)
        github_links = list(dict.fromkeys(g.rstrip(".,)") for g in GITHUB_URL_RE.findall(all_text)))
        return {
            "status": "ok",
            "pdf_url": resolved_pdf,
            "total_pages_extracted": len(pages),
            "github_links_in_pdf": github_links[:5],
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

    def _download_and_extract_pdf_pages(
        self, pdf_url: str, max_pages: int = 12
    ) -> list[dict[str, Any]]:
        try:
            resp = self.session.get(pdf_url, timeout=self.config.request_timeout)
            if resp.status_code != 200 or len(resp.content) < 1024:
                return []
            reader = PdfReader(io.BytesIO(resp.content))
            pages: list[dict[str, Any]] = []
            for idx, page in enumerate(reader.pages[:max_pages], start=1):
                txt = (page.extract_text() or "").strip()
                if txt:
                    pages.append({"page": idx, "text": txt})
            return pages
        except Exception as exc:
            logger.debug("PDF extraction failed for %s: %s", pdf_url, exc)
            return []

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
