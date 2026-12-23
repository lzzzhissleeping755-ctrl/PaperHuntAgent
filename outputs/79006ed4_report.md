# Paper Research Pipeline Report (`79006ed4`)

- **Created At (UTC)**: 2026-12-23T14:59:11Z
- **Mode**: `hybrid`
- **Query**: Multi-agent AI system for alpha factor mining and discovery in quantitative trading
- **Input Reports**: C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260623_东吴证券_金工专题报告：深度学习系列之四-从人工写因子到AI写因子-LLM-MCTS驱动的可解释因子迭代框架.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf
- **Run Log**: `logs\runs\79006ed4.log`
- **Agent Trace**: `logs\runs\79006ed4_trace.jsonl`
- **Weights Version**: `v1` (Q=0.50, F=0.50)
- **Summary**: Top pick: R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization (Q=96, F=84, combined=90, repo=found); Key risk/note: 无致命熔断项；需注意的次级工程问题：(1) rdagent/scenarios/qlib/proposal/bandit.py 第 44 行键名 "1day.excess_return_with_cost.annualized_return " 末尾多出一个空格，会导致 Bandit 奖励提取中 ARR 静默回退为 0.0；(2) Qlib 回测默认依赖 Docker（QTDockerEnv）或独立 Conda 环境，且 requirements.txt 大多数依赖未锁版本；(3) 论文正文默认配置与仓库默认值（temperature、embedding 模型）略有差异。. Evaluated 15 accessible papers; 15 inaccessible.

## Final Ranking

