"""Tool registry binding each agent to its exact allowed toolset."""

from __future__ import annotations

from src.config import PipelineConfig
from src.llm_client import ToolSpec
from src.tools.academic import AcademicTools
from src.tools.github_tools import GitHubTools
from src.tools.report_reader import ReportReaderTools


class ToolRegistry:
    """Provides provider-agnostic ToolSpec lists for each pipeline agent."""

    def __init__(self, config: PipelineConfig) -> None:
        self.academic = AcademicTools(config)
        self.github = GitHubTools(config)
        self.report_reader = ReportReaderTools(config.project_root)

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

    def report_extract_agent_tools(self) -> list[ToolSpec]:
        return [
            ToolSpec(
                name="inspect_report_structure",
                description=(
                    "Inspect a local PDF/Markdown/TXT research report: returns total page count, "
                    "per-page heading overview, and auto-detected References section page numbers."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "file_path": {"type": "string", "description": "Path to local report file"},
                    },
                    "required": ["file_path"],
                },
                handler=self.report_reader.inspect_report_structure,
            ),
            ToolSpec(
                name="search_report_text",
                description=(
                    "Search a local research report for comma-separated keywords (e.g. "
                    "'Alpha, Factor, Multi-Agent, 因子') and return page-numbered context snippets."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "file_path": {"type": "string", "description": "Path to local report file"},
                        "keywords": {
                            "type": "string",
                            "description": "Comma-separated keywords to search",
                        },
                        "max_hits": {
                            "type": "integer",
                            "description": "Max matching snippets to return (1-25)",
                        },
                    },
                    "required": ["file_path", "keywords"],
                },
                handler=self.report_reader.search_report_text,
            ),
            ToolSpec(
                name="read_report_pages",
                description=(
                    "Read a 1-indexed page range (up to 5 pages per call) from a local research "
                    "report, ideal for reading key methodology sections and the References list."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "file_path": {"type": "string", "description": "Path to local report file"},
                        "start_page": {"type": "integer", "description": "1-indexed start page"},
                        "end_page": {"type": "integer", "description": "1-indexed end page"},
                    },
                    "required": ["file_path", "start_page", "end_page"],
                },
                handler=self.report_reader.read_report_pages,
            ),
            ToolSpec(
                name="search_semantic_scholar",
                description=(
                    "Enrich metadata (exact title, DOI/arXiv ID, authors, year, abstract, GitHub) "
                    "for external papers extracted from the research report."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "query": {"type": "string", "description": "Paper title or author+title query"},
                        "limit": {"type": "integer", "description": "Max results (1-5)"},
                    },
                    "required": ["query"],
                },
                handler=self.academic.search_semantic_scholar,
            ),
        ]

    def score_agent_tools(self) -> list[ToolSpec]:
        return [
            ToolSpec(
                name="search_open_access_papers",
                description=(
                    "Phase 0 mandatory OA verification tool. Reads `local_file_path` directly when "
                    "evaluating a local research report (`report_self`), otherwise searches arXiv, "
                    "Unpaywall, Semantic Scholar, and CORE for legal Open Access PDFs."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "doi": {"type": "string", "description": "DOI of the paper (if known)"},
                        "title": {"type": "string", "description": "Exact title of the paper"},
                        "local_file_path": {
                            "type": "string",
                            "description": "Local PDF path if evaluating a local research report itself",
                        },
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
                    "implementation corresponding to a paper (use system acronym / author / method "
                    "keywords from the body, not just the literal paper title)."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "keywords": {"type": "string", "description": "System acronym, author, or repo keywords"},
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
                    "Retrieve page-numbered text excerpts from a local research report PDF or "
                    "Open Access PDF, plus a `section_index` identifying Appendix, Prompt, "
                    "Hyperparameter, and GitHub-link pages across up to 60 pages. Pass optional "
                    "`start_page` and `end_page` (1-indexed) to read specific Appendix/Prompt pages."
                ),
                parameters={
                    "type": "object",
                    "properties": {
                        "doi": {"type": "string", "description": "Paper DOI"},
                        "title": {"type": "string", "description": "Paper title"},
                        "pdf_url": {"type": "string", "description": "Direct PDF URL if already known"},
                        "local_file_path": {
                            "type": "string",
                            "description": "Local PDF path if evaluating a local research report itself",
                        },
                        "start_page": {
                            "type": "integer",
                            "description": "Optional 1-indexed start page (e.g. for reading Appendix)",
                        },
                        "end_page": {
                            "type": "integer",
                            "description": "Optional 1-indexed end page (up to 8 pages per call)",
                        },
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
