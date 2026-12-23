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

### 1. 安装虚拟环境与依赖
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
> **提示（Windows 常见问题）**：如果执行 `.venv\Scripts\Activate.ps1` 时提示「在此系统上禁止运行脚本」，无需修改系统安全策略，后续所有命令直接把 `python` 替换成 `.venv\Scripts\python.exe`、`pytest` 替换成 `.venv\Scripts\python.exe -m pytest` 即可。

---

### 2. 离线冒烟测试（无需任何 API Key）
在填写真实 API Key 之前，建议先用 `--provider mock` 跑通整条流水线，确认本地环境正常：
```powershell
# 模式 1：联网检索模式（Mock 模拟）
python pipeline.py --provider mock --mode search --input example_input.json

# 模式 2：本地 PDF 研报抽取模式（Mock 模拟）
python pipeline.py --provider mock --mode report --report reports/sample.pdf

# 模式 3：混合模式（研报优先 + 联网补齐，受 --max-papers 封顶）
python pipeline.py --provider mock --mode hybrid --report reports/sample.pdf --max-papers 4
```
运行完成后，打开 `outputs/latest_report.md` 即可看到生成的示例报告。

---

### 3. 插入 API Key 完整分步教程（联网真实运行必读）

> **核心原则**：所有 API Key 都填写在**项目根目录下的 `.env` 文件**中（不要改 `.env.example`，也不要把 `.env` 提交到 GitHub；`.gitignore` 已自动排除 `.env`）。

#### 第一步（插入前准备）：复制生成 `.env` 文件
在项目根目录（与 `pipeline.py`、`README.md` 同级的目录）执行以下命令，把模板文件 `.env.example` 复制为 `.env`：

- **Windows (PowerShell)**：
  ```powershell
  Copy-Item .env.example .env
  ```
- **macOS / Linux (Bash/Zsh)**：
  ```bash
  cp .env.example .env
  ```
- **手动方式**：在文件管理器中复制 `.env.example`，粘贴到同一目录下并重命名为 `.env`。

此时你的项目根目录应该同时存在 `.env.example`（模板）和 `.env`（你本地私有配置文件）。

---

#### 第二步（打开文件并确认位置）：填写大模型 API Key（三选一）
用任意编辑器（VS Code、Antigravity、记事本等）打开刚刚创建的 **`.env`** 文件，找到第 1~18 行，按你打算使用的大模型平台**三选一**填写即可（不用的平台保持等号右边为空）：

