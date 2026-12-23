# Paper Research Pipeline — Multi-Agent Alpha Mining in Quant Finance

一个由 **Stage 1（PaperSearchAgent / ReportExtractAgent）→ Stage 2（PaperScoreAgent）→ Stage 3（EvaluationAgent）** 组成的三阶段科研流水线，面向 **量化金融 × Multi-Agent AI（Alpha Mining / Factor Mining）** 方向，支持 **联网主题检索**、**本地 PDF 研报抽取（含研报本体评估）** 与 **混合模式**，最终产出双维度加权终排、可追溯复现可行性审计报告与完整运行日志。

---

## Architecture

```mermaid
flowchart TD
    U["Input<br/>mode: search / report / hybrid"] --> ROUTER["Orchestrator Stage 1 Router<br/>(pipeline.py, Pure Python)"]
    ROUTER -->|"search / hybrid"| A1A["Agent 1A: PaperSearchAgent<br/>Semantic Scholar / arXiv / GitHub"]
    ROUTER -->|"report / hybrid"| A1B["Agent 1B: ReportExtractAgent<br/>Report Self + Body + References"]
    A1A -->|"PaperCandidate[]"| MERGE["Dedup & max_papers Cap<br/>(Report-First Priority)"]
    A1B -->|"PaperCandidate[] (year >= 2024)"| MERGE
    MERGE -->|"Single paper"| A2["Agent 2: PaperScoreAgent<br/>Phase 0 OA/Local PDF + 0-12m arXiv Rule"]
    A2 -->|"quality_score (Q) or Inaccessible"| ORCH2["Orchestrator"]
    ORCH2 -->|"Single paper (blind to Q)"| A3["Agent 3: EvaluationAgent<br/>Open-Source Gate + Appendix + Anti-Hollow-Repo"]
    A3 -->|"feasibility_score (F) + Evidence Chain"| OUT["outputs/final_report.json<br/>outputs/latest_report.md<br/>logs/runs/<run_id>.log & _trace.jsonl"]
```

### Key Features
- **三种 Stage 1 输入模式 (`--mode`)**:
  - `search`（默认）：联网多渠道文献检索（Semantic Scholar / arXiv / GitHub）。
  - `report`：读取本地 PDF/MD 专业研究报告，支持 **通道 0（研报本体 `report_self`）+ 通道 1（正文提及论文 `report_body`）+ 通道 2（参考文献 `report_reference`）**，严格限定 `year >= 2024`。
  - `hybrid`：先跑 `ReportExtractAgent`（研报候选优先占配额），剩余名额由 `PaperSearchAgent` 补齐并按 DOI/标题去重，严格受 `--max-papers` 封顶控制。
- **arXiv 新预印本 D 维度宽容机制 (`PaperScoreAgent`)**：对近 0–12 个月发布的 arXiv 预印本，减轻低引用惩罚，转而重点评估 GitHub Stars、近期 Commit/Issue 活跃度与社区复现讨论热度。
- **Agent 3 盲评 + 开源硬门槛 + 防空壳核验 (`EvaluationAgent`)**：
  - 彻底盲评：不传入 Q 分，消除锚定偏差；审计结束后由编排层注入 Q 分。
  - 开源/可访问 Prompts 硬门槛：结合正文/附录中的系统缩写、作者与链接多线索定位 GitHub 仓库；若无匹配仓库且正文/附录无完整可复现 Prompts，直接按不可用剔除出终排。
  - 长 PDF 60 页扫描与附录定向翻页（`section_index` + `start_page`/`end_page`）。
  - 核心执行链路核验（防空壳仓库）+ `reproduction_cost_estimate`（复现成本估算）+ `lookahead_bias_risk`（LLM 时间泄露与未来函数风险检查）。
- **完整 Agent 运行日志持久化**：每次运行自动保存 `logs/runs/<run_id>.log`、`logs/runs/<run_id>_trace.jsonl` 与 `logs/run_log.jsonl`。

---

## Quick Start

### 1. Install Dependencies
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Offline Smoke Tests (No API Key Required)
```powershell
# Mode 1: Direct Search
python pipeline.py --provider mock --mode search --input example_input.json

# Mode 2: Research Report Extraction
python pipeline.py --provider mock --mode report --report reports/sample.pdf

# Mode 3: Hybrid (Report + Web Search, capped by --max-papers)
python pipeline.py --provider mock --mode hybrid --report reports/sample.pdf --max-papers 4
```

### 3. Configure `.env` and Run Live
Copy `.env.example` to `.env`, fill in your Gemini / OpenAI / Anthropic API key and `GITHUB_TOKEN`, then:

```powershell
# Put your PDF research reports into reports/
python pipeline.py --mode report --report "reports/quant_ai_agents_2025.pdf" --use-cache

# Or run hybrid mode with strict cap
python pipeline.py --mode hybrid --report "reports/quant_ai_agents_2025.pdf" --query "Multi-agent LLM alpha factor mining" --max-papers 10 --use-cache
```

### 4. Feedback & Weight Optimization
```powershell
python record_feedback.py
python optimize_weights.py
```

---

## Running Tests
```powershell
pytest -v
```
