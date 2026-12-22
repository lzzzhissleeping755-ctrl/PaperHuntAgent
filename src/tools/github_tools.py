"""GitHub repository search and static inspection tools."""

from __future__ import annotations

import base64
import logging
import re
from typing import Any
from urllib.parse import urlparse

import requests

from src.config import PipelineConfig

logger = logging.getLogger(__name__)

GH_API = "https://api.github.com"
ARXIV_LINK_RE = re.compile(r"https?://arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?")

KEY_CONFIG_FILES = {
    "requirements.txt",
    "pyproject.toml",
    "environment.yml",
    "environment.yaml",
    "setup.py",
    "dockerfile",
    "docker-compose.yml",
    "readme.md",
}


class GitHubTools:
    """Read-only GitHub REST API wrapper for static repo inspection."""

    def __init__(self, config: PipelineConfig) -> None:
        self.config = config
        self.session = requests.Session()
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "PaperResearchPipeline/0.1",
        }
        if config.github_token:
            headers["Authorization"] = f"Bearer {config.github_token}"
        self.session.headers.update(headers)

    def _get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        try:
            resp = self.session.get(
                f"{GH_API}{path}",
                params=params,
                timeout=self.config.request_timeout,
            )
            if resp.status_code == 200:
                return resp.json()
            logger.debug("GitHub API %s -> HTTP %s", path, resp.status_code)
            return None
        except requests.RequestException as exc:
            logger.debug("GitHub request error for %s: %s", path, exc)
            return None

    @staticmethod
    def _parse_owner_repo(repo_url: str) -> tuple[str, str] | None:
        parsed = urlparse(repo_url.strip())
        parts = [p for p in parsed.path.strip("/").split("/") if p]
        if len(parts) >= 2:
            return parts[0], parts[1].removesuffix(".git")
        return None

    def search_github_repos(
        self, keywords: str, sort_by_stars: bool = True, limit: int = 8
    ) -> dict[str, Any]:
        limit = max(1, min(int(limit), 15))
        params: dict[str, Any] = {"q": keywords, "per_page": limit}
        if sort_by_stars:
            params["sort"] = "stars"
            params["order"] = "desc"

        data = self._get("/search/repositories", params=params)
        if not data:
            return {"keywords": keywords, "count": 0, "repos": []}

        repos: list[dict[str, Any]] = []
        for idx, item in enumerate(data.get("items") or []):
            full_name = item.get("full_name", "")
            repo_info: dict[str, Any] = {
                "full_name": full_name,
                "repo_url": item.get("html_url"),
                "stars": item.get("stargazers_count", 0),
                "forks": item.get("forks_count", 0),
                "language": item.get("language"),
                "updated_at": item.get("updated_at"),
                "description": item.get("description") or "",
                "arxiv_ids_in_readme": [],
            }
            if idx < 3 and full_name:
                readme_text = self._fetch_readme_raw(full_name)
                if readme_text:
                    repo_info["arxiv_ids_in_readme"] = list(
                        dict.fromkeys(ARXIV_LINK_RE.findall(readme_text))
                    )[:3]
            repos.append(repo_info)

        return {"keywords": keywords, "count": len(repos), "repos": repos}

    def inspect_github_repo(self, repo_url: str) -> dict[str, Any]:
        parsed = self._parse_owner_repo(repo_url)
        if not parsed:
            return {"status": "invalid_url", "repo_url": repo_url}

        owner, repo = parsed
        meta = self._get(f"/repos/{owner}/{repo}")
        if not meta:
            return {"status": "not_found", "repo_url": repo_url}

        default_branch = meta.get("default_branch", "main")
        tree_data = self._get(
            f"/repos/{owner}/{repo}/git/trees/{default_branch}",
            params={"recursive": "1"},
        )
        all_paths = [
            node["path"]
            for node in (tree_data or {}).get("tree", [])
            if node.get("type") == "blob"
        ]

        config_files = [p for p in all_paths if p.lower().split("/")[-1] in KEY_CONFIG_FILES]
        prompt_files = [p for p in all_paths if "prompt" in p.lower()][:20]
        data_files = [
            p
            for p in all_paths
            if any(k in p.lower() for k in ("data_loader", "dataloader", "dataset", "fetch_data", "market"))
        ][:20]

        readme_raw = self._fetch_readme_raw(f"{owner}/{repo}")
        numbered_readme = self._number_lines(readme_raw, start=1, end=180) if readme_raw else ""

        return {
            "status": "found",
            "repo_url": meta.get("html_url", repo_url),
            "stars": meta.get("stargazers_count", 0),
            "default_branch": default_branch,
            "updated_at": meta.get("updated_at"),
            "license": (meta.get("license") or {}).get("spdx_id"),
            "total_files": len(all_paths),
            "top_level_sample": all_paths[:45],
            "dependency_and_config_files": config_files[:15],
            "prompt_related_files": prompt_files,
            "data_loader_related_files": data_files,
            "readme_excerpt_numbered": numbered_readme[:7500],
        }

    def read_github_file(
        self, repo_url: str, file_path: str, start_line: int = 1, end_line: int = 150
    ) -> dict[str, Any]:
        parsed = self._parse_owner_repo(repo_url)
        if not parsed:
            return {"status": "invalid_url", "repo_url": repo_url}

        owner, repo = parsed
        clean_path = file_path.lstrip("/")
        data = self._get(f"/repos/{owner}/{repo}/contents/{clean_path}")
        if not data or not isinstance(data, dict) or "content" not in data:
            return {"status": "not_found", "repo_url": repo_url, "file_path": clean_path}

        try:
            decoded = base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        except Exception as exc:
            return {"status": "decode_error", "error": str(exc)}

        start_line = max(1, int(start_line))
        end_line = max(start_line, min(int(end_line), start_line + 250))
        numbered = self._number_lines(decoded, start=start_line, end=end_line)
        return {
            "status": "ok",
            "file_path": clean_path,
            "line_range": f"Lines {start_line}-{end_line}",
            "content": numbered[:9000],
        }

    def _fetch_readme_raw(self, full_name: str) -> str:
        data = self._get(f"/repos/{full_name}/readme")
        if not data or "content" not in data:
            return ""
        try:
            return base64.b64decode(data["content"]).decode("utf-8", errors="replace")
        except Exception:
            return ""

    @staticmethod
    def _number_lines(text: str, start: int = 1, end: int = 150) -> str:
        lines = text.splitlines()
        sliced = lines[start - 1 : end]
        return "\n".join(f"L{idx}: {line}" for idx, line in enumerate(sliced, start=start))