##### 方案 A：使用 Google Gemini（默认推荐）
1. 前往 [Google AI Studio](https://aistudio.google.com/apikey) 创建并复制你的 API Key。
2. 在 `.env` 中修改以下 4 项，把 Key 直接粘贴在 `GEMINI_API_KEY=` 的等号后面：
```env
LLM_PROVIDER=gemini
LLM_MODEL=gemini-2.5-flash
GEMINI_API_KEY=AIzaSy你的真实GeminiKey粘贴在这里
PROMPT_LANG=zh
```
> 如需更强推理能力，可将 `LLM_MODEL` 改为 `gemini-2.5-pro`。

##### 方案 B：使用 OpenAI / DeepSeek / OpenRouter（OpenAI 兼容接口）
1. 前往对应平台控制台获取 API Key。
2. 在 `.env` 中修改以下配置，把 Key 粘贴在 `OPENAI_API_KEY=` 后面：
   - **OpenAI 官方**：
     ```env
     LLM_PROVIDER=openai
     LLM_MODEL=gpt-4o
     OPENAI_API_KEY=sk-你的真实OpenAIKey粘贴在这里
     OPENAI_BASE_URL=
     PROMPT_LANG=zh
     ```
   - **DeepSeek / OpenRouter / 其他兼容中转站**（需额外填写 `OPENAI_BASE_URL=`）：
     ```env
     LLM_PROVIDER=openai
     LLM_MODEL=deepseek-chat
     OPENAI_API_KEY=sk-你的真实DeepSeekKey粘贴在这里
     OPENAI_BASE_URL=https://api.deepseek.com/v1
     PROMPT_LANG=zh
     ```

##### 方案 C：使用 Anthropic Claude
1. 前往 [Anthropic Console](https://console.anthropic.com/) 创建 API Key。
2. 在 `.env` 中修改以下配置，把 Key 粘贴在 `ANTHROPIC_API_KEY=` 后面：
```env
LLM_PROVIDER=anthropic
LLM_MODEL=claude-sonnet-4-20250514
ANTHROPIC_API_KEY=sk-ant-你的真实ClaudeKey粘贴在这里
PROMPT_LANG=zh
```

> **新手避坑（格式注意）**：
> 1. 等号 `=` 左右**不要加空格**（正确：`GEMINI_API_KEY=AIza...`；错误：`GEMINI_API_KEY = AIza...`）。
> 2. Key 外面**不要加引号**（不要写成 `"AIza..."`）。
> 3. 只需要填写与 `LLM_PROVIDER` 对应的那一个 Key，其余未使用的 Key 留空即可。
> 4. 编辑完成后务必**保存 `.env` 文件**（`Ctrl+S`）。

---

#### 第三步（强烈推荐 / 可选）：填写学术与 GitHub 辅助 Key
在同一个 **`.env`** 文件的第 20~28 行，可以继续补充以下 Key 来大幅提升检索与复现审计成功率：

```env
# 【强烈推荐】GitHub 个人访问令牌（只读权限即可），把 API 限额从 60次/小时 提升到 5000次/小时
# 获取位置：GitHub 右上角头像 -> Settings -> Developer settings -> Personal access tokens -> Tokens (classic)
GITHUB_TOKEN=ghp_你的GitHubToken

# 【推荐】填写你的常用邮箱即可，无需申请密码，用于 Unpaywall 合法开放获取 PDF 查询
UNPAYWALL_EMAIL=your_email@example.com

# 【可选】Semantic Scholar API Key（提升文献检索速率，不填也可使用公共限额）
SEMANTIC_SCHOLAR_API_KEY=

# 【可选】CORE 学术检索 API Key
CORE_API_KEY=
```

---

#### 第四步（插入后操作）：验证 Key 并正式运行流水线

1. **先确认处于 `.venv` 虚拟环境**（终端提示符前有 `(.venv)`，否则用 `.venv\Scripts\python.exe` 替代 `python`）。
2. **首次小规模联调验证**（建议先设 `--max-papers 2` 并开启 `--use-cache`，低成本验证 Key 和网络是否通畅）：
   ```powershell
   python pipeline.py --mode search --query "Multi-agent LLM framework for alpha factor mining" --max-papers 2 --use-cache
   ```
3. **正式运行三种模式**：
   - **模式 A：联网主题检索 (`search`)**
     ```powershell
     python pipeline.py --mode search --input example_input.json --use-cache
     ```
   - **模式 B：本地 PDF 研报抽取 (`report`)**
     先将你的 PDF/MD 研报放入项目下的 `reports/` 文件夹，再指定路径运行：
     ```powershell
     python pipeline.py --mode report --report "reports/quant_ai_agents_2025.pdf" --use-cache
     ```
   - **模式 C：混合模式 (`hybrid`，研报优先 + 联网补齐)**
     ```powershell
     python pipeline.py --mode hybrid --report "reports/quant_ai_agents_2025.pdf" --query "Multi-agent LLM alpha factor mining" --max-papers 10 --use-cache
     ```
   > **临时切换模型小技巧**：无需反复改 `.env`，可直接在命令行用 `--provider`、`--model`、`--lang` 临时覆盖，例如：`python pipeline.py --provider openai --model gpt-4o --lang en --max-papers 3`。

4. **查看运行结果与排错日志**：
   - **最终报告（推荐先看）**：`outputs/latest_report.md`（包含终排表格、不可获取熔断清单与逐篇复现可行性审计详情）。
   - **结构化数据**：`outputs/final_report.json`（及按次归档的 `outputs/<run_id>_final_report.json`）。
   - **运行与排错日志**：`logs/runs/<run_id>.log`（可读日志）与 `logs/runs/<run_id>_trace.jsonl`（Agent 每次工具调用与耗时轨迹）。

#### 常见配置报错排查
| 报错现象 | 常见原因 | 解决方法 |
|---|---|---|
| `Missing API key` / `401 Unauthorized` | `.env` 未保存、Key 填错行，或 `LLM_PROVIDER` 与所填 Key 不匹配 | 检查 `.env` 是否位于项目根目录、等号两侧无空格引号，并核对 `LLM_PROVIDER` 与对应 Key 一致 |
| GitHub 检索返回 `403 rate limit exceeded` | 未配置 `GITHUB_TOKEN`，触发匿名 60 次/小时上限 | 在 `.env` 中填入只读 `GITHUB_TOKEN=` 后重跑（加 `--use-cache` 可复用已评估论文） |
| 命令行修改 `.env` 后不生效 | 系统环境变量中存在同名旧 Key（`load_dotenv(..., override=False)` 优先读系统环境变量） | 检查终端是否设置过同名系统环境变量，或重开终端后再运行 |

---

### 4. 人工反馈与权重优化（可选）
```powershell
python record_feedback.py
python optimize_weights.py
```

---

## Running Tests
```powershell
pytest -v
```
（如 PowerShell 禁止激活 `.venv`，请使用 `.venv\Scripts\python.exe -m pytest -v`。）