| Rank | Title | Year | Source | Q | F | Combined | Repo |
|---:|---|---:|---|---:|---:|---:|---|
| 1 | R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 96 | 84 | **90** | [GitHub](https://github.com/microsoft/RD-Agent) |
| 2 | AlphaCrafter: Harnessing Multi-Agent Workflows for Cross-Sectional Quantitative Trading | 2026 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 76 | 78 | **77** | [GitHub](https://github.com/NJU-LINK/AlphaCrafter) |
| 3 | AlphaPareto: Formulaic Alpha Discovery with LLM-Guided Multi-Objective Reinforcement Learning | 2026 | semantic_search | 60 | 74 | **67** | [GitHub](https://github.com/BiQiBaoWinner/AlphaPareto) |
| 4 | AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 66 | 68 | **67** | [GitHub](https://github.com/RndmVariableQ/AlphaAgent) |
| 5 | FactorMiner: A Self-Evolving Agent with Skills and Experience Memory for Financial Alpha Discovery | 2026 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 43 | 84 | **64** | [GitHub](https://github.com/minihellboy/factorminer) |
| 6 | Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining | 2025 | report_body (20260623_东吴证券_金工专题报告：深度学习系列之四-从人工写因子到AI写因子-LLM-MCTS驱动的可解释因子迭代框架.pdf) | 42 | 76 | **59** | [GitHub](https://github.com/gaussleescorpio/alphamcts) |
| 7 | CosmosAlpha: Multi-Relational Graph Search with Pareto-Guided Exploration for LLM-Driven Alpha Mining | 2026 | github_ecosystem | 45 | 70 | **58** | [GitHub](https://github.com/wzhmtldswz/CosmosAlpha) |
| 8 | Automate Strategy Finding with LLM in Quant investment | 2024 | semantic_search | 81 | 35 | **58** | [GitHub](https://github.com/kouzhizhuo/Automate-Strategy-Finding-with-LLM-in-Quant-investment) |
| 9 | AlphaDiverse: Post-Training Local Quantitative Research Agents for Diverse Exploration in Alpha Factor Mining | 2026 | semantic_search | 44 | 68 | **56** | [GitHub](https://github.com/FtShare-Lab/AlphaDiverse) |
| 10 | AlphaSchema: Exploring the Space of Trading Semantics for LLM-Based Alpha Mining | 2026 | semantic_search | 22 | 86 | **54** | [GitHub](https://github.com/JingyangYi/AlphaSchema) |
| 11 | AlphaLogics: A Market Logic-Driven Multi-Agent System for Scalable and Interpretable Alpha Factor Generation | 2026 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 41 | 45 | **43** | not_found |
| 12 | Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance | 2026 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 26 | 48 | **37** | [GitHub](https://github.com/benstaf/lookaheadbench) |
| 13 | From Flat to Hierarchical: Evolving Tree-structured Thoughts for Fine-grained Alpha Mining | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 28 | 38 | **33** | not_found |
| 14 | Cognitive Alpha Mining via LLM-Driven Code-Based Evolution | 2025 | semantic_search | 52 | 0 | **26** | not_found |
| 15 | Alpha-GPT 2.0: Human-in-the-Loop AI for Quantitative Investment | 2024 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 22 | 26 | **24** | [GitHub](https://github.com/parthmodi152/alpha-gpt) |

## Inaccessible / Unusable Papers (Circuit-Breaker)

- **深度学习系列之四：从人工写因子到 AI 写因子：LLM-MCTS 驱动的可解释因子迭代框架** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **QuantaAlpha: An Evolutionary Framework for LLM-Driven Alpha Mining** (DOI: `10.48550/arXiv.2602.07085`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Hubble: An LLM-Driven Agentic Framework for Safe, Diverse, and Reproducible Alpha Factor Discovery** (DOI: `10.48550/arXiv.2604.09601`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **Chain-of-Alpha: Unleashing the Power of Large Language Models for Alpha Mining in Quantitative Trading** (DOI: `10.48550/arXiv.2508.06312`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **AlphaEval: A Comprehensive and Efficient Evaluation Framework for Formula Alpha Mining** (DOI: `10.48550/arXiv.2508.13174`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **FAMA: Can large language models mine interpretable financial factors more effectively? A neural-symbolic factor mining agent model** (DOI: `None`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **QuantAgent: Seeking Holy Grail in Trading by Self-Improving Large Language Model** (DOI: `10.48550/arXiv.2402.03755`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **GPT-Signal: Generative AI for Semi-automated Feature Engineering in the Alpha Research Process** (DOI: `10.48550/arXiv.2410.18448`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **LLMFactor: Extracting Profitable Factors through Prompts for Explainable Stock Movement Prediction** (DOI: `10.48550/arXiv.2406.10811`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **FactorMAD: A Multi-Agent Debate Framework Based on Large Language Models for Interpretable Stock Alpha Factor Mining** (DOI: `10.1145/3768292.3770377`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Multi-Agent LLM Framework for Formulaic Alpha Generation and Selection in Quantitative Trading** (DOI: `10.1109/BigData66926.2025.11400963`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **FactorEngine: A Program-level Knowledge-Infused Factor Mining Framework for Quantitative Investment** (DOI: `10.48550/arXiv.2603.16365`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **AlphaPilot: Multi-Turn Tool-Using LLM Agents for Adaptive Alpha Mining with Reinforcement Learning** (DOI: `10.48550/arXiv.2610.15488`) — Inspect error log and retry this paper.
- **AI Trading's Alpha Singularity: Emergent Market Reasoning through Agent-to-Agent Self-Evolution** (DOI: `10.48550/arXiv.2606.29194`) — Inspect error log and retry this paper.
- **VST: Verifiable Structured Transport for Auditable Agent-to-Agent Alpha Discovery** (DOI: `10.48550/arXiv.2609.07065`) — Inspect error log and retry this paper.

## Per-Paper Feasibility Audit Details

### R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization (Q=96, F=84)
- **Repo**: `found` https://github.com/microsoft/RD-Agent
- **Adaptation Effort**: 中（预计 0.5-1 天：需将本地 ETF 日线行情转为 Qlib 二进制格式及 daily_pv.h5 [datetime, instrument] MultiIndex 文件，并修改 conf_baseline.yaml 中的 market、benchmark、topk/n_drop、涨跌停阈值与费率）
- **Reproduction Cost (API / Compute)**: 中（论文单次运行 6h-12h、约 23-44 轮实验且内层 Co-STEER 最多 10 次迭代，估算需 300-1,350 次 LLM 调用及若干 Embedding 调用；因附录 D.5 图 11 仅以图片呈现未能提取精确美元数，按 GPT-4o / o3-mini / o4-mini 定价估算单次 12h 联合实验约 $15-$80；硬件方面 R&D-Factor 仅需 CPU，R&D-Model/联合优化建议配置 1 张消费级或云端 GPU，无需论文中的 4×RTX A6000 即可完成单次复现）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低至中（主实验 CSI 300 测试集 2017-2020 及仓库默认日期均早于 GPT-4o/o4-mini 知识截止日，但论文附录 D.1 已补充 2024-01 至 2025-06 的 CSI 500 与 NASDAQ 100 样本外实验，其中 GPT-4o 截止日为 2023-10-01 完全早于测试期，o4-mini 截止日为 2024-06-01 仅与测试期前 5 个月重叠；复现时仍建议改用 2025+ 数据窗口，并对 LLM 生成的因子 Python 代码执行未来函数审计及排查指数成分股生存者偏差）
- **Critical Blockers**: 无致命熔断项；需注意的次级工程问题：(1) rdagent/scenarios/qlib/proposal/bandit.py 第 44 行键名 "1day.excess_return_with_cost.annualized_return " 末尾多出一个空格，会导致 Bandit 奖励提取中 ARR 静默回退为 0.0；(2) Qlib 回测默认依赖 Docker（QTDockerEnv）或独立 Conda 环境，且 requirements.txt 大多数依赖未锁版本；(3) 论文正文默认配置与仓库默认值（temperature、embedding 模型）略有差异。

  - **System Design & Prompt Transparency**: 透明度极高，论文附录与开源仓库均完整公开了五单元多智能体架构、Bandit 调度机制及核心 Prompt 模板。
    - *[Paper PDF | Page 30-36, Appendix E]* `Below, we provide the complete specification tuple for both factor and model optimization settings.`
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/prompts.yaml, Lines 1-33]* `qlib_quant_background: |- ... qlib_factor_interface: |- ... calculate_{function_name}`
    - *[GitHub Repo | rdagent/components/coder/factor_coder/prompts.yaml, Lines 40-65]* `evolving_strategy_factor_implementation_v1_system: |- ... {"code": "The Python code as a string."}`
  - **Engineering & Environment Viability**: 核心执行链路完整且工程规范（MIT 协议、持续维护、支持 Docker/Conda），但存在依赖未锁版、依赖外部 ACR 镜像及 Bandit 指标键名尾随空格的小缺陷。
    - *[GitHub Repo | rdagent/app/qlib_rd_loop/quant.py, Lines 30-128]* `class QuantRDLoop(RDLoop): ... direct_exp_gen ... coding ... running ... feedback`
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/workspace.py, Lines 19-56]* `qtde = QTDockerEnv() ... entry=f"qrun {qlib_config_name}" ... pd.read_csv(qlib_res_path`
    - *[GitHub Repo | requirements.txt, Lines 10-32]* `openai / litellm>=1.73 / numpy / pandas / pandarallel / tables`
    - *[GitHub Repo | .devcontainer/Dockerfile, Line 2]* `FROM rdagentappregistry.azurecr.io/rd-agent-mle:20250623`
    - *[GitHub Repo | rdagent/scenarios/qlib/proposal/bandit.py, Line 44]* `arr = result.get("1day.excess_return_with_cost.annualized_return ", 0.0)`
  - **Control Flow & Hidden Black-boxes**: 控制流与迭代停止条件显式透明，Bandit 调度与反思循环均已实现，仅论文实验超参与仓库默认值存在轻微差异。
    - *[Paper PDF | Page 19, Appendix C.1]* `temperature to 0.8 ... capped token usage at 4096 ... Co-STEER were capped at 10 iterations`
    - *[GitHub Repo | rdagent/oai/llm_conf.py, Lines 15-77]* `chat_model: str = "gpt-4-turbo" ... max_past_message_include: int = 10 ... chat_temperature: float = 0.5`
    - *[GitHub Repo | rdagent/app/qlib_rd_loop/conf.py, Lines 148-152]* `evolving_n: int = 10 ... action_selection: str = "bandit"`
    - *[GitHub Repo | rdagent/scenarios/qlib/proposal/bandit.py, Lines 55-109]* `class LinearThompsonTwoArm ... class EnvController`
  - **Evaluation Replicability**: 评估指标、交易成本与对比基线均为量化标准（IC/ICIR/Rank IC/ARR/IR/MDD/Calmar），基于 Qlib 流水线可直接在本地重算。
    - *[Paper PDF | Page 23-24, Appendix C.4]* `buy cost of 0.05%, a sell cost of 0.15%, and a minimum transaction fee of 5 CNY per trade.`
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_template/conf_baseline.yaml, Lines 43-102]* `class: TopkDropoutStrategy ... open_cost: 0.0005 / close_cost: 0.0015 ... SigAnaRecord ... PortAnaRecord`
    - *[GitHub Repo | rdagent/scenarios/qlib/developer/factor_runner.py, Lines 46-61]* `def deduplicate_new_factors ... return new_feature.iloc[:, IC_max[IC_max < 0.99].index]`
  - **Domain Adaptation Effort**: 数据入口与回测参数集中耦合于 Qlib 模板目录，替换本地 ETF 数据需完成数据格式转换并调整回测 YAML 配置。
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_data_template/generate.py, Lines 3-11]* `qlib.init(provider_uri="~/.qlib/qlib_data/cn_data") ... data.to_hdf("./daily_pv_all.h5", key="data")`
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_template/conf_baseline.yaml, Lines 2-60]* `provider_uri: "~/.qlib/qlib_data/cn_data" / region: cn / market: &market csi300 / topk: 50`
    - *[Paper PDF | Page 24, Appendix D.1]* `For the NASDAQ 100, we adopt market-specific settings ... top 20 stocks ... transaction cost of 0.1%`

### AlphaCrafter: Harnessing Multi-Agent Workflows for Cross-Sectional Quantitative Trading (Q=76, F=78)
- **Repo**: `found` https://github.com/NJU-LINK/AlphaCrafter
- **Adaptation Effort**: 低至中（预计 2-4 小时：按 template.csv 格式导出本地 ETF 日频 CSV，更新 config.yaml/models.json 模型配置与 date.json，并视情况屏蔽财报与新闻工具）
- **Reproduction Cost (API / Compute)**: 高（完整配置无需本地 GPU，但按默认 config.yaml（150 周期 × 5 Agent × 最高 25 轮）单次全量运行理论上限达 18,750 次 LLM Responses API 调用，叠加周期摘要与长上下文，按 models.json 定价预计单次全量 $50-$300+；复现论文 10 次重复试验×双市场×多模型成本显著更高。建议先缩减至 10-20 周期、1 个 Miner 进行冒烟测试，预计 $5-$20）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文对股票代码做了匿名化且数据读取层限制 date <= current_date，但主回测区间 2024.01-2026.02 早于所用 2026 年前沿基座模型的知识截止期，且输入包含真实日期与含美联储等权威信源的金融新闻，仍存在宏观事件与市场制度的预训练记忆泄露风险；此外论文未说明成分股列表是否剔除生存者偏差。建议在 2026.06+ 严格样本外窗口复测）
- **Critical Blockers**: 配置不一致（轻度，易修复）：config.yaml 指定 model.code 为 gpt-5.3-codex，但 sandbox/template_a/config/models.json 仅定义了 gpt-5 与 gpt-5.2，直接启动将触发 ValueError。, API 接口绑定：agent.py 强绑定 OpenAI Responses API（client.responses.create），使用 Claude/Gemini 等论文基座模型需自备兼容代理或改写客户端。, 数据与基线缺失：仓库未附带 CSI 300/S&P 500 历史数据（含新闻与财报）及论文 Table 2 中的外部基线对比脚本，需自行准备数据并复现基线。, 指标实现偏差：backtest.py 硬编码 risk_free_rate = 0.0016（0.16%，注释误写为 1.6%）且固定 D=252，与论文附录（CSI 300: 1.25%, D=243；S&P 500: 3.81%, D=252）不一致；main.py 第 475 行 Miner 日志周期硬编码为 0。

  - **System Design & Prompt Transparency**: 论文清晰定义了 Miner/Screener/Trader 架构与伪代码，仓库完整开源了全部 Agent System Prompts、Skill 规范及 TF-IDF 因子检索工具，但 Screener/Trader 的部分数值阈值主要靠 Prompt 软约束而非硬编码校验。
    - *[Paper PDF | Page 4, Algorithm 1]* `for h = 1: IC,RankIC > 0.015, ICIR > 0.2`
    - *[GitHub Repo | alphacrafter/agent/instructions/miner.py, Line 1]* `You are a factor miner agent, designated as {miner_id}.`
    - *[GitHub Repo | alphacrafter/agent/skills/factor_mining.md, Line 36]* `| 1 day | 1-day fwd return | > 0.015 | > 0.2 |`
  - **Engineering & Environment Viability**: 核心执行链路完整（main.py、agent.py、backtest.py、exchange_a.py 均为真实可执行代码）且提供 Docker 环境，但存在未锁定依赖版本、config.yaml 模型名与 models.json 不匹配及强绑定 OpenAI Responses API 等配置隐患。
    - *[GitHub Repo | Dockerfile, Lines 49-59]* `pip install --no-cache-dir openai python-dotenv`
    - *[GitHub Repo | alphacrafter/config.yaml, Line 7]* `code: "gpt-5.3-codex"`
    - *[GitHub Repo | alphacrafter/sandbox/template_a/config/models.json, Lines 2-12]* `"gpt-5": { ... "gpt-5.2": {`
    - *[GitHub Repo | alphacrafter/agent/openai/agent.py, Lines 266-267]* `self.client.responses.create(model=self.model_code,`
  - **Control Flow & Hidden Black-boxes**: 迭代上限、周期数、记忆摘要压缩间隔与回测最大天数均明确可读，但 LLM API 调用未显式配置 temperature/seed 等采样超参，且 main.py 中 Miner 日志周期硬编码为 0，可能影响断点续跑。
    - *[GitHub Repo | alphacrafter/config.yaml, Lines 3-26]* `count: 3 ... max_iterations: 25 ... max_cycles: 150`
    - *[GitHub Repo | alphacrafter/agent/openai/agent.py, Line 467]* `if iteration % self.summary_interval == 0:`
    - *[GitHub Repo | alphacrafter/agent/toolkit/backtest.py, Lines 356-357]* `if days >= 120: days = 120`
    - *[GitHub Repo | alphacrafter/main.py, Line 475]* `self._log_workflow_entry(0, f"miner_{miner_id}",`
  - **Evaluation Replicability**: 评估指标（AR、SR、MDD、IC/ICIR 等）与基线均为量化标准且本地易重算，但仓库未附带论文中的外部基线脚本及原始数据集，且 backtest.py 无风险利率代码（0.0016）与注释（1.6%）及论文附录（1.25%/3.81%）存在明显偏差。
    - *[Paper PDF | Page 16, Appendix B.2]* `1.25% for the Chinese market ... 3.81% for the U.S.`
    - *[GitHub Repo | alphacrafter/agent/toolkit/backtest.py, Lines 257-258]* `risk_free_rate = 0.0016 # (1.6%) annualized`
    - *[GitHub Repo | alphacrafter/sim/exchange_a.py, Line 47]* `self.commission_rate = 0.0002`
  - **Domain Adaptation Effort**: 数据接口通过 sandbox/persistent 下的标准 CSV/JSON 文件解耦，get_stock_data.py 对缺失 PE/PS/PB/DYR 列有自动容错逻辑，替换本地 ETF 行情数据改动较小；若无新闻与财报数据需相应禁用/置空两个工具。
    - *[GitHub Repo | alphacrafter/sandbox/template_a/persistent/stock_data/template.csv, Line 1]* `date,open,close,high,low,volume,change,pct_change`
    - *[GitHub Repo | alphacrafter/agent/toolkit/get_stock_data.py, Line 65]* `available_cols = [col for col in required_cols`

### AlphaPareto: Formulaic Alpha Discovery with LLM-Guided Multi-Objective Reinforcement Learning (Q=60, F=74)
- **Repo**: `found` https://github.com/BiQiBaoWinner/AlphaPareto
- **Adaptation Effort**: 低-中（预计 0.5–1 天：核心特征仅需 Open/High/Low/Close/Volume/Vwap，重写或封装 alphagen_qlib/stock_data.py 为本地 ETF 格式并调整 c_override 与日期切分即可）
- **Reproduction Cost (API / Compute)**: 低 API 成本 / 中-高本地算力（AlphaPareto 本体仅使用 Ollama 本地冻结模型如 qwen-embed:4b，LLM API 费用约 $0；但需至少 1 张大显存 GPU，单次运行约 7–8 GPU-hours；若复现 AlphaAgent/RD-Agent 基线则需额外 DeepSeek API 预算）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低（AlphaPareto 仅向冻结 LLM 输入匿名数学因子表达式与权重 JSON，不含股票代码、日期或历史新闻，LLM 直接记忆行情泄露风险低；但测试期 2024/07–2025/06 与 Qwen-Embedding-4B / DeepSeek-R1 预训练时间窗口存在部分重叠，且 Qlib 成分股与 20 日前瞻标签 real_end_time 在迁移到 ETF/实盘时需严格核查生存者偏差与样本外重测）
- **Critical Blockers**: 高算力门槛（完整复现论文全部表格）：附录 K 披露单次训练需 1× RTX PRO 6000 (96GB VRAM) + 64 CPU workers 运行 7–8 小时，主对比/缩放/消融共 5,280 GPU-hours, 论文与代码存在多处配置不一致：README 下载目录为 cn_data_2024h1 而 scripts/rl.py 指向 cn_data_rolling；config.py 注释了 Sign/Rank 且 DELTA_TIMES 为 [1,5,10,20,40]（论文表 5 为 {10,20,30,40,50}）；default_steps 亦有差异, 依赖与环境小缺陷：AlphaPareto/requirements.txt 未列出 requests（llm_features.py 导入）、无 Dockerfile、cuda:0 硬编码，且 linear_alpha_pool.py:267 异常分支引用未定义变量 e；scripts/rl.py:413 存在 fire.Fire(main(...)) 误用, 组合回测脚本未定位：因工具调用预算限制，未能在仓库中核验附录 G 描述的月频 Top-50 组合回测脚本（IC/RRE/PFS/DH 评估脚本已确认完整）

  - **System Design & Prompt Transparency**: 架构与核心 Prompt 完全透明，论文附录与代码库实现高度一致（冻结本地 LLM 编码因子池 JSON + LSTM 融合 + MaskPPO）。
    - *[Paper PDF | Pages 12-14, Appendix B]* `[Role Definition] You are the Chief Investment Officer`
    - *[GitHub Repo | AlphaPareto/alphagen/rl/llm_features.py, Lines 6-7, 23-92]* `_DEF_MODEL = "qwen-embed:4b"; requests.post(resolved_endpoint)`
    - *[GitHub Repo | AlphaPareto/alphagen_llm/prompts/system_prompt.py, Lines 2-45]* `EXPLAIN_WITH_TEXT_DESC = """You are an expert quant`
  - **Engineering & Environment Viability**: 核心 RL 训练、因子计算与多目标求解代码链路完整可追踪（非空壳仓库），但缺乏 Dockerfile、依赖版本较旧且存在路径不一致与小缺陷。
    - *[GitHub Repo | AlphaPareto/requirements.txt, Lines 7-13]* `qlib==0.0.2.dev20; stable_baselines3==2.0.0; torch==2.0.1`
    - *[GitHub Repo | AlphaPareto/scripts/rl.py, Lines 209, 232, 413]* `initialize_qlib("~/.qlib/qlib_data/cn_data_rolling")`
    - *[GitHub Repo | AlphaPareto/alphagen/models/linear_alpha_pool.py, Lines 267-268]* `except Exception: print(..., str(e)) # 未绑定变量 e`
    - *[GitHub Repo | README.md, Line 53]* `target_dir ~/.qlib/qlib_data/cn_data_2024h1`
  - **Control Flow & Hidden Black-boxes**: 最大表达式长度、因子池字节截断、Lambda 求解器与 RL 超参均公开，但论文附录与默认代码配置存在多处差异（算子集、时间窗、总步数与默认模型名）。
    - *[GitHub Repo | AlphaPareto/alphagen/rl/env/wrapper.py, Line 20]* `MAX_POOL_STATE_BYTES = 8192`
    - *[GitHub Repo | AlphaPareto/alphagen/config.py, Lines 5, 8-19]* `MAX_EXPR_LENGTH = 15; DELTA_TIMES = [1, 5, 10, 20, 40]`
    - *[GitHub Repo | AlphaPareto/alphagen/models/linear_alpha_pool.py, Lines 214-218]* `solve_lambda(batch_reward_vec, lr=0.01, steps=500)`
    - *[Paper PDF | Page 16, Appendix E Table 7]* `cRRE 0.95; cPFS 0.93; cDH 0.80; Total step 250,000`
  - **Evaluation Replicability**: IC 与四维目标（PPS/RRE/PFS/DH）指标代码完整且采用标准量化基线；但附录 G 所述的 Top-50 月频调仓回测脚本未能在本轮审计中定位核验。
    - *[GitHub Repo | AlphaPareto/alphagen/rl/compute_metrics.py, Lines 64-73, 233-347]* `def compute_batch_metrics(..., window_size=252, step_size=20)`
    - *[Paper PDF | Page 9, Table 2]* `AlphaPareto: AV 58.92%, MDD -18.12%, IR 2.62, SR 2.59`
    - *[Paper PDF | Page 17, Appendix G]* `top 50 stocks; 15 basis points per side; SH.000001`
  - **Domain Adaptation Effort**: 数据加载通过 StockData 类与 QlibDataLoader 高度解耦，仅依赖 OHLCV+VWAP 6 个基础特征，替换本地 ETF 数据接口改动量较小。
    - *[GitHub Repo | AlphaPareto/alphagen_qlib/stock_data.py, Lines 29-42, 78-86]* `features = ['$' + f.name.lower() for f in self._features]`
    - *[GitHub Repo | AlphaPareto/scripts/rl.py, Lines 236-248]* `segments = [('2013-07-01', '2023-06-30'), ...]`

### AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay (Q=66, F=68)
- **Repo**: `found` https://github.com/RndmVariableQ/AlphaAgent
- **Adaptation Effort**: 低至中（预计 2-4 小时：编写 ETF parquet 适配脚本对齐 (datetime, instrument) 列名，启用 --no-fundamentals，并调整 prompts.py 中的 A 股/行业中性化提示及 decile 分组/截面相关性阈值）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU，纯 LLM API + CPU Numba/Pandas。单次仓库默认 AgentScope 会话约 10-50 次调用、预计 $0.5-$5；完整复现论文 20 trials × 5 rounds 实验预计需 200-600+ 次推理模型调用，使用 DeepSeek-R1/o1 约 $10-$80）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文回测窗口为 2021-01-01 至 2024-12-31，早于 DeepSeek-R1（2025）与 OpenAI-o1 的知识截止日期，存在潜在市场机制/热门因子记忆泄露风险；此外仓库 submit 去重在 train-start~val-end 全区间计算且 eval_factor 先在全量 panel 求值再切片，尽管时序算子向后计算，仍建议严格隔离样本外（2025+）重测并核查成分股生存者偏差）
- **Critical Blockers**: 论文与当前仓库存在重大版本漂移：KDD 2025 论文描述的是 CSI 500/S&P 500 上的三智能体（Idea/Factor/Eval）+ AST 相似度/复杂度正则化框架，而 GitHub main 分支已重构为面向 A 股 CSI 1000 的单 AgentScope FactorMiner + 截面相关去重框架，无法直接复现论文 Table 2。, 论文 PDF 共 10 页且无 Appendix，缺失原始三智能体 Prompt 模板及关键超参（alpha_1..3, beta_1..3）具体取值。, 当前仓库仅含因子截面指标评估（IC/ICIR/RankIC/MLS-FMB），缺少论文中报告 AR/IR/MDD 的组合层回测脚本与对比基线代码。

  - **System Design & Prompt Transparency**: 仓库公开了完整可执行的单 AgentScope ReAct 挖掘 Prompt 与 DSL 算子框架，但当前 main 分支已大幅重构，与论文所述的三智能体（Idea/Factor/Eval）及 AST 正则化架构存在明显版本漂移，且论文无附录披露原始 Prompt。
    - *[Paper PDF | Page 5, Section 3.2.2]* `ER(f,h) = beta1*S(f) + beta2*C(h,d,f) + beta3*log(1+|F_f|)`
    - *[Paper PDF | Page 6, Section 3.3]* `Factor Agent... Eval Agent... closed-loop mechanism to continuously optimize`
    - *[GitHub Repo | alphaagent/factor/mining/prompts.py, Lines 18-28]* `FACTOR_MINING_INTERFACE_PROMPT = """你是一名量化研究自主智能体，专注于**A 股日频** alpha 因子`
    - *[GitHub Repo | alphaagent/factor/mining/agentscope_run.py, Lines 77-80]* `Agent(name="FactorMiner", system_prompt=system_prompt, model=_build_model(...))`
  - **Engineering & Environment Viability**: 代码库非空壳（141 个文件），核心 LLM 调用、DSL 求值与因子评估链路完整且依赖较新（Python>=3.11 + uv），但缺少 Dockerfile、硬编码清华镜像源，且默认数据依赖 Tushare Token 或百度网盘数据包。
    - *[GitHub Repo | pyproject.toml, Lines 5-21]* `requires-python = ">=3.11" ... mining = ["openai>=1.0", "agentscope>=2.0.0"]`
    - *[GitHub Repo | pyproject.toml, Lines 37-38]* `[tool.uv] index-url = "https://pypi.tuna.tsinghua.edu.cn/simple"`
    - *[GitHub Repo | alphaagent/factor/mining/loop.py, Lines 25-29]* `def _chat_with_retry(...): return client.chat.completions.create(**req)`
    - *[GitHub Repo | alphaagent/dsl/eval.py, Lines 33-41]* `from alphaagent.dsl.core.parser import parse_multi_line_expression`
    - *[GitHub Repo | README.md, Lines 46-47]* `Baidu Netdisk: pan.baidu.com/s/... File: alphaagent-data-20260703.zip`
  - **Control Flow & Hidden Black-boxes**: 仓库中循环上限、上下文压缩比例、并行工具调用及入库去重阈值（|corr|<=0.8）均显式配置；但 temperature 默认为 None（依赖 API 默认值），且论文未在正文或附录给出 alpha/beta 正则化权重数值。
    - *[Paper PDF | Page 4-5, Section 3.2.2]* `alpha is a weighting parameter set to 0.5... beta1, beta2, beta3`
    - *[GitHub Repo | alphaagent/factor/mining/agentscope_run.py, Lines 76-91]* `ContextConfig(trigger_ratio=0.75, reserve_ratio=0.15, tool_result_limit=5000)`
    - *[GitHub Repo | alphaagent/factor/mining/config.py, Lines 16-27]* `model="gpt-4o-mini", temperature=None, max_turns=16, max_cs_corr=0.8`
    - *[GitHub Repo | scripts/factor_mining_agentscope.py, Lines 65-75]* `--max-turns default=5, --max-tool-calls-per-round default=8`
  - **Evaluation Replicability**: 仓库完整实现了截面 IC、ICIR、RankIC、lag-1 自相关、十分组单调性与 MLS-FMB 检验，但缺少论文 Table 2 中的组合回测指标（AR、IR、MDD）及全部 9 个对比基线实现，无法一键复现论文表格。
    - *[Paper PDF | Page 7, Table 2]* `CSI 500 & S&P 500 (2021-01-01 to 2024-12-31): IC, ICIR, AR, IR, MDD`
    - *[GitHub Repo | alphaagent/factor/metrics.py, Lines 49-103]* `def cross_sectional_ic(...) / def cross_sectional_rank_ic(...)`
    - *[GitHub Repo | alphaagent/factor/eval.py, Lines 81-99]* `return {"ic": cs["ic"], "icir": cs["icir"], "rank_ic": cs["rank_ic"], "mls_fmb": ...}`
    - *[GitHub Repo | alphaagent/factor/mining/submit.py, Lines 26-44]* `check_delivery_metrics: abs(ic)>=0.005, abs(icir)>0.1, coverage>0.9`
  - **Domain Adaptation Effort**: 数据拉取与离线 panel 构建高度解耦（标准 (datetime, instrument) MultiIndex parquet），替换为本地 ETF 数据只需适配字段与关闭基本面/行业中性化，并注意 ETF 池规模对十分组与 min_pairs 的约束。
    - *[GitHub Repo | alphaagent/data/panel.py, Lines 1-4]* `本模块不联网：panel 由本地 hq 缓存离线构建。`
    - *[GitHub Repo | alphaagent/data/market_fetch.py, Lines 6-9]* `hq 宽表 schema：索引 (datetime, instrument)，列 open/high/low/close/...`
    - *[GitHub Repo | scripts/factor_mining_agentscope.py, Lines 57-60]* `--no-fundamentals: 不载入基本面列(funda_*)，适合只挖价量因子`

### FactorMiner: A Self-Evolving Agent with Skills and Experience Memory for Financial Alpha Discovery (Q=43, F=84)
- **Repo**: `found` https://github.com/minihellboy/factorminer
- **Adaptation Effort**: 低（预计 1-2 小时；仅需将本地 ETF OHLCV+成交额数据整理为标准 CSV/Parquet 字段并在 YAML 配置中修改 train_period/test_period/frequency，无需改动核心引擎代码）
- **Reproduction Cost (API / Compute)**: 低（默认 NumPy/Bottleneck 可纯 CPU 运行，无需 GPU；单次挖满 110 个因子在 batch_size=40 下通常约需 10-50 次 LLM API 调用，使用 Flash/DeepSeek 等模型且开启 prompt caching 时预计 $0.5-$5；若启用 DeepSeek thinking max_tokens=393216 或不设 -n 上限则费用会上升）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文主实验训练 2024、测试 2025 并使用较新的 Gemini 3.0 Flash，时间窗口早于/重叠于模型发布；但因系统仅基于数值 OHLCV 算子生成公式树而非直接读取股票代码或新闻，直接知识泄露风险低于文本/交易 Agent，且表 4 补测了 2026-01~03 样本外表现。需注意自建数据时应使用成分股 point-in-time 列表避免生存者偏差）
- **Critical Blockers**: 非运行阻断但影响 1:1 数值对齐：原论文 CSI300/500/1000 及 Binance 10 分钟高频数据集未随仓库打包，需自备行情数据。, 仓库中 alpha101_classic/alpha101_adapted 为部分目录，gplearn/alphaforge_style/alphaagent_style 为代理实现（proxy），严密复现 Table 1 需自行接入完整外部基线。, 论文正文使用 Gemini 3.0 Flash，而仓库默认配置为 gemini-2.0-flash，且默认 max_iterations: 0 无自动调用上限（建议运行时显式传入 -n 参数控制预算）。

  - **System Design & Prompt Transparency**: 论文未在附录完整贴出 Prompt 原文，但匹配的开源仓库提供了完整的 System/User Prompt 动态构建器、60+ 算子表及 RalphLoop 编排实现。
    - *[Paper PDF | Page 11, Appendix A]* `Each symbolic factor α ∈ P is an expression tree built from raw feature references ... and a curated library of 60+ typed operators`
    - *[GitHub Repo | factorminer/agent/prompt_builder.py, Lines 102-130]* `def build_system_prompt(*, features: list[str] | None = None, asset_class: str | None = None) -> str:`
    - *[GitHub Repo | factorminer/core/ralph_loop.py, Lines 1-14]* `Implements Algorithm 1 from the FactorMiner paper. The loop iteratively: 1. Retrieves memory priors ... 5. Evolves the experience memory`
  - **Engineering & Environment Viability**: 仓库工程成熟度高（541 个文件、MIT 协议、CI 完备），核心执行链路真实可执行且默认纯 CPU/NumPy 即可运行，无强制 GPU 依赖。
    - *[GitHub Repo | pyproject.toml, Lines 12-35]* `requires-python = ">=3.12" ... dependencies = ["bottleneck>=1.4", "numpy>=1.24", "pandas>=2.0", "scipy>=1.11"`
    - *[GitHub Repo | factorminer/agent/llm_interface.py, Lines 192-235]* `class OpenAIProvider(LLMProvider): ... client_kwargs = {"api_key": self.api_key, "timeout": self.timeout_s}`
    - *[GitHub Repo | README.md, Lines 34-40]* `uv sync --group dev --extra llm ... The base install needs neither Torch nor a GPU.`
  - **Control Flow & Hidden Black-boxes**: 论文给出准入/替换阈值但省略温度与停止条件，仓库配置完整暴露了 temperature、max_tokens、截断重试及记忆窗口，但默认 max_iterations=0 无自动配额上限。
    - *[Paper PDF | Page 11, Appendix A]* `defaults τIC = 0.04 and θ = 0.5 ... IC(α) ≥ 0.10 ∧ IC(α) ≥ 1.3 IC(g)`
    - *[GitHub Repo | factorminer/configs/default.yaml, Lines 25-46]* `target_library_size: 110 ... batch_size: 40 ... max_iterations: 0 # no automatic quota.`
    - *[GitHub Repo | factorminer/configs/default.yaml, Lines 183-206]* `provider: "google" ... model: "gemini-2.0-flash" ... temperature: 0.8 ... max_tokens: 4096`
    - *[GitHub Repo | factorminer/agent/factor_generator.py, Lines 23, 189-195]* `MAX_CONSECUTIVE_TRUNCATIONS = 3 ... if self._consecutive_truncations >= MAX_CONSECUTIVE_TRUNCATIONS: raise`
  - **Evaluation Replicability**: 采用标准 Rank IC/ICIR（绝对值汇总）、|ρ| 及 Lasso/XGBoost 组合评估且代码库完整实现，但仓库中外部基线多为代理实现且不含原论文数据集。
    - *[Paper PDF | Page 7, Table 1]* `All reported IC and ICIR use the paper's absolute-IC summary: |E[IC_t]| and |E[IC_t]|/std(IC_t).`
    - *[GitHub Repo | factorminer/evaluation/metrics.py, Lines 107-113]* `def compute_rank_ic(signals: np.ndarray, returns: np.ndarray) -> np.ndarray:`
    - *[GitHub Repo | docs/reproducibility.md, Lines 238-241]* `Exact paper datasets, full external baselines, and A100 timing measurements are not bundled. ... gplearn, alphaforge_style, and alphaagent_style are proxies.`
  - **Domain Adaptation Effort**: 数据加载模块高度解耦，原生支持 CSV/Parquet/HDF5 与常见列名别名及重采样/严格校验 CLI，替换本地 ETF 数据几乎无需改动核心代码。
    - *[GitHub Repo | factorminer/data/loader.py, Lines 25-47]* `REQUIRED_COLUMNS = ["datetime", "asset_id", "open", "high", "low", "close", "volume", "amount"]`
    - *[GitHub Repo | docs/reproducibility.md, Lines 21, 39]* `uv run factorminer validate-data path/to/market_data.csv --strict`

### Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining (Q=42, F=76)
- **Repo**: `found` https://github.com/gaussleescorpio/alphamcts
- **Adaptation Effort**: 低（预计 1-2 小时：按 date,open,high,low,close,volume[,vwap] 整理本地 ETF CSV 并关闭市值/行业中性化即可复用 csv_loader.py；若需对接 OpenAI/DeepSeek API，另需约 30-50 行 LLMClient 适配器代码）
- **Reproduction Cost (API / Compute)**: 中（无需 GPU，纯 LLM API + CPU 即可运行；据论文 Table 8，单次在 CSI 300 挖掘 100 个因子约耗时 1.94–6.91 小时，消耗约 2,400–3,300 万总 Tokens，API 费用约 $3.52–$68.69：Gemini-2.0-flash-lite 约 $3.52、DeepSeek-v3 约 $7.93、GPT-4.1 约 $68.69，含云端 48 核 CPU 服务器总计 $7.54–$74.40）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文 A 股回测测试期为 2021-01 至 2024-11、美股 S&P500 为 2016-01 至 2020-10，均早于 GPT-4.1/DeepSeek-v3/Gemini-2.0 知识截止日；但 LLM 仅生成抽象量价符号公式而不输入股票代码或新闻，且附录 H Table 5 做过直出因子泄漏对照实验，GPT-4.1 RankIC=0.0242 远低于 MCTS 的 0.0714；仍需注意候选公式在训练集上挑最佳参数集的选择偏误，建议在 2025+ 严格样本外 ETF 数据重测）
- **Critical Blockers**: 论文正文及附录未提供官方作者 GitHub 链接；当前定位的 gaussleescorpio/alphamcts 为非官方第三方复现仓库（1 star），无 Dockerfile。, 仓库真实 LLM 后端仅实现 cursor-sdk（依赖 CURSOR_API_KEY 且忽略 temperature 参数），若复现论文所用的 GPT-4.1 / Gemini-2.0-flash-lite / DeepSeek-v3 需自行补充轻量级 OpenAI 兼容客户端适配器。, 仓库未包含 Qlib 适配器及非 LLM 对比基线（GP/DSO/AlphaGen/AlphaForge/RiskMiner/AlphaAgent），且缺少 Refinement Suggestion 的官方逐字 Prompt。

  - **System Design & Prompt Transparency**: 论文附录 K 完整公开了 4 个核心 Prompt 模板及算法伪代码，且非官方复现仓库完整还原了对应 Prompt 与 MCTS+FSA 架构（仅 Refinement Suggestion Prompt 未逐字印刷，需按正文描述编写）。
    - *[Paper PDF | Pages 27-31, Appendix K (Figs. 15-18)]* `Alpha Portrait Generation Prompt... Alpha Formula Generation Prompt... Overfitting Risk Assessment Prompt... Alpha Refinement Prompt`
    - *[GitHub Repo | src/alphamcts/llm/prompts.py, Lines 1-6]* `The four core prompts are reproduced faithfully; a fifth prompt (refinement suggestion generation) is described but not printed verbatim`
    - *[GitHub Repo | src/alphamcts/mcts/search.py, Lines 53-92]* `class MCTSTree... virtual expansion action... uct_virtual = node.score + self.c * math.sqrt(log_n / n_virtual)`
  - **Engineering & Environment Viability**: 仓库非空壳，含完整可执行链路（CLI、MCTS、FSA、因子求值、回测）及干净的 Python>=3.10 依赖清单；但为非官方第三方复现，缺少 Dockerfile 及 OpenAI/DeepSeek 通用 API 客户端（仅内置 mock 与 cursor-sdk）。
    - *[GitHub Repo | requirements.txt, Lines 1-7]* `numpy>=1.24 pandas>=2.0 PyYAML>=6.0 lightgbm>=4.0 scikit-learn>=1.3 pytest>=7 cursor-sdk`
    - *[GitHub Repo | src/alphamcts/cli.py, Lines 74-132]* `def cmd_mine... AlphaMiner(agent, evaluator, zoo, ...)`
    - *[GitHub Repo | src/alphamcts/expression/formula.py, Lines 121-174]* `def from_json... formula.validate(fields, window_range)`
    - *[GitHub Repo | src/alphamcts/llm/cursor_client.py, Lines 42-56]* `from cursor_sdk import Agent, AgentOptions... result = Agent.prompt(...)`
  - **Control Flow & Hidden Black-boxes**: 核心控制流超参在论文与配置中均透明披露，但默认真实 LLM 后端 cursor-sdk 会忽略 temperature 参数，且复现仓库额外引入了第 6 个评估维度 monotonicity 与启发式过拟合评分选项。
    - *[Paper PDF | Pages 16-17, Appendix F & G]* `Algorithm 1... few-shot examples is set to 1... frequent subtrees to be avoided is set to 3... T = 1... η = 50%`
    - *[GitHub Repo | configs/default.yaml, Lines 14-49]* `initial_budget: 3, budget_increment: 1, max_budget: 12, max_correction_attempts: 3, temperature_generate: 1.0`
    - *[GitHub Repo | src/alphamcts/llm/cursor_client.py, Lines 6-7]* `Note: the Cursor SDK does not expose a sampling temperature, so the temperature argument is accepted... and ignored.`
    - *[GitHub Repo | src/alphamcts/evaluation/evaluator.py, Line 41]* `DIMENSIONS = ("effectiveness", "stability", "turnover", "diversity", "overfitting", "monotonicity")`
  - **Evaluation Replicability**: 评估指标（IC/RankIC/AER/IR）与组合模型（LightGBM/MLP）为量化标准且仓库已实现，但未包含 Qlib 适配器及论文对比基线（GP/DSO/AlphaGen/AlphaForge/RiskMiner/AlphaAgent）。
    - *[Paper PDF | Page 17, Appendix G]* `LightGBM... 32 leaves... 200 estimators... max depth 8... MLP... 256, 128, and 64 units... dropout rate of 0.3`
    - *[GitHub Repo | src/alphamcts/model/combiner.py, Lines 129-165]* `def _fit_lightgbm... lgb.LGBMRegressor... def _fit_mlp... _fit_mlp_torch... MLPRegressor`
    - *[GitHub Repo | src/alphamcts/model/combiner.py, Lines 283-307]* `ic = float(ic_series(pred, fwd).mean())... rank_ic... backtest_topk_dropn(pred)`
  - **Domain Adaptation Effort**: 数据层高度解耦，csv_loader.py 可直接读取每标的 OHLCV CSV 目录并在缺少 vwap 时自动近似，迁移至本地 ETF 数据改动极小。
    - *[GitHub Repo | src/alphamcts/data/csv_loader.py, Lines 18-40]* `def load_csv_dir... _REQUIRED = ("open", "high", "low", "close", "volume")... df["vwap"] = (open+high+low+close)/4.0`
    - *[GitHub Repo | README.md, Lines 60-69]* `The data layer is pluggable... csv: a directory of per-instrument CSVs with columns date,open,high,low,close,volume[,vwap]`

### CosmosAlpha: Multi-Relational Graph Search with Pareto-Guided Exploration for LLM-Driven Alpha Mining (Q=45, F=70)
- **Repo**: `found` https://github.com/wzhmtldswz/CosmosAlpha
- **Adaptation Effort**: 中低（预计 0.5-1 天：仓库已解耦 Market/Exposure/Mask 三个 Qlib provider，迁移至本地 ETF 数据需构建对应 Qlib 二进制目录，并处理 ETF 缺失的 industry_id/log_mkt_cap/free_turn 等股票专属特征、禁用或改造 indneutralize 算子、调整 TopK-Drop 的 K=50 持仓规模与涨跌停阈值）
- **Reproduction Cost (API / Compute)**: 中低（无需 GPU，仅需 CPU 运行 LightGBM/Qlib 与 OpenAI 兼容 LLM API；据附录 C.4 与 Table 23，单次 Graph 实验约 680 次调用、3.98M tokens（1.56M 输入 + 2.41M 输出），DeepSeek 类模型预计 $2-$15/次，若使用 GPT-5.6-Sol 等高价闭源模型约 $10-$40+/次，累计调用耗时约 2.2-6.9 小时；若完整复现 3 次独立实验及 5 个滚动窗口则总成本放大约 8-10 倍）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（量化数据与回测切分规范：挖掘/训练期 2010-2019、验证期 2019-2020、样本外测试期 2021-2025，含历史成分股 point-in-time 掩码、t+1 开盘成交及 0-20bps 成本回放；但论文所用 DeepSeek-V4-Flash/GPT-5.6-Sol/Kimi K3 等 2026 年模型预训练知识覆盖整个 2010-2025 周期，且 LLM 已知研究域为 CSI 300/500，仍存在将 2020-2025 年间已发表 A 股因子文献经验隐式引入搜索空间的潜在知识泄露风险，建议在 2026+ 纯样本外重测）
- **Critical Blockers**: 静态源码深查受限：本次审计环境中 read_github_file 对该仓库全部路径（含已确认存在的 README.md）均返回 not_found，无法逐行核验 src/cosmosalpha/llm/prompts.py、因子计算引擎及回测脚本内部是否存在 TODO/占位符或与附录的细微差异（因此在未直接核验 .py 正文的情况下对可行性评分做保守封顶）。, 单次运行延迟较高且依赖特定闭源/托管模型：附录 C.4 报告 DeepSeek-V4-Flash 在 100 次扩展预算下平均累计 LLM 调用耗时约 6.17 小时（约 3.98M tokens）；部分第三方 OpenAI 兼容接口可能不支持论文默认的 DeepSeek-V4-Flash / GPT-5.6-Sol / Kimi K3 或 JSON mode + Reasoning 档位参数。

  - **System Design & Prompt Transparency**: 多关系图搜索架构、DSL 算子目录与全部 6 个版本化 Agent Prompt 模板及 JSON 输出契约在附录 D/E 中高度透明披露，仓库中存在对应 prompts.py 与 protocol.py。
    - *[Paper PDF | Page 28, Appendix D, Table 11]* `The candidate-generation pipeline separates semantic factor design from expression synthesis.`
    - *[Paper PDF | Page 29, Appendix D.2]* `You are the CosmosAlpha Hypothesis Agent. Produce one falsifiable daily equity-factor hypothesis`
    - *[Paper PDF | Page 30, Appendix D.3]* `You are the CosmosAlpha Graph Factor Design Agent. Produce a parent-grounded mutation`
    - *[GitHub Repo | Repository file tree (inspect_github_repo)]* `src/cosmosalpha/llm/prompts.py; src/cosmosalpha/agents/protocol.py`
  - **Engineering & Environment Viability**: 仓库结构完整（132 个文件，MIT 协议，含 CI/文档/Zenodo 数据集及 Python 3.12+Qlib+LightGBM 安装指引），但受限于工具读取单文件返回 not_found，未能完成核心 .py 源码的逐行实查。
    - *[GitHub Repo | README.md, Lines 21-29]* `conda create -n cosmosalpha -c conda-forge python=3.12 pip -y; python -m pip install ".[model]"`
    - *[GitHub Repo | README.md, Lines 44-52]* `Download data.zip from Zenodo (https://zenodo.org/records/23857833/files/data.zip?download=1)`
    - *[GitHub Repo | README.md, Lines 124-132]* `python -m cosmosalpha --smoke-loop`
    - *[Paper PDF | Page 25, Appendix C.5]* `requires Python >= 3.12, LightGBM >= 4.6, < 5, and Qlib >= 0.9.7, < 0.10.`
  - **Control Flow & Hidden Black-boxes**: LLM 温度、Reasoning 档位、Token 上限、历史截断、修复重试、Graph Flow 阻尼系数及停止条件均已明确量化公开，无明显控制流黑盒。
    - *[Paper PDF | Page 23, Appendix C.4, Table 8]* `DeepSeek-V4-Flash | Temperature: 0.0 | Reasoning control: Maximum`
    - *[Paper PDF | Page 23, Appendix C.4]* `at most 32,000 input tokens, retains up to four history items, and requests at most 12,000 output tokens.`
    - *[Paper PDF | Page 24, Appendix C.4, Table 7]* `Graph Flow coefficient γ = 0.75; At most 100 iterations; tolerance 10−8`
    - *[Paper PDF | Page 19, Appendix A.5, Algorithm 1]* `while fewer than B expansion attempts have been used do ... if no eligible parent can be selected then break`
    - *[Paper PDF | Page 23, Appendix C.2, Table 5]* `Expansion cap per node: 5 attempts; Expression-repair attempts: At most 2`
  - **Evaluation Replicability**: 评估基线、指标定义、LightGBM 超参、Qlib TopK-Drop 回测规则及交易成本敏感性（0/5/10/20 bps）全部标准且公开，且附带基线仓库链接与 Zenodo 数据快照。
    - *[Paper PDF | Page 21, Appendix B.3]* `A = 238 ... ARR = A r̄, IR = √A r̄ / sr; signed MDD`
    - *[Paper PDF | Page 25, Appendix C.5, Table 9]* `TopK-Drop rule: Hold 50 stocks; replace up to 5 daily; Open price; 0.095`
    - *[Paper PDF | Page 26, Appendix C.7]* `Alpha158... https://github.com/microsoft/qlib. GP... gplearn. AlphaGen... alphagen.`
    - *[Paper PDF | Page 50, Appendix K.5, Table 32]* `Cost/side is in bps: 0, 5, 10, 20; CSI 300 transaction-cost sensitivity`
  - **Domain Adaptation Effort**: 数据层通过 Market/Exposure/Mask 三个解耦的 Qlib 二进制 provider 接入，但迁移至 ETF 需替换/裁剪股票专属字段（turn/free_turn）与中性化暴露（industry_id/log_mkt_cap）并调整 TopK 持仓数。
    - *[GitHub Repo | README.md, Lines 48-52]* `Market: qlib_bin | Exposure: qlib_exposure_bin | Mask: qlib_mask_bin`
    - *[Paper PDF | Page 33, Appendix E.1, Tables 13-14]* `DSL fields: open, high, low, close, volume, vwap, turn, free_turn, returns; Context: industry_id, log_mkt_cap`
    - *[GitHub Repo | Repository file tree (inspect_github_repo)]* `src/cosmosalpha/data/providers.py, qlib_industry.py, qlib_mask.py, qlib_universe.py`

### Automate Strategy Finding with LLM in Quant investment (Q=81, F=35)
- **Repo**: `found` https://github.com/kouzhizhuo/Automate-Strategy-Finding-with-LLM-in-Quant-investment
- **Adaptation Effort**: 中高（受限于仓库源码无法读取，若基于论文附录公式与伪代码自行对接 ETF 数据，预计需 1-3 天，并需剔除不适用于 ETF 的个股财报与基本面因子）
- **Reproduction Cost (API / Compute)**: 中（权重门控网络仅 10 个隐层节点，无需 GPU；仅文本/数值财报路径预计需数十至百美元级 LLM API 调用，但若按论文声称处理音视频及图表五模态全量指数成分股数据，多模态 API 成本将显著上升）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（2024 年 9 月提交的论文使用 GPT 类模型回测 2021-2024.01 的 SSE50/CSI300/SP500 行情并直接输入公司名称与财报，回测期早于 LLM 知识截止日期；同时附录 A.7 存在用 2023 年前四季度财报预测当年最后一季度的窗口重叠，且未说明财报公告时点对齐与指数成分股生存者偏差处理）
- **Critical Blockers**: 官方 GitHub 仓库静态核验受阻：虽定位到 kouzhizhuo/Automate-Strategy-Finding-with-LLM-in-Quant-investment（83 Stars），但 inspect_github_repo 与 read_github_file 均返回 not_found，无法确认其核心 LLM Prompt、因子计算及回测脚本是否真实完整或为空壳占位代码, 论文关键复现细节缺失：仅提供 A.7 示例 Prompt（未披露 LLM.Filter/Categorize/GenerateAlphas/CSA/RPA 完整 Prompt），未明确具体 LLM 模型版本、Temperature、音频/视频/图像五模态数据管线与获取来源, 回测指标口径存在明显异常：第 6 页 SSE50 回测报告 Sharpe 为 0.287，而第 8 页 Table 9/10 敏感性分析报告 Sharpe 高达 11.39 与 13.33，第 7 页报告 H1 2022 标普 500 基准收益为 -44.22%，复现对标困难, 附录 A.7 存在时间窗口重叠隐患：测试说明要求使用 2023 年前 4 个季度财报预测 SSE50 在 2023 年最后一个季度表现，存在潜在未来信息泄露

  - **System Design & Prompt Transparency**: 论文给出三阶段架构、双 Agent 设计（CSA/RPA）、伪代码与因子公式，但仅在附录提供一份高层次示例 Prompt，缺失各核心模块完整 Prompt；仓库源码未能成功读取核验。
    - *[Paper PDF | Page 4, Section 3.3]* `Confidence Score Agent (CSA) and Risk Preference Agent (RPA)`
    - *[Paper PDF | Page 17, Appendix A.7]* `A.7 Sample prompt for Seed Alpha selection`
    - *[Paper PDF | Page 16, Appendix A.5]* `which presumably evaluates historical performance`
  - **Engineering & Environment Viability**: 通过 PDF 前缀与 GitHub 搜索均已定位到官方 Python 仓库（83 Stars, 27 Forks），但静态检查工具返回 not_found（对同账户及关联仓库均如此），无法核验依赖文件、真实代码及完整执行链路。
    - *[Paper PDF | Page 1, Abstract]* `https://github.com/kouzhizhuo/Auto mate-Stra`
    - *[GitHub Repo | search_github_repos metadata]* `language: Python, stars: 83, forks: 27`
    - *[GitHub Repo | inspect_github_repo / README.md]* `status: not_found`
  - **Control Flow & Hidden Black-boxes**: 论文公开了权重系数与轻量级神经网络超参敏感性表，但缺失具体 LLM 版本快照、Temperature、输出解析/重试机制、阈值 X/τ 取值及多模态输入到打分的确切控制流。
    - *[Paper PDF | Page 8, Table 9]* `0.6 0.4 8.70 10.37 11.39`
    - *[Paper PDF | Page 8, Table 10]* `10 0.001 32 0.001 13.33`
    - *[Paper PDF | Page 16, Appendix A.5 (Algorithm 1)]* `if final_score > X then`
  - **Evaluation Replicability**: 采用标准指数（SSE50/CSI300/SP500）、标准指标与 top-k/drop-n 组合重构，但未明确 k/n 参数与交易成本，且正文中 Sharpe 等核心指标存在显著口径不一致（0.287 vs 11.39-13.33）。
    - *[Paper PDF | Page 6, Section 4]* `Sharpe: 0.287, Sortino 2: 0.208, Calmar 3: 1.052`
    - *[Paper PDF | Page 7, Section 4]* `12.78% in CSI300, 2.77% in SP500`
    - *[Paper PDF | Page 17, Appendix A.8]* `using a top-k/drop-n selection framework`
  - **Domain Adaptation Effort**: 附录 A.3 中的动量、均值回归、波动率与技术指标可直接迁移至 ETF OHLCV 数据，但基本面/成长/质量类公司财报因子不适用于 ETF 需剔除或替换；因仓库无法读取，无法评估 data_loader 解耦程度。
    - *[Paper PDF | Page 5, Table 1]* `Open, High, Low, Close, Volume, VWAP`
    - *[Paper PDF | Page 14, Appendix A.3]* `Price-to-Earnings Ratio (P/E) (CLOSE / EPS)`
    - *[GitHub Repo | inspect_github_repo]* `status: not_found`

### AlphaDiverse: Post-Training Local Quantitative Research Agents for Diverse Exploration in Alpha Factor Mining (Q=44, F=68)
- **Repo**: `found` https://github.com/FtShare-Lab/AlphaDiverse
- **Adaptation Effort**: 中（预计 1-2 天：需在外部构建含 Level1/Alpha20 基础因子及收益标签的 ETF Parquet 面板，并修改 alphadiverse/experiment.py 中的 _shsz 沪深 A 股代码正则校验与 config.py 中的基准配置）
- **Reproduction Cost (API / Compute)**: 运行开源智能体闭环（低）：单市场 20 轮约 1.0–1.3M 输入 + 0.08–0.53M 输出 tokens，API 费用约 $2.19–$7.28/次（无需 GPU），本地 Qwen3.8-27B 推理约 1.44 H200 GPU-hours。完整复现论文后训练（极高）：需约 72 次 API 轨迹采集（约 $160–$520）及 8×H200 GPU 训练集群（GRPO 阶段共约 13.96M tokens）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低（外层留出测试窗口为 2026 年 1–8 月，内层研究与外层评估严格隔离且含标签重叠清除；LLM 输入仅含因果量价特征及机制元数据，不含股票代码与新闻。潜在注意：若所使用的 2026 年闭源大模型或 Qwen3.8-27B 截止日期覆盖 2026 上半年，仍存在轻微宏观记忆风险，且历史成分股无生存者偏差需用户自备面板保障）
- **Critical Blockers**: 部分开源：仓库仅实现论文第 2.1 节研究智能体闭环，不包含第 2.2–2.3 节的 SFT 数据构造、joint GRPO 后训练源码及微调后的 Qwen3.8-27B LoRA 权重（README 称后续仅计划以 API 形式提供）。, 算力门槛高（仅针对完整复现后训练阶段）：论文附录 C.4 指出 LoRA SFT + joint GRPO 训练使用 8×H200 GPU 集群，并需预先采集 72 次多 API 研究轨迹。, 缺少数据下载与预处理管线：仓库要求用户自行准备含日频/分钟频特征、O2O 超额收益标签与逐日历史成分股的 Parquet 面板。, 回测未计交易成本：论文附录 C.2 明确说明报告组合收益为费前（gross of trading costs）口径。

  - **System Design & Prompt Transparency**: Section 2.1 的多智能体研究闭环（Planner/Realizer/Analysis/Retrieval/Execution）Prompt 与 JSON 合约完整公开，但 SFT 与 joint GRPO 后训练流程未开源。
    - *[GitHub Repo | alphadiverse/agent/planner.py, Lines 69-109]* `prompt = {"role": "research_portfolio_planner", "instruction": f"Design exactly {plans_per_round} distinct...`
    - *[GitHub Repo | alphadiverse/agent/analysis.py, Lines 77-93]* `prompt = {"role": "analysis", "instruction": f"Judge which research plans and realized factors are supported...`
    - *[GitHub Repo | README_EN.md, Line 21]* `This repository implements the agent loop in Section 2.1... post-trained models will be made available through an API`
    - *[Paper PDF | Page 17, Appendix B, Table 8]* `The full economic-mechanism catalogue... Trend and momentum 5; Reversal 6; Liquidity and volume 6`
  - **Engineering & Environment Viability**: 研究闭环代码工程质量高、链路完整且无空壳占位，依赖轻量化且版本现代（纯 CPU 可跑因子评估），但缺少后训练代码与已训练模型权重。
    - *[GitHub Repo | requirements.txt, Lines 1-8]* `numpy>=1.26,<3; pandas>=2.2,<3; pyarrow>=15; scipy>=1.11; scikit-learn>=1.4; lightgbm>=4`
    - *[GitHub Repo | alphadiverse/llm.py, Lines 105-137]* `session.post(cfg.api_base + "/chat/completions", json=body, headers=headers, timeout=(15, cfg.timeout_seconds))`
    - *[GitHub Repo | alphadiverse/operators/runtime.py, Lines 29-150]* `def apply_transform(...) / def apply_operator(...) linear_combo, at_multiply, ts_zscore, ts_rank`
    - *[GitHub Repo | alphadiverse/agent/loop.py, Lines 28-150]* `def run_agent_loop(cfg, data, output, rounds=20, membership_data=None, ...)`
  - **Control Flow & Hidden Black-boxes**: 历史记忆截断窗口、Token 预算缩减、采样温度、超时重试及 GRPO 超参均在代码与附录中明确给出，控制流透明度高。
    - *[GitHub Repo | alphadiverse/agent/planner.py, Lines 27, 125-139]* `DETAILED_HISTORY_ROUNDS = 6; _shrink_to_message_budget(prompt, _planner_messages, token_budget, [("recent_history",)])`
    - *[GitHub Repo | alphadiverse/llm.py, Lines 31-36]* `temperature: float = 0.1; context_window_tokens: int = 131072; max_tokens: int = 8192; timeout_seconds: float = 300.0`
    - *[Paper PDF | Page 19, Appendix B.2]* `learning rate 10^-6, clipping 0.2, KL weight 0.01... temperature 1... up to 4096 response tokens`
  - **Evaluation Replicability**: 评估协议与量化指标（IC/ICIR/RIC/RICIR/ARR/IR/MDD/CR）均为标准口径，仓库已实现严格时序切分与交错持仓组合回测脚本，但收益未计交易费用。
    - *[Paper PDF | Pages 20-21, Appendix C.1-C.2]* `inner period is May 2022–December 2025... 7:1:2 ratio... Reported returns are gross of trading costs.`
    - *[GitHub Repo | alphadiverse/config.py, Lines 15-29]* `inner_start="2022-05-01", outer_start="2026-01-01", fold_train_ratio=0.7, fold_valid_ratio=0.1, fold_test_ratio=0.2`
    - *[GitHub Repo | alphadiverse/portfolio.py, Lines 35-148]* `def staggered_bucket_returns(...) portfolio_mode: "staggered_daily_mark_to_market"`
  - **Domain Adaptation Effort**: 数据加载通过 load_panel 读取本地 Parquet 面板实现解耦，但硬编码了沪深 A 股代码正则且不包含原始行情下载与特征预处理脚本。
    - *[GitHub Repo | alphadiverse/experiment.py, Lines 38-39, 95]* `def _shsz(symbol): return bool(re.fullmatch("(?:6\\d{5}\\.XSHG|[03]\\d{5}\\.XSHE)", str(symbol)))`
    - *[GitHub Repo | docs/data_EN.md, Lines 9-27]* `date, symbol, open, high, low, close, volume, turnover, label_<market>_excess_ret_1d, in_<market>`

### AlphaSchema: Exploring the Space of Trading Semantics for LLM-Based Alpha Mining (Q=22, F=86)
- **Repo**: `found` https://github.com/JingyangYi/AlphaSchema
- **Adaptation Effort**: 低（预计 1-2 小时；无需重写数据加载器，只需将本地 ETF 日线 Parquet/CSV 路径与字段名填入 configs/default_stock_search.json 并按需调整 required_fields）
- **Reproduction Cost (API / Compute)**: 低（仅需 OpenAI 兼容 LLM API，无需 GPU；按论文 80 轮 × 16 计划 = 1,280 计划、DeepSeek-V4-Flash 约 30% 触发 1 次修复估算，单次完整实验约 1,660 次调用，预计 $1-$10；若换用 GPT-5.4 / Claude Opus 4.6 预计 $20-$80）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低-中（虽 2023-2025 测试窗早于部分 2026 模型截止期，但 LLM 仅接收抽象语义 JSON 并生成通用 pandas 函数而不接触股票代码/历史行情/新闻，大幅降低记忆泄露风险；代码层兼具 AST 静态检查与 80% 前缀不变性动态检测。需留意 backend.py 默认 close-to-close 标签、无交易成本及缺乏时变点对点成分股防生存者偏差机制，建议 ETF 实盘复现改用次日 open-to-open 标签并加入费率）
- **Critical Blockers**: 非阻断缺口：开源仓库仅包含单因子挖矿核心与 IC/RankIC 后端，未包含论文 Table 1 的下游 LightGBM 因子合成器、Qlib Top50/Drop5 组合回测脚本、Baseline（Alpha158/RD-Agent/QuantaAlpha 等）及 +FUNDAMENTAL 扩展 schema 文件。, 细节差异：仓库 backend.py 默认使用 close.shift(-5)/close-1 作为前瞻收益标签，而论文 Appendix A 使用 Ref(close,-6)/Ref(close,-1)-1，且论文组合调度使用指数衰减公式而仓库配置为分段阶梯调度。

  - **System Design & Prompt Transparency**: 五维语义空间、Agent 拓扑与全部核心 System/User/Repair Prompts 及 Schema JSON 库均已完整开源，仅缺少 +FUNDAMENTAL 扩展 schema 文件。
    - *[GitHub Repo | prompts/implementation_system.md, Lines 1-17]* `You are a stock cross-sectional factor implementation agent... def F_factor_name(panel: dict[str, pd.DataFrame], period: int = 60)`
    - *[GitHub Repo | prompts/repair_system.md, Lines 1-16]* `You are a factor-code repair agent. Repair implementation failures only... Do not replace or reinterpret the event, context, qualities`
    - *[Paper PDF | Page 13, Appendix D]* `"schema_id": "event.cross_section_effort_result_breakout_rank", "category": "event", "scope": "cross_sectional"`
    - *[GitHub Repo | schemas/stock_alpha/event.json, Lines 1-17]* `"schema_id": "event.gap_fill_or_hold", "category": "event", "family": "gap", "scope": "time_series"`
  - **Engineering & Environment Viability**: 核心执行链路完整且依赖精简现代（Python>=3.10，纯 stdlib LLM 客户端），含 CLI、Demo 与单元测试；但未提供 Dockerfile 与市场数据。
    - *[GitHub Repo | pyproject.toml, Lines 10-18]* `requires-python = ">=3.10" ... joblib>=1.3, lightgbm>=4.0, numpy>=1.24, pandas>=2.0, pyarrow>=14.0, scikit-learn>=1.3`
    - *[GitHub Repo | alphaschema/code_agent.py, Lines 31-42]* `urllib.request.Request(f"{self.base_url}/chat/completions", data=body, headers={"Authorization": f"Bearer {api_key}"})`
    - *[GitHub Repo | alphaschema/workflow.py, Lines 76-115]* `code = self.agent.generate(...) ... paths = self.backend.materialize(...) ... state.metrics = self.backend.backtest(paths, backtest_dir)`
    - *[GitHub Repo | tests/test_core.py, Lines 123-150]* `def test_realization_workflow_repairs_then_backtests(): ... return np.roll(panel, 1)`
  - **Control Flow & Hidden Black-boxes**: temperature=0、最大修复次数、奖励权重、LightGBM 集成超参及配额调度表全部显式配置，无黑盒；仅论文的指数衰减公式与仓库分段调度实现存在细微差异。
    - *[GitHub Repo | alphaschema/code_agent.py, Lines 31-35]* `"temperature": 0`
    - *[GitHub Repo | configs/default_stock_search.json, Lines 3-9, 52-85]* `"batch_size": 16, "candidate_pool_size": 10000, "periods": [20, 80], "max_repairs": 1 ... "coverage_cold_start": explore 16`
    - *[GitHub Repo | alphaschema/reward_model.py, Lines 58-65]* `LGBMRegressor(objective="regression", n_estimators=450, learning_rate=0.035, num_leaves=(11,15,19,15,13,17,11,21))`
    - *[Paper PDF | Page 4, Adaptive Quota-Based Plan Selection]* `ρt = ρmin + (ρmax - ρmin) exp(-nt / τ)`
  - **Evaluation Replicability**: 单因子 IC/ICIR/RankIC/RankICIR/换手率与 lag1 惩罚均已实现，但仓库未内置论文中的 LightGBM 合成器、Qlib Top50/Drop5 组合回测与 Baseline 脚本。
    - *[GitHub Repo | alphaschema/backend.py, Lines 114-137]* `forward = close.shift(-self.forward_horizon).div(close).sub(1.0) ... ic, icir ... rank_ic, rank_icir ... lag1_gap`
    - *[Paper PDF | Page 10, Appendix A (Trading Strategy)]* `Strategy-level evaluation uses Qlib's TopkDropoutStrategy with topk=50 and n_drop=5.`
    - *[Paper PDF | Page 9, Appendix A]* `The main label is the 5-day forward return: yi,t = Ref(close, -6) / Ref(close, -1) - 1.`
  - **Domain Adaptation Effort**: 数据加载高度解耦，原生支持 Parquet/CSV、单文件或长表布局及字段映射，替换至本地 ETF 数据仅需修改 JSON 配置。
    - *[GitHub Repo | alphaschema/data.py, Lines 17-28, 83-107]* `format: str = "parquet", layout: str = "one_file_per_symbol" ... rename = {source: canonical for canonical, source in self.config.columns.items()}`
    - *[GitHub Repo | configs/default_stock_search.json, Lines 10-27]* `"path": "../data/stock_bars", "layout": "one_file_per_symbol", "columns": {"open": "open", ..., "vwap": "vwap"}`

### AlphaLogics: A Market Logic-Driven Multi-Agent System for Scalable and Interpretable Alpha Factor Generation (Q=41, F=45)
- **Repo**: `not_found` 
- **Adaptation Effort**: 低-中（数据接口仅需 OHLCV 与 return，适配本地 ETF 约 1–2 小时；但因无开源代码，从零构建 8-Agent 管线、DSL 解析/校验器、COMPILE 编译器与回测引擎预计需 3–7 人天）
- **Reproduction Cost (API / Compute)**: 中低（无需多卡 GPU；初始市场逻辑挖掘需处理 Alpha101/191/158/360 共 810 个因子×3 Agent≈2,430 次调用，单市场 20 trials×5 轮进化约 1,000–2,000 次调用；采用 GPT-3.5-turbo / DeepSeek-V3 / Gemini-2.5-Flash 预计 $5–$30）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（测试区间 2021.01–2024.12 早于 DeepSeek-V3.1、Gemini-2.5-Flash 与 o3-mini 的知识截止期；虽仅输入匿名 OHLCV 变量与抽象逻辑、未直接输入股票代码或新闻，仍存在宏观行情风格先验泄露风险，且未说明成分股是否采用 Point-in-Time 以排除生存者偏差，建议在 2025+ 样本外重测）
- **Critical Blockers**: 无公开 GitHub 仓库，仅文档披露完整 Prompts，需从零复现（检索到的 sjkncs/alphalogics-reproduction 为无 LLM 调用、无 Prompt 的第三方合成数据玩具脚本，非论文匹配代码库）, 确定性编译器 Γ = COMPILE(H_struct) 仅在 Appendix A.4 给出单个示例，完整的谓词类型到 DSL 算子族与参数约束映射规则表未公开, 关键控制流与 LLM 超参数缺失：未披露 temperature、max_candidates 具体值、DSL 校验失败最大重试次数及长上下文（H_hist/E_hist/fb_hist）截断策略, 未披露 CSI 500/S&P 500 数据清洗与成分股 Point-in-Time 处理细节、停牌/涨跌停过滤规则以及“top-outside”策略的具体调仓频率与仓位权重规则

  - **System Design & Prompt Transparency**: 论文清晰定义了三阶段、8 个 Agent 的协同框架并在附录 A.7 披露了全部 Agent 的 JSON Prompt 模板与 Schema，同时附录 A.2 给出了 DSL 算子集，但缺少完整 COMPILE 规则表。
    - *[Paper PDF | Page 15, Appendix A.7]* `We provide JSON prompt templates and explicit output schemas for all agents in the pipeline.`
    - *[Paper PDF | Page 17, Appendix A.7]* `Canonicalize H into H_struct ... then compile constraints Gamma.`
    - *[Paper PDF | Page 14, Appendix A.4]* `Γ = COMPILE(H struct) is a deterministic rule-based mapping`
  - **Engineering & Environment Viability**: 无匹配的官方开源 GitHub 仓库（检索到的 sjkncs/alphalogics-reproduction 仅为使用合成随机数据与硬编码规则的第三方玩具脚本，无 LLM 与 Prompt 实现），缺乏依赖配置与可运行入口，需从零工程开发。
    - *[Paper PDF | Page 9, References]* `yfinance: Download market data ... Baostock: A tool for obtaining historical data`
    - *[GitHub Repo | sjkncs/alphalogics-reproduction, requirements.txt, Lines 1-2]* `numpy>=1.21.0; scipy>=1.7.0`
    - *[GitHub Repo | sjkncs/alphalogics-reproduction, main.py, Lines 229-236]* `def _generate_data(self) -> np.ndarray: factor_signal = self.rng.randn(5) * 0.002`
  - **Control Flow & Hidden Black-boxes**: 内循环早停阈值（Tearly=3）与实验预算（20 trials、5 evolution rounds）已明确，但 LLM temperature、max_candidates 数值、DSL 无效重试上限及历史记忆截断策略均未披露。
    - *[Paper PDF | Page 5, Algorithm 1]* `while c < Tearly do F ← FEG-AGENT(Γ | fbfactor)`
    - *[Paper PDF | Page 6, Section 4.1]* `The Inner Loop uses an early-stopping threshold of Tearly = 3.`
    - *[Paper PDF | Page 6, Section 4.2]* `each run uses 20 trials with 5 evolution rounds using GPT-3.5-turbo`
    - *[Paper PDF | Page 18, Appendix A.7]* `"max_candidates": "<int>"`
  - **Evaluation Replicability**: 采用标准量化指标（Spearman IC、ICIR、AR、IR、MDD）、固定时间切分与含费率的 Top-Outside 选股策略，评估口径标准且易于本地重算，但组合等权/再平衡细节与历史成分股规则未细化。
    - *[Paper PDF | Page 6, Section 4.1]* `CSI 500 buy 0.0005/sell 0.0015; S&P 500 buy 0.0000/sell 0.0005.`
    - *[Paper PDF | Page 7, Table 1]* `train (2015.01–2019.12), validation (2020.01–2020.12), and test (2021.01–2024.12)`
    - *[Paper PDF | Page 14, Appendix A.5]* `ICt = corrSpearman(ft, rt+1)`
  - **Domain Adaptation Effort**: 仅依赖基础日频 OHLCV 量价与收益字段，不涉及基本面或文本新闻，逻辑上将股票池替换为本地 ETF 行情的数据接口适配工作量极小。
    - *[Paper PDF | Page 2, Introduction]* `we focus on technical market logic derived from OHLCV and price–volume patterns`
    - *[Paper PDF | Page 16, Appendix A.7]* `Use only variables {open, close, high, low, volume, return}`

### Look-Ahead-Bench: a Standardized Benchmark of Look-ahead Bias in Point-in-Time LLMs for Finance (Q=26, F=48)
- **Repo**: `found` https://github.com/benstaf/lookaheadbench
- **Adaptation Effort**: 低-中（理论上仅需将 5 只美股 OHLCV 日频标的池替换为 ETF 列表并调整提示词/基本面因子接口；但因未能静态读取 aihedgefund_lookaheadbench 源码，需人工核查基本面/情绪数据源与 ETF 的兼容性，预计 0.5-2 天）
- **Reproduction Cost (API / Compute)**: 中-高（开源模型分支仅需 LLM API，5 标的×两个 6 个月窗口在多智能体架构下若按高频/日频调用可能产生数千至数万次调用，API 预计 $10-$100；本地部署 Llama 3.1 70B 则需多卡 GPU；完整复现 Pitinf 专有模型还需额外商业订阅/API 预算）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（本文专门量化前视偏差并实证标准 LLM 在 P1 窗口 2021-04 至 2021-09 存在严重记忆泄露，Alpha Decay 达 -15.25pp 至 -21.77pp；同时使用真实股票代码无匿名化且 5 只科技股标的池存在事后选择/幸存者偏差；此外以 2024 年下半年作为 P2 样本外窗口时，需警惕 DeepSeek 3.2 及更新模型自身知识截止期覆盖 2024 年导致 P2 亦被污染，建议切换至 2025+/2026+ 样本外重测）
- **Critical Blockers**: 核心对比模型 Pitinf-Small/Medium/Large 为 PiT-Inference 的闭源商业专有模型，无公开权重与透明定价，完整复现 Table 1 存在 API 获取门槛。, 本次静态审计中 inspect_github_repo 与 read_github_file 对所有仓库（含 benstaf/lookaheadbench、benstaf/aihedgefund_lookaheadbench 与 virattt/ai-hedge-fund）均返回 not_found，未能完成真实源码、Prompts、依赖清单与回测脚本的静态核验。, 论文正文及元数据无附录（appendix_pages 为空），未公开 Agent Prompt、LLM 超参（temperature/max_iterations）、智能体调仓频率与交易成本假设；且主链接仓库标注为 TypeScript，实际 Python 复现入口疑似分散在配套仓库 aihedgefund_lookaheadbench。

  - **System Design & Prompt Transparency**: 论文高层描述了基于 AI Hedge Fund 的多智能体角色架构，但 PDF 无附录、无 Prompt 模板；虽定位到官方及配套仓库，但代码内容本次未能静态读取验证。
    - *[Paper PDF | Page 4, Section 3.5]* `specialized LLM-powered agents—including a Valuation Agent, Sentiment Agent, Fundamentals Agent, Technicals Agent`
    - *[Paper PDF | Page 1, section_index]* `appendix_pages: [], hyperparameter_pages: [], total_pages: 8`
    - *[GitHub Repo | Search metadata: benstaf/lookaheadbench]* `Code for the paper "Look-Ahead-Bench" arXiv:2601.13770 (language: TypeScript, stars: 9)`
  - **Engineering & Environment Viability**: 主仓库（TypeScript）及配套 Python 仓库（aihedgefund_lookaheadbench）与底座框架（ai-hedge-fund）均确认存在，但本次静态审计中所有仓库均返回 not_found，无法核验依赖与真实可执行链路。
    - *[Paper PDF | Page 1, Abstract]* `Code is available on GitHub: https://github.com/benstaf/lookaheadbench`
    - *[GitHub Repo | Search metadata: benstaf/aihedgefund_lookaheadbench]* `full_name: benstaf/aihedgefund_lookaheadbench, language: Python, stars: 6`
    - *[GitHub Repo | inspect_github_repo / read_github_file]* `status: not_found across lookaheadbench, aihedgefund_lookaheadbench, virattt/ai-hedge-fund`
  - **Control Flow & Hidden Black-boxes**: 论文未披露 LLM 超参（temperature、max_iterations）、记忆管理与智能体调仓频率，且核心对比对象 PiT-Inference 系列为闭源专有模型。
    - *[Paper PDF | Page 3, Section 2.4]* `proprietary Point-In-Time LLMs designed for backtesting, such as those from PiT-Inference`
    - *[Paper PDF | Page 3, Section 3.1]* `Period P1: April 1, 2021 – September 30, 2021; Period P2: July 1, 2024 – December 31, 2024`
    - *[Paper PDF | Page 1, section_index]* `appendix_pages: [], hyperparameter_pages: []`
  - **Evaluation Replicability**: 定量基线（Buy&Hold、等权、3M动量、均值回归、50/100均线交叉、随机对照）与核心指标（收益率、Alpha、Alpha Decay）定义清晰易复算，但可见表格缺失 Sharpe/MaxDD 等风险指标。
    - *[Paper PDF | Page 5, Table 1]* `Buy & Hold, Equal Weight, Momentum (3M), Mean Reversion, MA Crossover, Random Noise`
    - *[Paper PDF | Page 4, Section 3.4.3]* `ranks tickers by their past 3-month total return and allocates equally to the top half`
    - *[Paper PDF | Page 5, Table 1]* `P1 Return (%) | P1 Alpha (pp) | P2 Return (%) | P2 Alpha (pp) | Alpha Decay`
  - **Domain Adaptation Effort**: 标的池仅为 5 只美股大盘科技股且基线仅依赖日频行情，理论替换为 ETF 数据改动很小，但受限于仓库文件无法读取，实际数据加载模块解耦程度待人工确认。
    - *[Paper PDF | Page 3, Section 3.2]* `five large-cap technology stocks: AAPL, MSFT, GOOGL, NVDA, and TSLA`
    - *[Paper PDF | Page 4, Section 3.4.5]* `holds a ticker only when its 50-day simple moving average is above its 100-day simple moving average`
    - *[GitHub Repo | inspect_github_repo: benstaf/aihedgefund_lookaheadbench]* `status: not_found (data loader modules could not be inspected)`

### From Flat to Hierarchical: Evolving Tree-structured Thoughts for Fine-grained Alpha Mining (Q=28, F=38)
- **Repo**: `not_found` 
- **Adaptation Effort**: 高（无开源仓库需从零开发整体框架，预计 2-4 人天；但底层数据接口仅需 OHLCV+amount/vwap，适配本地 ETF 数据本身仅需 1-2 小时）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU；原文对比表 Table 4 的 TreEvo Token 成本在截断页中不可见，按典型 N=10-20、10-20 轮估算单次单数据集运行约 220-840 次 LLM API 调用，DeepSeek V3/Qwen3-Max 约 $1-$10，若跑满 4 数据集×5 次重复使用闭源旗舰模型预计 $20-$80+）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文测试集为 2021/01/01-2024/01/01，早于实验所用 Qwen3-Max、DeepSeek V3、Gemini 3 Pro、GPT-5.1 的知识截止日期，虽通过量价公式生成且 Prompt 禁止 return_t+1/close_t+1 等显式未来信息，但仍存在潜在的因子风格事后记忆泄露风险；此外因无代码无法核查指数成分股生存者偏差及手续费/滑点细节）
- **Critical Blockers**: 无公开 GitHub 仓库，仅文档披露核心树演化 Prompts，需从零复现全部工程代码（包括演化调度器、ASCII 树解析、Python 沙箱与回测模块）, 附录 G.2 缺失关键的 Thought-to-Code（树思想转可执行代码）Prompt 模板及初始化示例 {seed_tree}, 缺失核心控制流超参数与容错机制：种群规模 N、算子概率 (pR, pI, pF)、停止条件/迭代轮数、LLM temperature 及非法代码验证重试策略未见明确值, 正文特征定义（vwap）与 System Prompt 叶子节点约束（amount）存在字段不一致，复现时需自行对齐

  - **System Design & Prompt Transparency**: 附录 G.2 公开了 System Prompt 及全部 6 个树演化算子 Prompts，但缺失 Thought-to-Code 代码生成 Prompt 及 seed_tree 示例。
    - *[Paper PDF | Page 14, Appendix G.2 (System Prompt)]* `Quantitative Factor Tree Semantic Generator`
    - *[Paper PDF | Page 16, Appendix G.2 (Crossover Prompt)]* `Crossover generates a new factor tree`
    - *[Paper PDF | Page 14, Appendix G.1 (Framework)]* `generate the corresponding executable code`
  - **Engineering & Environment Viability**: 未找到匹配的开源 GitHub 仓库（PDF 仅引用基线 gplearn），无源码、依赖或环境配置，需从零搭建完整执行链路与校验沙箱。
    - *[Paper PDF | Page 11, References (extracted PDF links)]* `https://github.com/trevorstephens/gplearn`
    - *[Paper PDF | Page 9, Limitations]* `necessitating additional validation and correction`
  - **Control Flow & Hidden Black-boxes**: 演化主循环框架明确，但种群大小 N、变异概率 pR/pI/pF、停止条件、LLM 温度参数及非法输出修复重试逻辑均未披露。
    - *[Paper PDF | Page 14, Appendix G.1 (Framework)]* `Repeat until the predefined stop criteria are met.`
    - *[Paper PDF | Page 14, Appendix G.1 (Framework)]* `based on specified probabilities pR, pI, and pF`
  - **Evaluation Replicability**: 评估指标（IC、RankIC、ER）、数据集划分、8 个主流基线及 Top-50/Drop-5 策略均为量化标准，易于在本地重算。
    - *[Paper PDF | Page 5, Section 4.1.1 (Dataset)]* `test set (2021/01/01-2024/01/01)`
    - *[Paper PDF | Page 7, Section 4.2]* `Top-50/Drop-5 trading strategy`
    - *[Paper PDF | Page 7, Table 1]* `Table 1: Comparisons of IC and RankIC`
  - **Domain Adaptation Effort**: 仅依赖标准量价字段易于适配本地 ETF 数据，但正文 vwap 与 System Prompt 中 amount 字段命名存在不一致。
    - *[Paper PDF | Page 5, Section 4.1.1 (Dataset)]* `opening, closing, highest, lowest prices (OHLC)`
    - *[Paper PDF | Page 15, Appendix G.2 (System Prompt)]* `close, open, high, low, amount, volume`

### Cognitive Alpha Mining via LLM-Driven Code-Based Evolution (Q=52, F=0)
- **Repo**: `not_found` 
- **Adaptation Effort**: Unknown (evaluation failed)
- **Reproduction Cost (API / Compute)**: -
- **LLM Temporal Leakage / Look-ahead Bias Risk**: -
- **Critical Blockers**: Evaluation runtime error: [WinError 10054] 远程主机强迫关闭了一个现有的连接。


### Alpha-GPT 2.0: Human-in-the-Loop AI for Quantitative Investment (Q=22, F=26)
- **Repo**: `found` https://github.com/parthmodi152/alpha-gpt
- **Adaptation Effort**: 高（预计需数周从零补齐：仓库无 data_loader.py 与执行/回测引擎，需自行实现 ETF 数据加载器以适配 (datetime, instrument) MultiIndex 格式、因子代码执行沙箱、回测评估脚本及缺失的 Synthesis/Analysis 两层）
- **Reproduction Cost (API / Compute)**: 高（若仅跑通社区仓库现有单轮 3 节点 LLM 流程约 7 次 GPT-4o 调用，成本 <$0.5 且无需 GPU；但完整复现论文所述 3 层架构、20 轮 GP 搜索、10+ ML 模型批训练与十亿级实体金融知识图谱 Think-on-Graph 推理需企业级数据/图基础设施及大规模 API/算力投入）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 无法确认（论文未披露任何回测时间窗口、数据集、实验结果或具体 LLM 版本，无法评估预训练知识泄露；社区仓库硬编码 gpt-4o 且无回测执行代码，若在 2024 年前历史行情上补齐回测需警惕潜在知识泄露风险）
- **Critical Blockers**: 无官方开源仓库：论文（4 页）未提供 GitHub 链接、附录、系统 Prompts、SOP、超参数或实验结果，仅检索到引用该论文的非官方社区半成品仓库 parthmodi152/alpha-gpt（另注：高星 imbue-bit/AlphaGPT 为无关的加密货币 DRL 因子项目）。, 核心执行链路缺失（半成品/部分空壳仓库）：parthmodi152/alpha-gpt 仅含 3 个 RD-Agent 风格的 Prompt 与 LLM 调用封装，缺失生成代码执行沙箱、PyGAD 遗传规划、Zipline/Alphalens 回测及评估指标计算脚本，且 README 声明的 requirements.txt 与 main.py 均不存在。, Alpha-GPT 2.0 架构覆盖严重不足：完全缺失 Alpha Synthesis 层（10+ 主流 ML 模型批训练基准）及 Alpha Analysis 层（十亿级实体金融行为知识图谱与 Think-on-Graph 推理）。, 存在阻断性工程缺陷：src/agent/graph.py 将非 BaseCheckpointSaver 子类的 AlphaGPTCheckpointer 直接传入 workflow.compile(checkpointer=...)；pyproject.toml 缺失 pandas/numpy/zipline/alphalens/pygad 等量化依赖；集成测试仍为 template 占位代码。

  - **System Design & Prompt Transparency**: 论文仅给出概念架构图而未公开任何实际 Prompts、API Schema 或 SOP；社区仓库提供了 RD-Agent 风格的因子假设/生成/编码三组 Prompt，但缺失 Alpha Synthesis 与 Alpha Analysis 层。
    - *[Paper PDF | Page 4, Figure 2]* `System Prompt / API Schema / RAG Index`
    - *[GitHub Repo | README.md, Lines 17-18]* `Alpha-GPT 2.0 ... arxiv.org/pdf/2402.09746v1`
    - *[GitHub Repo | src/agent/prompts/alpha_prompts.py, Line 2]* `ALPHA_SYSTEM_PROMPT = """You are a quantitative`
    - *[GitHub Repo | src/agent/agents/alpha_generator_agent.py, Line 18]* `Following RD Agent's approach, this agent:`
  - **Engineering & Environment Viability**: 社区仓库为严重不完整的半成品（WIP）：README 提及的 requirements.txt 与 main.py 不存在，pyproject.toml 缺失核心量化库，且 graph.py 存在 checkpointer 类型错误导致无法直接拉起。
    - *[GitHub Repo | README.md, Line 8]* `This repository is currently a work in progress.`
    - *[GitHub Repo | README.md, Lines 35 & 41]* `pip install -r requirements.txt / python main.py`
    - *[GitHub Repo | pyproject.toml, Lines 11-25]* `langgraph>=0.2.6, openai>=1.55.0, sqlalchemy`
    - *[GitHub Repo | src/agent/graph.py, Lines 40-42]* `graph = workflow.compile(checkpointer=checkpointer)`
  - **Control Flow & Hidden Black-boxes**: 论文未披露 SOP 内容、记忆截断策略及停止条件；社区仓库虽硬编码了 gpt-4o 与 temperature，但工作流仅为单向线性链，无迭代反思循环边与 max_iterations 终止逻辑。
    - *[Paper PDF | Page 2, Section 2]* `prepared standard SOPs ... for each layer`
    - *[GitHub Repo | src/agent/agents/alpha_generator_agent.py, Lines 26-32]* `ChatOpenAI(model="gpt-4o", temperature=0.4)`
    - *[GitHub Repo | src/agent/graph.py, Lines 29-33]* `alpha_generator -> alpha_coder -> __end__`
    - *[GitHub Repo | src/agent/agents/user_input_agent.py, Line 17]* `Momentum-based strategy using volume and closing`
  - **Evaluation Replicability**: 论文为 4 页架构概述，无任何实验表格、基线对比或回测指标；社区仓库仅有回测结果入库表结构而无真实回测或指标计算脚本，集成测试仍为模板占位符。
    - *[Paper PDF | Pages 1-4 (Full PDF)]* `total_pages: 4, appendix_pages: []`
    - *[GitHub Repo | src/agent/database/operations/backtest_operations.py, Lines 64-67]* `information_ratio / annualized_return / ic`
    - *[GitHub Repo | tests/integration_tests/test_graph.py, Line 10]* `res = await graph.ainvoke({"changeme": "some_val"})`
  - **Domain Adaptation Effort**: 仓库中完全不存在数据加载模块（data_loader），仅在代码生成 Prompt 中硬编码了 Qlib 风格 HDF5（daily_pv.h5）接口约定，需从零构建 ETF 数据适配器。
    - *[GitHub Repo | Repository File Tree (41 files)]* `data_loader_related_files: []`
    - *[GitHub Repo | src/agent/prompts/alpha_coder_prompts.py, Line 52]* `df = pd.read_hdf("daily_pv.h5", key="data")`
