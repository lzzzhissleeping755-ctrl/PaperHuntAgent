"""Pydantic data contracts for all 3 agents, orchestrator outputs, and logs."""

from __future__ import annotations

from typing import Any, Literal
from pydantic import AliasChoices, BaseModel, Field, model_validator


class SeedPaper(BaseModel):
    title: str
    doi: str | None = None
    arxiv_id: str | None = None


class PipelineInput(BaseModel):
    user_query: str
    seed_paper: SeedPaper | None = None
    max_papers: int = Field(default=10, ge=1, le=50)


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


class RankingEntry(BaseModel):
    rank: int
    title: str
    doi: str | None = None
    year: int | None = None
    venue: str = ""
    quality_score: int
    feasibility_score: int
    combined_score: int
    repo_status: str
    repo_url: str | None = None
    top_strength: str = ""
    top_weakness: str = ""
    critical_blockers: list[str] = Field(default_factory=list)


class FinalReport(BaseModel):
    run_id: str
    created_at: str
    user_query: str
    seed_paper: SeedPaper | None = None
    weights_version: str
    weights_used: dict[str, float]
    ranking: list[RankingEntry] = Field(default_factory=list)
    reports: list[dict[str, Any]] = Field(default_factory=list)
    scores: list[dict[str, Any]] = Field(default_factory=list)
    inaccessible: list[dict[str, Any]] = Field(default_factory=list)
    summary: str = ""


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
