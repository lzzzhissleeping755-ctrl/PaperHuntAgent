# Paper Research Pipeline — Multi-Agent Alpha Mining in Quant Finance

A three-stage research pipeline composed of **Stage 1 (`PaperSearchAgent` / `ReportExtractAgent`) → Stage 2 (`PaperScoreAgent`) → Stage 3 (`EvaluationAgent`)**, tailored for **Quantitative Finance × Multi-Agent AI (Alpha Mining / Factor Mining)**. It supports **online topic search**, **local PDF research report extraction (including evaluating the report itself)**, and **hybrid mode**, ultimately producing a dual-dimension weighted final ranking, traceable reproduction feasibility audit reports, and complete execution logs.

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
- **Three Stage-1 Input Modes (`--mode`)**:
  - `search` (default): Multi-channel online literature discovery (Semantic Scholar / arXiv / GitHub).
  - `report`: Reads local PDF/MD professional research reports, supporting **Channel 0 (the report itself, `report_self`) + Channel 1 (papers mentioned in the body, `report_body`) + Channel 2 (references, `report_reference`)**, strictly restricted to `year >= 2024`.
  - `hybrid`: Runs `ReportExtractAgent` first (report candidates take priority slots), then fills remaining slots with `PaperSearchAgent` with DOI/title deduplication, strictly capped by `--max-papers`.
- **Lenient Dimension-D Rule for Recent arXiv Preprints (`PaperScoreAgent`)**: For arXiv preprints released within the last 0–12 months, relaxes low-citation penalties and instead focuses on GitHub Stars, recent Commit/Issue activity, and community reproduction discussion traction.
- **Agent 3 Blind Evaluation + Open-Source Hard Gate + Anti-Hollow-Repo Verification (`EvaluationAgent`)**:
  - Strict blind evaluation: Does not pass the Q score into the LLM, eliminating anchoring bias; the orchestrator injects the Q score after auditing completes.
  - Open-source / accessible prompts hard gate: Combines multiple clues from the body/appendix (system acronyms, authors, and links) to locate the GitHub repository; if no matching repository exists and neither the body nor appendix contains complete reproducible prompts, the paper is directly excluded from the final ranking as unusable.
  - Long-PDF 60-page scanning and targeted appendix paging (`section_index` + `start_page`/`end_page`).
  - Core execution path verification (anti-hollow-repo check) + `reproduction_cost_estimate` (reproduction cost estimation) + `lookahead_bias_risk` (LLM temporal leakage and look-ahead bias risk inspection).
- **Persistent Full Agent Execution Logs**: Every run automatically saves `logs/runs/<run_id>.log`, `logs/runs/<run_id>_trace.jsonl`, and `logs/run_log.jsonl`.

---

## Quick Start

### 1. Install Virtual Environment & Dependencies
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
> **Tip (Common Windows Issue)**: If running `.venv\Scripts\Activate.ps1` shows an error saying "running scripts is disabled on this system", you do not need to change your system security policy—simply replace `python` with `.venv\Scripts\python.exe` and `pytest` with `.venv\Scripts\python.exe -m pytest` in all subsequent commands.

---

### 2. Offline Smoke Tests (No API Key Required)
Before entering a real API key, it is recommended to run through the entire pipeline using `--provider mock` to confirm your local environment works properly:
```powershell
# Mode 1: Online search mode (Mock simulation)
python pipeline.py --provider mock --mode search --input example_input.json

# Mode 2: Local PDF research report extraction mode (Mock simulation)
python pipeline.py --provider mock --mode report --report reports/sample.pdf

# Mode 3: Hybrid mode (Report-first + online fill, capped by --max-papers)
python pipeline.py --provider mock --mode hybrid --report reports/sample.pdf --max-papers 4
```
Once finished, open `outputs/latest_report.md` to view the generated sample report.

---

### 3. Step-by-Step Guide to Adding API Keys (Required for Live Runs)

