"""Pydantic data contracts for all agents, orchestrator outputs, and logs."""

from __future__ import annotations

from typing import Any, Literal
from pydantic import AliasChoices, BaseModel, Field, model_validator


class SeedPaper(BaseModel):
    title: str
    doi: str | None = None
    arxiv_id: str | None = None


class PipelineInput(BaseModel):
    mode: Literal["search", "report", "hybrid"] = "search"
    user_query: str = (
        "Multi-agent AI system for alpha factor mining and discovery in quantitative trading"
    )
    seed_paper: SeedPaper | None = None
    report_paths: list[str] = Field(default_factory=list)
    max_papers: int = Field(default=10, ge=1, le=50)

    @model_validator(mode="after")
    def validate_mode_inputs(self) -> "PipelineInput":
        if self.mode in ("report", "hybrid") and not self.report_paths:
            raise ValueError(
                f"mode='{self.mode}' requires at least one file path in `report_paths`."
            )
        return self


class PaperCandidate(BaseModel):
    title: str
    doi: str | None = None
    authors: list[str] = Field(default_factory=list)
    year: int | None = None
    venue: str = "Unknown"
    abstract_snippet: str = ""
    discovery_method: str = "semantic_search"
    github_repo: str | None = None
    pdf_url: str | None = None
    local_file_path: str | None = None
    source_report: str | None = None
    report_context: str | None = None


class BaseScores(BaseModel):
    A: int = Field(ge=0, le=25)
    B: int = Field(ge=0, le=25)
    C: int = Field(ge=0, le=20)
    D: int = Field(ge=0, le=15)
    E: int = Field(ge=0, le=15)
    base_total: int = 0

    @model_validator(mode="after")
    def verify_base_total(self) -> "BaseScores":
        computed = self.A + self.B + self.C + self.D + self.E
        self.base_total = min(100, max(0, computed))
        return self


class RelevanceAssessment(BaseModel):
    coefficient: float = Field(ge=0.0, le=1.0)
    reason: str


class PaperScoreAccessible(BaseModel):
    access_status: Literal["accessible"] = "accessible"
    access_source: str = "Open Access"
    base_scores: BaseScores
    relevance: RelevanceAssessment
    final_score: int = 0
    top_strength: str
    top_weakness: str
    discovered_pdf_url: str | None = None
    discovered_github_repo: str | None = None

    @model_validator(mode="after")
    def verify_final_score(self) -> "PaperScoreAccessible":
        computed = min(100, max(0, round(self.base_scores.base_total * self.relevance.coefficient)))
        self.final_score = int(computed)
        return self


class PaperScoreInaccessible(BaseModel):
    access_status: Literal["restricted_or_missing"] = "restricted_or_missing"
    scoring_aborted: bool = True
    available_metadata: dict[str, Any] = Field(default_factory=dict)
    missing_critical_info: list[str] = Field(default_factory=list)
    fallback_action: str = "Manually obtain the PDF via institutional access."


PaperScoreResult = PaperScoreAccessible | PaperScoreInaccessible


class EvidenceItem(BaseModel):
    source: str
    location: str
    snippet: str


class AuditDimension(BaseModel):
    dimension: str
    conclusion: str
    evidence_chain: list[EvidenceItem] = Field(default_factory=list)


class EvaluationReport(BaseModel):
    paper_title: str
    usability_status: Literal["usable", "prompts_only", "unusable"] = "usable"
    repo_status: Literal["found", "not_found"]
    repo_url: str | None = None
    quality_score: int = Field(ge=0, le=100)
    feasibility_score: int = Field(
        ge=0,
        le=100,
        validation_alias=AliasChoices("feasibility_score", "overall_feasibility_score"),
    )
    audit_dimensions: list[AuditDimension] = Field(default_factory=list)
    critical_blockers: list[str] = Field(default_factory=list)
    adaptation_effort_estimate: str = ""
    reproduction_cost_estimate: str = ""
    lookahead_bias_risk: str = ""


class RankingEntry(BaseModel):
    rank: int
    title: str
    doi: str | None = None
    year: int | None = None
    venue: str = ""
    discovery_method: str = ""
    source_report: str | None = None
    quality_score: int
    feasibility_score: int
    combined_score: int
    repo_status: str
    repo_url: str | None = None
    top_strength: str = ""
    top_weakness: str = ""
    critical_blockers: list[str] = Field(default_factory=list)
    reproduction_cost_estimate: str = ""
    lookahead_bias_risk: str = ""


class FinalReport(BaseModel):
    run_id: str
    created_at: str
    mode: str = "search"
    user_query: str
    seed_paper: SeedPaper | None = None
    report_paths: list[str] = Field(default_factory=list)
    weights_version: str
    weights_used: dict[str, float]
    ranking: list[RankingEntry] = Field(default_factory=list)
    reports: list[dict[str, Any]] = Field(default_factory=list)
    scores: list[dict[str, Any]] = Field(default_factory=list)
    inaccessible: list[dict[str, Any]] = Field(default_factory=list)
    summary: str = ""
    log_file: str | None = None
    trace_file: str | None = None


class RunLogRecord(BaseModel):
    run_id: str
    timestamp: str
    weights_version: str
    title: str
    doi: str | None = None
    normalized_features: dict[str, float]
    quality_score: int
    feasibility_score: int
    combined_score: int
    rank: int


class FeedbackRecord(BaseModel):
    timestamp: str
    run_id: str | None = None
    winner: str
    loser: str
    reason: str
