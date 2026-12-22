"""Runtime configuration loader for Paper Research Pipeline."""

from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent


@dataclass
class PipelineConfig:
    """Central configuration loaded from .env and CLI overrides."""

    llm_provider: str = "gemini"  # gemini | openai | anthropic | mock
    llm_model: str = "gemini-2.5-flash"
    prompt_lang: str = "zh"  # zh | en

    gemini_api_key: str | None = None
    openai_api_key: str | None = None
    openai_base_url: str | None = None
    anthropic_api_key: str | None = None

    semantic_scholar_api_key: str | None = None
    github_token: str | None = None
    unpaywall_email: str | None = None
    core_api_key: str | None = None

    max_tool_rounds: int = 10
    llm_temperature: float = 0.2
    request_timeout: int = 30

    project_root: Path = field(default_factory=lambda: PROJECT_ROOT)

    @property
    def prompts_dir(self) -> Path:
        return self.project_root / "prompts"

    @property
    def logs_dir(self) -> Path:
        return self.project_root / "logs"

    @property
    def outputs_dir(self) -> Path:
        return self.project_root / "outputs"

    @property
    def weights_path(self) -> Path:
        return self.project_root / "weights.json"

    def ensure_dirs(self) -> None:
        self.logs_dir.mkdir(parents=True, exist_ok=True)
        self.outputs_dir.mkdir(parents=True, exist_ok=True)
        (self.outputs_dir / "cache").mkdir(parents=True, exist_ok=True)


def load_config(
    env_file: Path | str | None = None,
    provider_override: str | None = None,
    model_override: str | None = None,
    lang_override: str | None = None,
) -> PipelineConfig:
    """Load configuration from .env + environment variables + CLI overrides."""
    dotenv_path = Path(env_file) if env_file else (PROJECT_ROOT / ".env")
    if dotenv_path.exists():
        load_dotenv(dotenv_path=dotenv_path, override=False)

    provider = (provider_override or os.getenv("LLM_PROVIDER", "gemini")).strip().lower()

    default_models = {
        "gemini": "gemini-2.5-flash",
        "openai": "gpt-4o",
        "anthropic": "claude-sonnet-4-20250514",
        "mock": "mock-v1",
    }
    model = (
        model_override
        or os.getenv("LLM_MODEL")
        or default_models.get(provider, "gemini-2.5-flash")
    ).strip()

    lang = (lang_override or os.getenv("PROMPT_LANG", "zh")).strip().lower()
    if lang not in ("zh", "en"):
        lang = "zh"

    cfg = PipelineConfig(
        llm_provider=provider,
        llm_model=model,
        prompt_lang=lang,
        gemini_api_key=os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"),
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        openai_base_url=os.getenv("OPENAI_BASE_URL") or None,
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        semantic_scholar_api_key=os.getenv("SEMANTIC_SCHOLAR_API_KEY") or None,
        github_token=os.getenv("GITHUB_TOKEN") or None,
        unpaywall_email=os.getenv("UNPAYWALL_EMAIL") or None,
        core_api_key=os.getenv("CORE_API_KEY") or None,
        max_tool_rounds=int(os.getenv("MAX_TOOL_ROUNDS", "10")),
        llm_temperature=float(os.getenv("LLM_TEMPERATURE", "0.2")),
        request_timeout=int(os.getenv("REQUEST_TIMEOUT_SECONDS", "30")),
    )
    cfg.ensure_dirs()
    return cfg
