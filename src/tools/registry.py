"""Tool registry binding each agent to its exact allowed toolset."""

from __future__ import annotations

from src.config import PipelineConfig
from src.llm_client import ToolSpec
from src.tools.academic import AcademicTools
from src.tools.github_tools import GitHubTools


class ToolRegistry:
    """Provides provider-agnostic ToolSpec lists for each pipeline agent."""

    def __init__(self, config: PipelineConfig) -> None:
        self.academic = AcademicTools(config)
        self.github = GitHubTools(config)

    def search_agent_tools(self) -> list[ToolSpec]:
        return [
            ToolSpec(
                name="search_semantic_scholar",
                description=(
                    "Search Semantic Scholar (with arXiv fallback) for academic papers matching "
                    "a semantic query. Returns titles, DOIs, authors, years, venues, abstracts, "
                    "citation counts, PDF URLs, and any GitHub links."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Academic search query"},
                        "limit": {
                            "type": "integer",
                            "description": "Maximum number of papers to return (1-30)",
                        },
                    },
                    "required": ["query"],
                },
                handler=self.academic.search_semantic_scholar,
            ),
            ToolSpec(
                name="get_citation_network",
                description=(
                    "Retrieve backward references and forward citations of a Seed Paper "
                    "using its DOI or arXiv ID."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "doi": {
                            "type": "string",
                            "description": "DOI or arXiv ID (e.g. '10.48550/arXiv.2502.16789')",
                        },
                        "limit": {
                            "type": "integer",
                            "description": "Max references and citations each (1-25)",
                        },
                    },
                    "required": ["doi"],
                },
                handler=self.academic.get_citation_network,
            ),
            ToolSpec(
                name="search_github_repos",
                description=(
                    "Search GitHub repositories matching keywords, optionally sorted by stars, "
                    "and extract arXiv paper IDs linked in their READMEs."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "keywords": {"type": "string", "description": "GitHub search keywords"},
                        "sort_by_stars": {
                            "type": "boolean",
                            "description": "Sort results by star count descending",
                        },
                        "limit": {"type": "integer", "description": "Max repositories (1-15)"},
                    },
                    "required": ["keywords"],
                },
                handler=self.github.search_github_repos,
            ),
        ]

    def score_agent_tools(self) -> list[ToolSpec]:
        return [
            ToolSpec(
                name="search_open_access_papers",
                description=(
                    "Phase 0 mandatory OA verification tool. Searches arXiv, Unpaywall, "
                    "Semantic Scholar, and CORE for legal Open Access PDFs and extracts "
                    "readable text, metadata, citation counts, and GitHub links."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "doi": {"type": "string", "description": "DOI of the paper (if known)"},
                        "title": {"type": "string", "description": "Exact title of the paper"},
                    },
                    "required": ["title"],
                },
                handler=self.academic.search_open_access_papers,
            )
        ]

    def evaluation_agent_tools(self) -> list[ToolSpec]:
        return [
            ToolSpec(
                name="search_github_repos",
                description=(
                    "Search GitHub repositories to locate the official codebase or high-star "
                    "implementation corresponding to a paper."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "keywords": {"type": "string", "description": "Paper title or repo keywords"},
                        "sort_by_stars": {"type": "boolean", "description": "Sort by stars descending"},
                        "limit": {"type": "integer", "description": "Max repositories to return"},
                    },
                    "required": ["keywords"],
                },
                handler=self.github.search_github_repos,
            ),
            ToolSpec(
                name="fetch_paper_sections",
                description=(
                    "Retrieve page-numbered text excerpts from the Open Access PDF of a paper "
                    "so audit conclusions can cite exact page numbers and verbatim snippets."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "doi": {"type": "string", "description": "Paper DOI"},
                        "title": {"type": "string", "description": "Paper title"},
                        "pdf_url": {"type": "string", "description": "Direct PDF URL if already known"},
                    },
                    "required": ["title"],
                },
                handler=self.academic.fetch_paper_sections,
            ),
            ToolSpec(
                name="inspect_github_repo",
                description=(
                    "Statically inspect a GitHub repository: file tree, dependency files "
                    "(requirements.txt, pyproject.toml, Dockerfile), prompt files, data loader "
                    "files, and line-numbered README.md."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "repo_url": {"type": "string", "description": "Full GitHub repository URL"},
                    },
                    "required": ["repo_url"],
                },
                handler=self.github.inspect_github_repo,
            ),
            ToolSpec(
                name="read_github_file",
                description=(
                    "Read a specific file from a GitHub repository with explicit line numbers "
                    "(e.g. requirements.txt, prompts/system.py, data_loader.py) for traceable evidence."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "repo_url": {"type": "string", "description": "Full GitHub repository URL"},
                        "file_path": {"type": "string", "description": "Relative path inside repo"},
                        "start_line": {"type": "integer", "description": "1-indexed start line"},
                        "end_line": {"type": "integer", "description": "1-indexed end line"},
                    },
                    "required": ["repo_url", "file_path"],
                },
                handler=self.github.read_github_file,
            ),
        ]