> **Core Principle**: All API keys must be entered in the **`.env` file in the project root directory** (do not modify `.env.example`, and do not commit `.env` to GitHub; `.gitignore` already excludes `.env` automatically).

#### Step 1 (Before Adding Keys): Copy and Create the `.env` File
In the project root directory (the same folder as `pipeline.py` and `README.md`), run the following command to copy the template file `.env.example` into `.env`:

- **Windows (PowerShell)**:
  ```powershell
  Copy-Item .env.example .env
  ```
- **macOS / Linux (Bash/Zsh)**:
  ```bash
  cp .env.example .env
  ```
- **Manual Method**: Copy `.env.example` in your file explorer, paste it into the same directory, and rename it to `.env`.

At this point, your project root directory should contain both `.env.example` (template) and `.env` (your local private configuration file).

---

#### Step 2 (Open the File & Locate the Fields): Fill in Your LLM API Key (Choose One of Three)
Open the newly created **`.env`** file in any text editor (VS Code, Antigravity, Notepad, etc.), locate lines 1–18, and fill in **one of the three options** corresponding to the LLM provider you plan to use (leave unused providers blank after the `=` sign):

##### Option A: Google Gemini (Default & Recommended)
1. Go to [Google AI Studio](https://aistudio.google.com/apikey) to create and copy your API key.
2. Edit the following 4 fields in `.env`, pasting your key directly after `GEMINI_API_KEY=`:
```env
LLM_PROVIDER=gemini
LLM_MODEL=gemini-2.5-flash
GEMINI_API_KEY=AIzaSy_paste_your_real_gemini_key_here
PROMPT_LANG=zh
```
> For stronger reasoning capability, you can change `LLM_MODEL` to `gemini-2.5-pro`.

##### Option B: OpenAI / DeepSeek / OpenRouter (OpenAI-Compatible API)
1. Obtain your API key from the corresponding provider's console.
2. Edit the following fields in `.env`, pasting your key after `OPENAI_API_KEY=`:
   - **Official OpenAI**:
     ```env
     LLM_PROVIDER=openai
     LLM_MODEL=gpt-4o
     OPENAI_API_KEY=sk-paste_your_real_openai_key_here
     OPENAI_BASE_URL=
     PROMPT_LANG=zh
     ```
   - **DeepSeek / OpenRouter / Other Compatible Gateways** (requires setting `OPENAI_BASE_URL=`):
     ```env
     LLM_PROVIDER=openai
     LLM_MODEL=deepseek-chat
     OPENAI_API_KEY=sk-paste_your_real_deepseek_key_here
     OPENAI_BASE_URL=https://api.deepseek.com/v1
     PROMPT_LANG=zh
     ```

##### Option C: Anthropic Claude
1. Go to [Anthropic Console](https://console.anthropic.com/) to create an API key.
2. Edit the following fields in `.env`, pasting your key after `ANTHROPIC_API_KEY=`:
```env
LLM_PROVIDER=anthropic
LLM_MODEL=claude-sonnet-4-20250514
ANTHROPIC_API_KEY=sk-ant-paste_your_real_claude_key_here
PROMPT_LANG=zh
```

> **Beginner Formatting Tips (Avoid Common Mistakes)**:
> 1. Do **not** put spaces around the `=` sign (Correct: `GEMINI_API_KEY=AIza...`; Incorrect: `GEMINI_API_KEY = AIza...`).
> 2. Do **not** wrap the key in quotes (do not write `"AIza..."`).
> 3. Only fill in the key corresponding to your chosen `LLM_PROVIDER`; leave the other unused keys blank.
> 4. Make sure to **save the `.env` file** (`Ctrl+S`) after editing.

---

#### Step 3 (Strongly Recommended / Optional): Add Academic & GitHub Auxiliary Keys
In lines 20–28 of the same **`.env`** file, you can add the following keys to significantly improve literature search and reproduction audit success rates:

```env
# [Strongly Recommended] GitHub Personal Access Token (read-only access is sufficient); raises API rate limit from 60/hr to 5000/hr
# Where to generate: GitHub top-right avatar -> Settings -> Developer settings -> Personal access tokens -> Tokens (classic)
GITHUB_TOKEN=ghp_your_github_token

# [Recommended] Simply enter your regular email address (no password/registration required) for legal Unpaywall OA PDF lookup
UNPAYWALL_EMAIL=your_email@example.com

# [Optional] Semantic Scholar API Key (increases literature search rate limits; public rate limit still works if left blank)
SEMANTIC_SCHOLAR_API_KEY=

# [Optional] CORE Academic Search API Key
CORE_API_KEY=
```

---

#### Step 4 (After Adding Keys): Verify Your Key and Run the Pipeline Live

1. **Confirm you are inside the `.venv` virtual environment** (your terminal prompt starts with `(.venv)`; otherwise use `.venv\Scripts\python.exe` instead of `python`).
2. **Run a small initial live test** (recommended: set `--max-papers 2` and enable `--use-cache` to verify your key and network connectivity at minimal cost):
   ```powershell
   python pipeline.py --mode search --query "Multi-agent LLM framework for alpha factor mining" --max-papers 2 --use-cache
   ```
3. **Run the three live modes**:
   - **Mode A: Online Topic Search (`search`)**
     ```powershell
     python pipeline.py --mode search --input example_input.json --use-cache
     ```
   - **Mode B: Local PDF Research Report Extraction (`report`)**
     First place your PDF/MD research report into the `reports/` folder in the project, then specify its path:
     ```powershell
     python pipeline.py --mode report --report "reports/quant_ai_agents_2025.pdf" --use-cache
     ```
   - **Mode C: Hybrid Mode (`hybrid`, Report-First + Online Fill)**
     ```powershell
     python pipeline.py --mode hybrid --report "reports/quant_ai_agents_2025.pdf" --query "Multi-agent LLM alpha factor mining" --max-papers 10 --use-cache
     ```
   > **Quick Tip for Switching Models Temporarily**: No need to edit `.env` repeatedly—override directly from the command line using `--provider`, `--model`, and `--lang`, e.g.: `python pipeline.py --provider openai --model gpt-4o --lang en --max-papers 3`.

4. **Inspect Outputs and Debugging Logs**:
   - **Final Report (Recommended First Read)**: `outputs/latest_report.md` (includes the final ranking table, inaccessible circuit-breaker list, and per-paper feasibility audit details).
   - **Structured Data**: `outputs/final_report.json` (plus per-run archived `outputs/<run_id>_final_report.json`).
   - **Execution & Debugging Logs**: `logs/runs/<run_id>.log` (human-readable log) and `logs/runs/<run_id>_trace.jsonl` (structured trace of every agent tool call and latency).

#### Common Configuration Troubleshooting
| Error Symptom | Common Cause | Solution |
|---|---|---|
| `Missing API key` / `401 Unauthorized` | `.env` was not saved, the key was pasted on the wrong line, or `LLM_PROVIDER` does not match the filled key | Verify `.env` is in the project root, there are no spaces or quotes around `=`, and `LLM_PROVIDER` matches the corresponding key |
| GitHub search returns `403 rate limit exceeded` | `GITHUB_TOKEN` is not configured, hitting the anonymous 60 requests/hour limit | Fill in a read-only `GITHUB_TOKEN=` in `.env` and re-run (add `--use-cache` to reuse already-evaluated papers) |
| Changes to `.env` do not take effect | An older system environment variable with the same name exists (`load_dotenv(..., override=False)` prioritizes system environment variables) | Check whether a system environment variable with the same name is set in your terminal, or open a new terminal and re-run |

---

### 4. Human Feedback & Weight Optimization (Optional)
```powershell
python record_feedback.py
python optimize_weights.py
```

---

## Running Tests
```powershell
pytest -v
```
(If PowerShell blocks activating `.venv`, use `.venv\Scripts\python.exe -m pytest -v`.)
