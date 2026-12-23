"""Local research report (PDF / Markdown / TXT) static reading tools for ReportExtractAgent."""

from __future__ import annotations

import logging
import re
from pathlib import Path
from typing import Any

from pypdf import PdfReader

logger = logging.getLogger(__name__)

REF_HEADING_RE = re.compile(
    r"(?:^|\n)\s*(?:\d+\.?\s*)?(?:references|bibliography|参考文献|引用文献|主要参考文献)\b",
    re.IGNORECASE,
)


class ReportReaderTools:
    """Page-indexed reader for local research reports (primarily PDF)."""

    def __init__(self, project_root: Path) -> None:
        self.project_root = project_root
        self._page_cache: dict[str, list[str]] = {}

    def _resolve_path(self, file_path: str) -> Path:
        p = Path(file_path)
        if not p.is_absolute():
            candidate = self.project_root / p
            if candidate.exists():
                return candidate
        return p

    def _load_pages(self, file_path: str) -> tuple[Path, list[str]]:
        resolved = self._resolve_path(file_path)
        key = str(resolved.resolve())
        if key in self._page_cache:
            return resolved, self._page_cache[key]

        if not resolved.exists():
            raise FileNotFoundError(f"Report file not found: {resolved}")

        suffix = resolved.suffix.lower()
        pages: list[str] = []
        if suffix == ".pdf":
            reader = PdfReader(str(resolved))
            for page in reader.pages:
                pages.append((page.extract_text() or "").strip())
        elif suffix in (".md", ".txt", ".rst"):
            raw = resolved.read_text(encoding="utf-8", errors="replace")
            chunk_size = 3000
            pages = [raw[i : i + chunk_size] for i in range(0, max(1, len(raw)), chunk_size)]
        else:
            raise ValueError(
                f"Unsupported report format '{suffix}'. Supported: .pdf, .md, .txt"
            )

        self._page_cache[key] = pages
        return resolved, pages

    def inspect_report_structure(self, file_path: str) -> dict[str, Any]:
        """Return total page count, first-line headings per page, and detected References pages."""
        resolved, pages = self._load_pages(file_path)
        ref_pages: list[int] = []
        page_previews: list[dict[str, Any]] = []

        for idx, text in enumerate(pages, start=1):
            if REF_HEADING_RE.search(text):
                ref_pages.append(idx)
            first_lines = [ln.strip() for ln in text.splitlines() if ln.strip()][:3]
            page_previews.append(
                {
                    "page": idx,
                    "char_count": len(text),
                    "top_lines": " | ".join(first_lines)[:180],
                }
            )

        return {
            "file_name": resolved.name,
            "file_path": str(resolved),
            "total_pages": len(pages),
            "detected_reference_pages": ref_pages,
            "page_overview": page_previews[:60],
        }

    def search_report_text(
        self, file_path: str, keywords: str, max_hits: int = 12
    ) -> dict[str, Any]:
        """Search report text for one or more comma/semicolon-separated keywords, returning page snippets."""
        resolved, pages = self._load_pages(file_path)
        max_hits = max(1, min(int(max_hits), 25))
        terms = [t.strip() for t in re.split(r"[,;|]+", keywords) if t.strip()]
        if not terms:
            terms = [keywords.strip()]

        hits: list[dict[str, Any]] = []
        for idx, text in enumerate(pages, start=1):
            lower_text = text.lower()
            for term in terms:
                pos = lower_text.find(term.lower())
                if pos != -1:
                    start = max(0, pos - 140)
                    end = min(len(text), pos + len(term) + 220)
                    snippet = " ".join(text[start:end].split())
                    hits.append(
                        {
                            "page": idx,
                            "matched_term": term,
                            "snippet": snippet,
                        }
                    )
                    if len(hits) >= max_hits:
                        return {
                            "file_name": resolved.name,
                            "keywords": terms,
                            "hit_count": len(hits),
                            "hits": hits,
                        }

        return {
            "file_name": resolved.name,
            "keywords": terms,
            "hit_count": len(hits),
            "hits": hits,
        }

    def read_report_pages(
        self, file_path: str, start_page: int = 1, end_page: int = 3
    ) -> dict[str, Any]:
        """Read a range of 1-indexed pages (capped at 5 pages per call to protect context)."""
        resolved, pages = self._load_pages(file_path)
        total = len(pages)
        start = max(1, min(int(start_page), total))
        end = max(start, min(int(end_page), start + 4, total))

        result_pages = [
            {"page": p, "text": pages[p - 1][:3500]} for p in range(start, end + 1)
        ]
        return {
            "file_name": resolved.name,
            "total_pages": total,
            "returned_range": f"{start}-{end}",
            "pages": result_pages,
        }
