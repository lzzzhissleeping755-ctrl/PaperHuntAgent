# Paper Research Pipeline — Multi-Agent Alpha Mining in Quant Finance

一个由 **PaperSearchAgent → PaperScoreAgent → EvaluationAgent** 组成的三阶段科研流水线，面向 **量化金融 × Multi-Agent AI（Alpha Mining / Factor Mining）** 方向，实现 **文献检索 → OA 校验与质量打分 → 双源复现可行性审计 → 双维度加权终排**。

A three-stage multi-agent research pipeline (**Search → Score → Feasibility Audit → Weighted Ranking**) for discovering and auditing reproducible *Multi-Agent Alpha Mining* papers in Quantitative Finance.

---

## Architecture

```mermaid
flowchart TD
    U["Input<br/>user_query + seed_paper (optional)"] --> A1
    A1["Agent 1: PaperSearchAgent<br/>Semantic Scholar / arXiv / GitHub"] -->|"PaperCandidate[]"| ORCH
    ORCH["Orchestrator (pipeline.py)<br/>Pure Python, Non-Agent"] -->|"Single paper"| A2
    A2["Agent 2: PaperScoreAgent<br/>Phase 0 OA Check + 2-Stage Score"] -->|"quality_score (Q) or Inaccessible"| ORCH
    ORCH -->|"Single paper + injected Q"| A3
    A3["Agent 3: EvaluationAgent<br/>Phase 0 Repo Discovery + Dual-Source Audit"] -->|"feasibility_score (F) + Evidence Chain"| ORCH
    ORCH -->|"combined = round(w_q*Q + w_f*F)"| OUT["outputs/final_report.json<br/>outputs/latest_report.md"]
    ORCH -.-> LOG["logs/run_log.jsonl<br/>logs/feedback.jsonl<br/>weights.json"]
```

### Core Design Principles
- **Scoring, not hard filtering**: Agents produce structured scores & traceable reports; ranking is handled strictly by `pipeline.py`.
- **Single-paper evaluation**: `PaperScoreAgent` and `EvaluationAgent` evaluate one paper per call to prevent context dilution.
- **Phase 0 OA circuit-breaker**: `PaperScoreAgent` verifies Open Access availability (`arXiv`, `Unpaywall`, `Semantic Scholar`, `CORE`) before scoring; paywalled/missing papers are routed to `inaccessible` without guessing scores.
- **Dual-source static audit**: `EvaluationAgent` cross-checks page-numbered PDF text and line-numbered GitHub files (`README.md`, `prompts/`, `requirements.txt`, `data_loader.py`) without executing untrusted code.
- **Multi-provider LLM support**: Switch seamlessly between **Google Gemini**, **OpenAI / OpenAI-compatible** (GPT, DeepSeek, OpenRouter, Ollama), **Anthropic Claude**, or offline **`mock`** mode via `.env`.

---

## Quick Start (Antigravity / Local Terminal)

### 1. Install Dependencies
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Smoke Test Offline (No API Key Required)
```powershell
python pipeline.py --provider mock --input example_input.json
```
Check `outputs/latest_report.md` and `outputs/final_report.json` to verify the full workflow immediately.

### 3. Configure Your LLM Provider
Copy `.env.example` to `.env` and set your preferred provider and API key:
```powershell
Copy-Item .env.example .env
```

Example `.env` for **Gemini**:
```env
LLM_PROVIDER=gemini
LLM_MODEL=gemini-2.5-flash
GEMINI_API_KEY=your_key_here
PROMPT_LANG=zh
```

Example `.env` for **OpenAI / DeepSeek / OpenRouter**:
```env
LLM_PROVIDER=openai
LLM_MODEL=gpt-4o
OPENAI_API_KEY=your_key_here
# OPENAI_BASE_URL=https://api.deepseek.com/v1
PROMPT_LANG=en
```

Example `.env` for **Anthropic Claude**:
```env
LLM_PROVIDER=anthropic
LLM_MODEL=claude-sonnet-4-20250514
ANTHROPIC_API_KEY=your_key_here
PROMPT_LANG=zh
```

### 4. Run Real Literature Discovery & Audit
```powershell
python pipeline.py --input example_input.json --use-cache
```
Or pass a custom query and optional Seed Paper directly:
```powershell
python pipeline.py --query "Multi-agent LLM framework for alpha factor mining in quantitative trading" --max-papers 8 --lang zh --use-cache
```

### 5. Feedback Loop & Weight Optimization (Optional)
```powershell
python record_feedback.py
python optimize_weights.py
```

---

## Running Tests
```powershell
pytest -v
```
