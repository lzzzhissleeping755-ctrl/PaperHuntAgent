# Paper Research Pipeline Report (`3c85b1a2`)

- **Created At (UTC)**: 2026-12-23T16:43:48Z
- **Mode**: `hybrid`
- **Query**: Multi-agent AI system for alpha factor mining and discovery in quantitative trading
- **Input Reports**: C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260110-东吴证券-东吴证券深度学习系列之一：AI重塑量化，基于大语言模型驱动的因子改进与情绪Alpha挖掘.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260512_招商证券_AI赋能金融投研应用系列研究之二：搭建“因子生成-策略构建-回测分析”一体化AI投研工具.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260520_国联民生_Agent专题报告：RD-Agent实测-AI驱动的因子挖掘框架.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260607_广发证券_大语言模型投研应用：构建全自动的因子挖掘AI智能体.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260802_国泰海通证券_从投研辅助到标准流程Skill化：AI投研系列（一）-Claude Code赋能因子研究.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260830_天风证券_金融工程_金工专题报告_BetaAgent：交易风险因子挖掘和评估系统--金融工程_贾英.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260913_开源证券_量化评论（129）：AI赋能投研体系-因子挖掘篇.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20260923_方正证券_金融工程专题_曹春晓 郭樾_再探遗传规划因子挖掘：基于LLM增强的遗传规划框架——机器学习选股系列研究之四.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261015_中信建投_金融工程专题_姚紫薇 王超_Vibe Quant：AI-Native 量化投研架构与模型自进化实践.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261110_国联民生_金融工程专题_叶尔乐_Agent专题报告：Pdf2Fac：因子蒸馏Skill搭建及评测.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261119_国联民生_量化分析报告：AI Agent与投研生态进化.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261202_国金证券_大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent.pdf, C:\Users\zhhao\Desktop\26 WInter\SearchAgent\reports\20261207_中国银河_金工智能投研系列报告：财报文本结构化分析和财报研究助手Agent.pdf
- **Run Log**: `logs\runs\3c85b1a2.log`
- **Agent Trace**: `logs\runs\3c85b1a2_trace.jsonl`
- **Weights Version**: `v1` (Q=0.50, F=0.50)
- **Summary**: Top pick: R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization (Q=96, F=84, combined=90, repo=found); Key risk/note: 无致命熔断项；需注意的次级工程问题：(1) rdagent/scenarios/qlib/proposal/bandit.py 第 44 行键名 "1day.excess_return_with_cost.annualized_return " 末尾多出一个空格，会导致 Bandit 奖励提取中 ARR 静默回退为 0.0；(2) Qlib 回测默认依赖 Docker（QTDockerEnv）或独立 Conda 环境，且 requirements.txt 大多数依赖未锁版本；(3) 论文正文默认配置与仓库默认值（temperature、embedding 模型）略有差异。. Evaluated 25 accessible papers; 25 inaccessible.

## Final Ranking

| Rank | Title | Year | Source | Q | F | Combined | Repo |
|---:|---|---:|---|---:|---:|---:|---|
| 1 | R&D-Agent-Quant: A Multi-Agent Framework for Data-Centric Factors and Model Joint Optimization | 2025 | report_body (20260520_国联民生_Agent专题报告：RD-Agent实测-AI驱动的因子挖掘框架.pdf) | 96 | 84 | **90** | [GitHub](https://github.com/microsoft/RD-Agent) |
| 2 | AlphaCrafter: Harnessing Multi-Agent Workflows for Cross-Sectional Quantitative Trading | 2026 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 76 | 78 | **77** | [GitHub](https://github.com/NJU-LINK/AlphaCrafter) |
| 3 | AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 76 | 60 | **68** | [GitHub](https://github.com/RndmVariableQ/AlphaAgent) |
| 4 | FactorMiner: A Self-Evolving Agent with Skills and Experience Memory for Financial Alpha Discovery | 2026 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 43 | 84 | **64** | [GitHub](https://github.com/minihellboy/factorminer) |
| 5 | Agent专题报告：RD-Agent实测：AI驱动的因子挖掘框架 | 2026 | report_self (20260520_国联民生_Agent专题报告：RD-Agent实测-AI驱动的因子挖掘框架.pdf) | 44 | 83 | **64** | [GitHub](https://github.com/microsoft/RD-Agent) |
| 6 | AI赋能投研体系：因子挖掘篇——开源量化评论（129） | 2026 | report_self (20260913_开源证券_量化评论（129）：AI赋能投研体系-因子挖掘篇.pdf) | 52 | 76 | **64** | [GitHub](https://github.com/microsoft/RD-Agent) |
| 7 | Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking | 2025 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 69 | 60 | **64** | [GitHub](https://github.com/HKUSTDial/DeepFund) |
| 8 | AlphaMemo: Structured Search-Process Memory for Self-Evolving Alpha Mining Agents | 2026 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 45 | 74 | **60** | [GitHub](https://github.com/jarrettyu/alphamemo) |
| 9 | Navigating the Alpha Jungle: An LLM-Powered MCTS Framework for Formulaic Factor Mining | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 42 | 76 | **59** | [GitHub](https://github.com/gaussleescorpio/alphamcts) |
| 10 | AlphaForge: A Framework to Mine and Dynamically Combine Formulaic Alpha Factors | 2024 | semantic_search | 38 | 78 | **58** | [GitHub](https://github.com/DulyHao/AlphaForge) |
| 11 | 大语言模型投研应用：构建全自动的因子挖掘 AI 智能体 | 2026 | report_self (20260607_广发证券_大语言模型投研应用：构建全自动的因子挖掘AI智能体.pdf) | 50 | 62 | **56** | [GitHub](https://github.com/OpenFinMind/CogAlpha_Prompt) |
| 12 | FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design | 2025 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 58 | 52 | **55** | [GitHub](https://github.com/pipiku915/FinMem-LLM-StockTrading) |
| 13 | AlphaSchema: Exploring the Space of Trading Semantics for LLM-Based Alpha Mining | 2026 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 22 | 86 | **54** | [GitHub](https://github.com/JingyangYi/AlphaSchema) |
| 14 | Trade in Minutes! Rationality-Driven Agentic System for Quantitative Financial Trading | 2026 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 70 | 38 | **54** | [GitHub](https://github.com/general-liquidity/TiMi) |
| 15 | R&D-Agent: An LLM-Agent Framework Towards Autonomous Data Science | 2025 | report_body (20260520_国联民生_Agent专题报告：RD-Agent实测-AI驱动的因子挖掘框架.pdf) | 33 | 72 | **52** | [GitHub](https://github.com/microsoft/RD-Agent) |
| 16 | A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist | 2024 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 61 | 38 | **50** | not_found |
| 17 | TradingAgents: Multi-Agents LLM Financial Trading Framework | 2025 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 54 | 38 | **46** | [GitHub](https://github.com/TauricResearch/TradingAgents) |
| 18 | AlphaLogics: A Market Logic-Driven Multi-Agent System for Scalable and Interpretable Alpha Factor Generation | 2026 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 41 | 45 | **43** | not_found |
| 19 | EvolveTrade: Experience-Driven Policy Refinement for Self-Evolving LLM Trading Agents | 2026 | report_body (20261125_兴业证券_金融工程专题_郑兆磊_【兴证金工】AI Agent与量化研究——海外文献推荐系列之一百九十九.pdf) | 37 | 48 | **42** | not_found |
| 20 | 深度学习系列之一：AI重塑量化，基于大语言模型驱动的因子改进与情绪Alpha挖掘 | 2026 | report_self (20260110-东吴证券-东吴证券深度学习系列之一：AI重塑量化，基于大语言模型驱动的因子改进与情绪Alpha挖掘.pdf) | 36 | 38 | **37** | [GitHub](https://github.com/chaseli2026/a-share-single-factor-mining) |
| 21 | Decision Tree Induction Through LLMs via Semantically-Aware Evolution | 2025 | report_body (20260923_方正证券_金融工程专题_曹春晓 郭樾_再探遗传规划因子挖掘：基于LLM增强的遗传规划框架——机器学习选股系列研究之四.pdf) | 14 | 55 | **34** | [GitHub](https://github.com/tennisonliu/LLEGO) |
| 22 | From Flat to Hierarchical: Evolving Tree-structured Thoughts for Fine-grained Alpha Mining | 2025 | report_body (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 28 | 38 | **33** | not_found |
| 23 | Cognitive Alpha Mining via LLM-Driven Code-Based Evolution | 2025 | report_body (20260607_广发证券_大语言模型投研应用：构建全自动的因子挖掘AI智能体.pdf) | 52 | 0 | **26** | not_found |
| 24 | Evolving code with a large language model | 2024 | report_body (20260923_方正证券_金融工程专题_曹春晓 郭樾_再探遗传规划因子挖掘：基于LLM增强的遗传规划框架——机器学习选股系列研究之四.pdf) | 11 | 38 | **24** | [GitHub](https://github.com/ALFA-group/Tutorial_GP-LLM) |
| 25 | Alpha-GPT 2.0: Human-in-the-Loop AI for Quantitative Investment | 2024 | report_reference (20260630_东方证券_量化研究参考系列之九：大语言模型驱动因子挖掘的模型演进与框架梳理.pdf) | 22 | 26 | **24** | [GitHub](https://github.com/parthmodi152/alpha-gpt) |

## Inaccessible / Unusable Papers (Circuit-Breaker)

- **AI赋能金融投研应用系列研究之二：搭建“因子生成-策略构建-回测分析”一体化AI投研工具** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **QuantaAlpha: An Evolutionary Framework for LLM-Driven Alpha Mining** (DOI: `10.48550/arXiv.2602.07085`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Can Large Language Models Mine Interpretable Financial Factors More Effectively? A Neural-Symbolic Factor Mining Agent Model** (DOI: `10.18653/v1/2024.findings-acl.233`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Hubble: An LLM-Driven Agentic Framework for Safe, Diverse, and Reproducible Alpha Factor Discovery** (DOI: `10.48550/arXiv.2604.09601`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **GPT-Signal: Generative AI for Semi-automated Feature Engineering in the Alpha Research Process** (DOI: `10.48550/arXiv.2410.18448`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **LLMFactor: Extracting Profitable Factors through Prompts for Explainable Stock Movement Prediction** (DOI: `10.48550/arXiv.2406.10811`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Chain-of-Alpha: Unleashing the Power of Large Language Models for Alpha Mining in Quantitative Trading** (DOI: `10.48550/arXiv.2508.06312`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **EvoAlpha: An LLM-Enhanced Evolutionary Framework for Formulaic Alpha Mining** (DOI: `10.1109/icassp55912.2026.11463591`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **QuantAgent: Seeking Holy Grail in Trading by Self-Improving Large Language Model** (DOI: `10.48550/arXiv.2402.03755`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **AlphaBench: Benchmarking Large Language Models in Formulaic Alpha Factor Mining** (DOI: `None`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **AlphaEval: A Comprehensive and Efficient Evaluation Framework for Formula Alpha Mining** (DOI: `10.48550/arXiv.2508.13174`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **AI 投研系列（一）: Claude Code 赋能因子研究——从投研辅助到标准流程 Skill化** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **BetaAgent：交易风险因子挖掘和评估系统** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **再探遗传规划因子挖掘：基于LLM增强的遗传规划框架——机器学习选股系列研究之四** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **LLM-Assisted Semantic Pruning for Genetic Programming-Based Alpha Factor Discovery** (DOI: `None`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **Vibe Quant：AI-Native 量化投研架构与模型自进化实践** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **Agent专题报告：Pdf2Fac：因子蒸馏Skill搭建及评测** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **量化分析报告：AI Agent与投研生态进化** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **AQuA: Recursively Self-Improving Quantitative Trading Research Agents** (DOI: `10.48550/arXiv.2608.12841`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **AlphaAgentEvo: Evolution-Oriented Alpha Mining via Self-Evolving Agentic Reinforcement Learning** (DOI: `None`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **FinCon: A Synthesized LLM Multi-Agent System with Conceptual Verbal Reinforcement for Enhanced Financial Decision Making** (DOI: `10.52202/079017-4354`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **SHARP: A Self-Evolving Human-Auditable Rubric Policy for Financial Trading Agents** (DOI: `10.48550/arXiv.2605.06822`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **CryptoTrade: A Reflective LLM-based Agent to Guide Zero-shot Cryptocurrency Trading** (DOI: `10.18653/v1/2024.emnlp-main.63`) — 请通过机构权限手动下载 PDF 或联系作者获取原文
- **大模型赋能投研系列之三十五：量化研究员Skills与策略自主迭代Agent** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).
- **财报文本结构化分析和财报研究助手Agent——银河金工智能投研系列报告** (DOI: `None`) — Excluded as unusable (open-source repo or complete reproducible prompts required).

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

### AlphaAgent: LLM-Driven Alpha Mining with Regularized Exploration to Counteract Alpha Decay (Q=76, F=60)
- **Repo**: `found` https://github.com/RndmVariableQ/AlphaAgent
- **Adaptation Effort**: 低-中（约 2-4 小时：将本地 ETF 日频数据构建为 (datetime, instrument) 索引的 parquet panel，启用 --no-fundamentals 跳过财务字段，并按需补充组合回测脚本以输出 AR/IR/MDD）
- **Reproduction Cost (API / Compute)**: 低（仅需 LLM API，无需本地 GPU；当前仓库默认 gpt-4o-mini、CLI 默认 max_turns=5/max_tokens=8192，单次挖掘会话约 10-50 次调用，预计 $0.1-$2；若改用 DeepSeek-R1/o1 做多轮多市场对照实验约 $5-$20）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（论文在 2021-01-01 至 2024-12-31 回测 CSI 500 与 S&P 500，而所用主力模型 DeepSeek-R1 发布于 2025 年初、知识截止期覆盖整个回测窗口，尽管使用公式化价量因子而非直接喂入个股新闻，仍存在市场机制与风格切换的事后知识泄露风险；工程代码侧的标签构造使用 shift(-1) 且基本面采用严格 PIT 披露次日生效，数据管线本身的未来函数控制较好，建议在 2025+ 样本外重测）
- **Critical Blockers**: 论文与官方仓库 main 分支存在严重架构漂移：PDF 描述的 Idea/Factor/Eval 三智能体、AST 子树相似度 S(f) 与假设一致性评分 C(h,d,f) 未在当前 main 分支实现，仓库已重构为基于 AgentScope + 截面相关去重(max_cs_corr=0.8) 的单智能体 A 股挖掘框架, PDF 无 Appendix（共 10 页），未披露原版三智能体 Prompt 模板及超参 β1/β2/β3 取值，难以严格复现论文原版实验, 当前仓库仅实现截面 IC/ICIR/RankIC/MLS-FMB 因子评价，缺失组合回测模块（AR/IR/MDD），无法直接对齐复现论文 Table 2, 参考数据集不在 Git 中，需自备 Tushare Pro Token 或从百度网盘下载数据包（alphaagent-data-20260703.zip）, pyproject.toml 默认写死清华 PyPI 镜像源且依赖 agentscope>=2.0.0，海外环境或依赖升级时需手动调整配置

  - **System Design & Prompt Transparency**: 官方仓库真实存在且完整公开了 Prompt 与执行链路，但 main 分支已大幅重构为单智能体 ReAct（AgentScope+FactorZoo）架构，与论文的三智能体及 AST 正则探索设计存在显著版本漂移；论文正文未附完整 Prompt 附录。
    - *[Paper PDF | Page 4, Figure 1 & Section 3.1]* `three agents work collectively to mine alphas... parsing procedure: G : (H,X) → F`
    - *[Paper PDF | Page 5, Section 3.2, Eq. 8]* `ER(f,h) = β1·S(f)+β2·C(h,d,f)+β3·log(1+|Ff|)`
    - *[GitHub Repo | alphaagent/factor/mining/prompts.py, Line 18]* `FACTOR_MINING_INTERFACE_PROMPT = """你是一名量化研究自主智能体，专注于**A 股日频** alpha 因子。`
    - *[GitHub Repo | alphaagent/factor/mining/agentscope_run.py, Lines 77-80]* `return Agent(name="FactorMiner", system_prompt=system_prompt`
  - **Engineering & Environment Viability**: 仓库为 141 个文件的完整可运行工程（非空壳），具备 CLI 入口、DSL 求值引擎与 uv/pyproject.toml 依赖配置；但原始数据不在 Git 中（需百度网盘或 Tushare token），且 pyproject.toml 锁定清华源与 agentscope>=2.0.0。
    - *[GitHub Repo | pyproject.toml, Lines 5-21]* `requires-python = ">=3.11" ... mining = ["openai>=1.0", "agentscope>=2.0.0"]`
    - *[GitHub Repo | scripts/factor_mining_agentscope.py, Lines 170-179]* `run_factor_mining_agentscope(config, user_message, api_key=api_key`
    - *[GitHub Repo | pyproject.toml, Line 38]* `index-url = "https://pypi.tuna.tsinghua.edu.cn/simple"`
    - *[GitHub Repo | README.md, Line 46]* `Baidu Netdisk: https://pan.baidu.com/s/1GsCl6McyoHyws5bl571HqQ?pwd=5qp5`
  - **Control Flow & Hidden Black-boxes**: 当前代码库的温度、轮次上限、并发评估、上下文截断阈值与 API 重试退避均完全透明可配；但论文原版公式中的正则化权重 β1/β2/β3 与原版三智能体反思停止条件未在 PDF 附录中公开。
    - *[GitHub Repo | alphaagent/factor/mining/config.py, Lines 17-27]* `temperature: float | None = None; max_turns: int = 16; max_cs_corr: float = 0.8`
    - *[GitHub Repo | alphaagent/factor/mining/agentscope_run.py, Lines 87-91]* `ContextConfig(trigger_ratio=0.75, reserve_ratio=0.15, tool_result_limit=5000)`
    - *[GitHub Repo | alphaagent/factor/mining/loop.py, Line 25]* `def _chat_with_retry(client: Any, req: dict[str, Any], *, max_retries: int = 4`
    - *[Paper PDF | Page 5, Section 3.2]* `where β1,β2,β3 are weighting coefficients`
  - **Evaluation Replicability**: 因子评估指标（截面 IC、ICIR、RankIC、十分组 MLS-FMB、lag-1 自相关）均为量化标准指标且仓库已完整实现；但仓库缺少组合级回测脚本，无法直接复现论文 Table 2 中的 AR/IR/MDD 指标。
    - *[Paper PDF | Page 7, Table 2]* `CSI 500 (2021-01-01 to 2024-12-31) S&P 500 (2021-01-01 to 2024-12-31) IC ICIR AR IR MDD`
    - *[GitHub Repo | alphaagent/factor/metrics.py, Lines 144-168]* `def cs_ic_summary(daily_ic: pd.Series, daily_rank_ic: pd.Series | None = None)`
    - *[GitHub Repo | alphaagent/factor/mining/submit.py, Lines 26-43]* `if ic is None or abs(float(ic)) < 0.005 ... CS_PEARSON_AUTOCORR_MIN = 0.6`
  - **Domain Adaptation Effort**: 数据拉取与离线 panel 构建彻底解耦，只需将本地 ETF 行情映射为 (datetime, instrument) MultiIndex 与标准 OHLCV/adjfactor parquet 即可复用整套 DSL 求值与挖掘链路，并可传 --no-fundamentals 跳过基本面列。
    - *[GitHub Repo | alphaagent/data/panel.py, Lines 3-4]* `本模块**不联网**：panel 由本地 hq 缓存离线构建。`
    - *[GitHub Repo | alphaagent/data/market_fetch.py, Lines 6-7]* `hq 宽表 schema：索引 (datetime, instrument)，列 open/high/low/close/adjfactor/volume/amount`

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

### Agent专题报告：RD-Agent实测：AI驱动的因子挖掘框架 (Q=44, F=83)
- **Repo**: `found` https://github.com/microsoft/RD-Agent
- **Adaptation Effort**: 中（仅基于量价 ETF 复现约需 0.5-1 天，转换数据至 Qlib 格式并调整 conf_combined_factors.yaml 标的与标签即可；若复刻 165 字段 PIT 财务/预期库约需 3-5 天自建数据管线）
- **Reproduction Cost (API / Compute)**: 中（无需本地多卡 GPU，LightGBM 在 CPU 运行；按 36 个 Loop × 约 3 个因子 × 最多 10 轮 CoSTEER 调试计，约需数百至上千次 LLM/Embedding 调用，使用国产 API 如 GLM/DeepSeek 预计 $10-$50，研报引用的官方基准参考约 $10/轮）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（研报已将财务报表按公告日 PIT 对齐并划分 2016-2023 训练 / 2024 验证 / 2025-2026 测试；但所用 GLM-V5.1 与 DeepSeek-V3.2 预训练语料覆盖测试期前的市场风格，且研报明确提示 LLM 生成的机器学习类因子易忽视前视偏差并在宽松 SOTA 门槛下出现过拟合，如 Loop 36 单日决策树 IC 跌至 0.059）
- **Critical Blockers**: 运行环境强依赖类 Unix (Linux/WSL2) 与 Docker/Conda 沙箱隔离，研报在 WSL 下并发执行 pandarallel 多次出现 p9io 桥接崩溃；, 研报所用 Wind A 股 165 个字段（含财务三表与一致预期）为闭源商业数据，且研报改动的 IC 准入 Prompt、双周频标签配置及 PIT 转换脚本未单独随报告发布（需基于开源仓库自行适配）；, LLM 生成代码对模型工程能力高度敏感（研报实测 DeepSeek-V3.2 行业截面因子 30 个全败且易陷入无限重复输出），且单次运行存在随机性无法保证复现相同因子序列。

  - **System Design & Prompt Transparency**: 底层开源框架 microsoft/RD-Agent 完整公开了五步研发循环架构与全部核心 Prompt 模板（假设生成、CoSTEER 编码、反馈评估），但研报针对 A 股 IC 目标修改的提示词补丁未单独开源。
    - *[Paper PDF | Page 8, Section 2.1]* `将每一轮研究迭代抽象为五步循环：1）假设生成；2）任务分解；3）代码实现；4）因子执行与组合回测；5）反馈生成`
    - *[GitHub Repo | rdagent/scenarios/qlib/prompts.yaml, Lines 165-190]* `factor_feedback_generation: ... Any small improvement should be considered for inclusion as SOTA ... annualized return`
    - *[GitHub Repo | rdagent/components/coder/factor_coder/prompts.yaml, Lines 40-65]* `evolving_strategy_factor_implementation_v1_system: ... Please response the code in the following json format`
  - **Engineering & Environment Viability**: 官方仓库活跃度高（MIT 协议、1.58 万星、PyPI 可直接安装），核心调度/编码/回测链路真实完整；但强依赖 Linux/WSL2、Docker 与隔离 Conda 环境，且研报在 WSL 下曾发生 4 次 p9io 崩溃。
    - *[GitHub Repo | pyproject.toml, Lines 30-35]* `name = "rdagent" ... requires-python = ">=3.10" ... rdagent = "rdagent.app.cli:app"`
    - *[GitHub Repo | rdagent/app/qlib_rd_loop/factor.py, Lines 17-27]* `class FactorRDLoop(RDLoop): ... exp = self.runner.develop(prev_out["coding"])`
    - *[GitHub Repo | requirements.txt, Lines 10-24]* `openai / litellm>=1.73 / numpy / pandas / pandarallel / langchain / tiktoken`
    - *[Paper PDF | Page 19, Section 4.1]* `WSL 环境下我们遭遇了 4 次 p9io 桥接崩溃，主因是 pandarallel 并发 I/O 压力过大`
  - **Control Flow & Hidden Black-boxes**: 关键超参（temperature、CoSTEER 最大轮次、历史 Trace 窗口、相关性去重阈值）在源码配置中均已显式定义，但 LLM 随机性及极宽松的 SOTA 准入门槛易导致非复现与过拟合。
    - *[GitHub Repo | rdagent/oai/llm_conf.py, Lines 41-77]* `max_retry: int = 10 ... max_past_message_include: int = 10 ... chat_temperature: float = 0.5 ... chat_token_limit: int = 100000`
    - *[GitHub Repo | rdagent/components/coder/CoSTEER/config.py, Lines 15-21]* `max_loop: int = 10 ... fail_task_trial_limit: int = 20 ... v1_query_former_trace_limit: int = 3`
    - *[GitHub Repo | rdagent/scenarios/qlib/developer/factor_runner.py, Lines 46-61]* `def deduplicate_new_factors ... return new_feature.iloc[:, IC_max[IC_max < 0.99].index]`
    - *[Paper PDF | Page 13, Section 2.1.5]* `第五步对SOTA准入门槛设置极为宽松——IC哪怕只有0.0001的提升也值得纳入`
  - **Evaluation Replicability**: 基于 Qlib 标准体系（Alpha158 + LightGBM + TopkDropoutStrategy）评估 IC、超额年化与最大回撤，本地易重算；但研报侧重双周频 IC 且未汇报换手率、扣费后夏普与精确基准对齐结果。
    - *[GitHub Repo | rdagent/scenarios/qlib/developer/feedback.py, Lines 17-21]* `IMPORTANT_METRICS = ["IC", "1day.excess_return_with_cost.annualized_return", "1day.excess_return_with_cost.max_drawdown"]`
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_template/conf_combined_factors.yaml, Lines 35-68]* `TopkDropoutStrategy ... topk: 50, n_drop: 5 ... open_cost: 0.0005, close_cost: 0.0015 ... LGBModel`
    - *[Paper PDF | Page 15, Section 3.1]* `预测标签为双周即 10 日前向收益，组合层面使用 Top200 多头组合，模型层面统一采用 LightGBM`
    - *[Paper PDF | Page 19, Section 4.1]* `对 ICIR、换手率、容量、交易成本、最大回撤等实盘关键指标缺乏系统评估`
  - **Domain Adaptation Effort**: 数据加载通过 Qlib 二进制目录与 daily_pv_all.h5 解耦，迁移至本地 ETF 量价数据工作量较低；但若严格复现研报的 Wind 165 字段 PIT 财务与分析师预期底库则需自建商业数据转换管线。
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_data_template/generate.py, Lines 1-11]* `qlib.init(provider_uri="~/.qlib/qlib_data/cn_data") ... fields = ["$open", "$close", "$high", "$low", "$volume", "$factor"] ... daily_pv_all.h5`
    - *[Paper PDF | Page 6, Section 1.2.2]* `预先编写数据管线（Data Pipeline）将数据转换为 Qlib 兼容格式，这是部署中工作量最大的一步`
    - *[Paper PDF | Page 15, Section 3.1]* `以 Wind A 股为底库，覆盖约 5792 只股票、165 个字段 ... 财务三表共 93 个 ... 分析师一致预期 15 个`

### AI赋能投研体系：因子挖掘篇——开源量化评论（129） (Q=52, F=76)
- **Repo**: `found` https://github.com/microsoft/RD-Agent
- **Adaptation Effort**: 低至中（基于官方 RD-Agent 迁移至本地 ETF 价量数据预计 0.5–1 天，仅需重写 generate.py 输出 daily_pv_all.h5 并调整 conf_baseline.yaml 中的 provider_uri/market/benchmark/label；若需复现研报 PIT 财务字段与 REQUIRED_FIELDS 补丁则需额外 1–3 天）
- **Reproduction Cost (API / Compute)**: 中（路径一：通过 LiteLLM 调用闭源/开源云端 API，30 轮迭代含 CoSTEER 修正约 300–1,000+ 次对话及 Embedding 调用，预计 $10–$60/session，无需本地 GPU；路径二：按研报本地部署 qwen3.8-27b + qwen3-embedding-0.6b 则需 ≥24–48GB 显存 GPU 服务器）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（研报样本划分为训练 2016–2022、验证 2023–2024、测试 2025-01 至 2026-07；虽采用 PIT 对齐财务数据且 2025–2026 样本外显示 2026 年 3 月后明显回撤，但训练/验证窗口仍早于 2026 年模型截止期，且存在 30 轮多因子筛选过拟合、跨 session 基准不一致及指数成分股生存者偏差风险）
- **Critical Blockers**: 研报本身未开源自定义修改仓库或补丁代码（仅基于微软官方开源仓库 microsoft/RD-Agent 进行二次改造）；其重设计的 S1–S5 五阶段 Prompt 仅以图片形式（图14）展示，缺失纯文本/YAML 附录。, 实证使用的 PIT 三大财务报表扩展字段依赖商业数据源 Wind，且防 OOM 的 REQUIRED_FIELDS 按需字段加载补丁、中证1000/5日收益预测配置以及跨 session 层次聚类和 Barra CNE-5 暴露分析脚本均未公开。, 报告正文仅对 AlphaAgent 和 QuantaAlpha 作概念梳理，未提供两者的代码链接与实证复现；此外上游 RD-Agent 默认面向 Linux + Docker 运行环境，Windows 下需额外配置 WSL2。

  - **System Design & Prompt Transparency**: 底层 RD-Agent 架构与全部核心 Prompt 模板在官方仓库完整开源，但研报实证时重设计的 S1–S5 五阶段 Prompt 仅以截图呈现、未提供纯文本附录或独立分支。
    - *[GitHub Repo | rdagent/scenarios/qlib/prompts.yaml, Lines 95-113]* `factor_hypothesis_specification: Ensure each generation produces 1-5 factors. Start with factors that are simple, easy to achieve...`
    - *[GitHub Repo | rdagent/components/coder/factor_coder/prompts.yaml, Lines 40-65]* `evolving_strategy_factor_implementation_v1_system: Please response the code in the following json format: {"code": ...}`
    - *[Paper PDF | Page 17, Section 4.2 & 图14]* `为了拓宽RD-Agent因子挖掘的广度和深度，我们对其进行了重新设计，主要包括五个环节，因子构造复杂度从S1到S5环节逐步提升`
  - **Engineering & Environment Viability**: 官方仓库工程链路完整可执行（非空壳），具备真实因子入口、CoSTEER 代码进化、Docker 隔离回测及完备依赖声明，Windows 需通过 WSL2+Docker 部署。
    - *[GitHub Repo | rdagent/app/qlib_rd_loop/factor.py, Lines 17-28]* `class FactorRDLoop(RDLoop): exp = self.runner.develop(prev_out["coding"])`
    - *[GitHub Repo | requirements.txt, Lines 10-41]* `openai; litellm>=1.73; numpy; pandas; pandarallel; tables; docker`
    - *[GitHub Repo | pyproject.toml, Lines 30-35]* `name = "rdagent"; requires-python = ">=3.10"; rdagent = "rdagent.app.cli:app"`
    - *[Paper PDF | Page 16, Section 4.2]* `将RD-Agent部署在WSL2提供的Ubuntu环境中...因子代码执行和Qlib回测主要依托Docker容器完成`
  - **Control Flow & Hidden Black-boxes**: 官方仓库对 LLM 温度、记忆窗口、Token 上限、重试次数及 CoSTEER 最大循环轮次均有显式配置，但研报未披露其本地运行的温度、max_loop 及去重代码改动。
    - *[GitHub Repo | rdagent/oai/llm_conf.py, Lines 41-77]* `max_retry: int = 10; max_past_message_include: int = 10; chat_temperature: float = 0.5; chat_token_limit: int = 100000`
    - *[GitHub Repo | rdagent/components/coder/CoSTEER/config.py, Lines 15-18]* `max_loop: int = 10; fail_task_trial_limit: int = 20`
    - *[GitHub Repo | rdagent/scenarios/qlib/developer/factor_runner.py, Lines 46-61]* `def deduplicate_new_factors(...): return new_feature.iloc[:, IC_max[IC_max < 0.99].index]`
    - *[Paper PDF | Page 18, Section 4.3]* `第22轮生成的因子与历史因子的相关性超过0.99，被去重机制判定为重复，因此图表中该轮结果为空`
  - **Evaluation Replicability**: 采用量化标准评估体系（Alpha20 基线 + LightGBM + TopKDropout + IC/RankIC/年化收益/IR/MaxDD），官方 Qlib 回测配置完整；但研报的 Barra CNE-5 暴露与聚类分析脚本未开源。
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_template/conf_baseline.yaml, Lines 42-60]* `TopkDropoutStrategy: topk: 50, n_drop: 5; open_cost: 0.0005, close_cost: 0.0015, min_cost: 5`
    - *[GitHub Repo | rdagent/scenarios/qlib/developer/feedback.py, Lines 17-21]* `IMPORTANT_METRICS = ["IC", "1day.excess_return_with_cost.annualized_return", "1day.excess_return_with_cost.max_drawdown"]`
    - *[Paper PDF | Page 22, Section 4.3]* `我们还测算了这些因子对Barra CNE-5风格因子的线性暴露...以当期标准化后的待测因子为因变量...进行截面多元回归`
  - **Domain Adaptation Effort**: 数据加载与回测配置高度模板化，迁移至本地 ETF 数据只需重写 HDF5 生成脚本并修改 Qlib YAML 中的标的池、基准与预测标签；但扩充财务 PIT 字段需自建数据源。
    - *[GitHub Repo | rdagent/scenarios/qlib/experiment/factor_data_template/generate.py, Lines 7-11]* `fields = ["$open", "$close", "$high", "$low", "$volume", "$factor"]; data.to_hdf("./daily_pv_all.h5", key="data")`
    - *[GitHub Repo | rdagent/app/qlib_rd_loop/conf.py, Lines 77-93]* `train_start: str = "2008-01-01"; test_start: str = "2017-01-01"; test_end: Optional[str] = "2020-08-01"`
    - *[Paper PDF | Page 15, Section 4.1]* `扩充了daily_pv.h5文件，加入三大财务报表中的相关字段...修改了数据读取逻辑，仅加载REQUIRED_FIELDS`

### Time Travel is Cheating: Going Live with DeepFund for Real-Time Fund Investment Benchmarking (Q=69, F=60)
- **Repo**: `found` https://github.com/HKUSTDial/DeepFund
- **Adaptation Effort**: 中（架构解耦良好，替换 ETF 行情接口改动较小，但因 ETF 缺失财报与内部人交易数据，需关闭或重构 Insider/Fundamental 分析师模块；因未能读取仓库源码，具体改动量待本地核验）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU，仅需云端 LLM API；按论文 24 个交易日 9 模型共 4320 次信号+1080 次决策推算，单模型单轮约 600 次调用，含重试与规划开销预计 $2-$25，选用 gpt-4.1-mini 等轻量模型可进一步降低成本）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低（论文原实验专门针对时间泄露设计，使用知识截止日期在 2024.06-2025.01 的模型在 2025.03.17-2025.06.29 实盘窗口测试；但注意 Qwen2.5-Max、Doubao-1.5-pro、GLM-4-Air 截止日期标注为 NA，且若后续研究者用更新的 LLM 回放 2025 年数据则会重新引入泄露风险）
- **Critical Blockers**: 代码库静态核验受阻：虽然 GitHub 搜索确认 HKUSTDial/DeepFund 存在（306 stars、47 forks、MIT 协议），但 inspect_github_repo 与 read_github_file 对该仓库及对比仓库均返回 not_found，无法核实 src/llm/prompt.py、依赖清单、数据加载与回测脚本的真实性与完整性，需人工在本地 clone 复核。, 文档信息不完备：附录 E 仅公开 Technical Analyst 与 Portfolio Manager 两个示例 Prompt，且未详述风控模块计算 optimal position ratio / tradable shares 的具体算法。, 外部实时数据源依赖：强依赖 Yahoo Finance / Alpha Vantage 实时行情、新闻及内幕交易流，复现历史窗口（2025年3-6月）可能面临接口限流或新闻流不可复原问题。

  - **System Design & Prompt Transparency**: 论文清晰定义了多智能体架构（Financial Planner、6类Analyst、Portfolio Manager）与核心数据结构，但附录E仅展示了2个示例Prompt，完整Prompt托管于仓库 src/llm/prompt.py，且本次静态工具未能拉取仓库源码进行核验。
    - *[Paper PDF | Page 21, Appendix E]* `the full details are documented in src/llm/prompt.py under our project repository https://github.com/HKUSTDial/DeepFund.`
    - *[Paper PDF | Page 21, Appendix E.1-E.2]* `Here we provide the prompt template of technical analyst and portfolio manager for illustration.`
    - *[GitHub Repo | GitHub Search Metadata (HKUSTDial/DeepFund)]* `DeepFund: Pilot for Your Next Fund Investment; stars: 306, forks: 47, Python`
  - **Engineering & Environment Viability**: 论文声明采用MIT开源协议并基于Yahoo Finance/Alpha Vantage模块化网关运行（实测信号有效率96%、决策有效率98%），但本次工具对仓库文件（README.md、requirements.txt、pyproject.toml、src/llm/prompt.py）均返回 not_found，无法静态确认依赖完整性与核心执行链路。
    - *[Paper PDF | Page 3, Live Environment]* `modular API gateway that interfaces with multiple financial data providers, such as Yahoo Finance and Alpha Vantage.`
    - *[Paper PDF | Page 5, Section 4]* `produced 4144 signals (96% validity) and 1059 trading decisions (98% validity).`
    - *[Paper PDF | Page 10, Section 9]* `code repository is publicly available and shared under the MIT license`
    - *[GitHub Repo | inspect_github_repo / read_github_file]* `status: not_found for README.md, src/llm/prompt.py, pyproject.toml, requirements.txt`
  - **Control Flow & Hidden Black-boxes**: 附录B.4公开了温度、重试次数、技术窗口与决策记忆长度等核心超参，且明确了报错兜底机制，但风控模块如何计算 tradable shares / optimal position ratio 及长期记忆检索截断细节在论文摘录中未给出公式。
    - *[Paper PDF | Page 18, Appendix B.4, Table 6]* `LLM temperature 0.5; Retry times 3; Technical window 100; Insider count 10; Decision memory size 5.`
    - *[Paper PDF | Page 21, Appendix E.2]* `tradable shares represent the shares that can be bought or sold, which is derived from the risk control module.`
    - *[Paper PDF | Page 5, Section 4]* `No signal provided due to error or Just hold due to error`
  - **Evaluation Replicability**: 评估指标（CR、CRbnh、SR、MDD、WR、Beta、Alpha）与基准（S&P 500、Buy&Hold）均为量化标准并在附录D给出完整公式；但主实验全量股票池在正文摘录中未完整列出，且实盘新闻/内幕交易流具有时效性，难以逐日精确回放。
    - *[Paper PDF | Page 20, Appendix D]* `risk-free rate based on the 1-month US Treasury bill (4.29% as of 2025-04-17)`
    - *[Paper PDF | Page 5, Section 4]* `The trading period is from March 17 to April 17, 2025, covering 24 trading days`
    - *[Paper PDF | Page 15, Appendix A.1]* `Gold (NEM, GLD, AEM, GFI, KGC), Oil & Gas (XOM, CVX, NFG, CRGY), Crypto (COIN, MSTR, MARA)`
  - **Domain Adaptation Effort**: 框架按LLM、数据源与Agent模块解耦设计，理论上替换OHLCV价格接口即可接入本地ETF数据；但ETF缺少公司财报(Fundamentals)与内部人交易(Insiders)数据，需裁剪或替换对应Analyst。
    - *[Paper PDF | Page 18, Appendix B.5]* `Data source module implements a similar abstraction for financial information, standardizing diverse sources`
    - *[Paper PDF | Page 17, Appendix B.1]* `MediaNews... Insiders... Fundamentals... OHLCV metrics`

### AlphaMemo: Structured Search-Process Memory for Self-Evolving Alpha Mining Agents (Q=45, F=74)
- **Repo**: `found` https://github.com/jarrettyu/alphamemo
- **Adaptation Effort**: 低（预计 1-2 小时，仅需在 sspm/runner.py 新增返回 MarketData 的本地 ETF 数据适配器；若需跑通组合回测还需补写 Qlib conf.yaml 与 read_exp_res.py，约 2-4 小时）
- **Reproduction Cost (API / Compute)**: 极低（纯 CPU 运行无需 GPU；单次 500 轮搜索约 500 次轻量 LLM API 调用，合计约 0.2-0.5M tokens，使用 deepseek/deepseek-v4-flash 或 gpt-4o-mini 预计 $0.1-$1/次，完整 3 seeds × 2 市场约 $1-$6）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（Prompt 仅输入抽象 OHLCV 符号公式而不含股票代码或历史新闻，避免了直接的个股事件泄露，且 future_return_label 正确采用 Ref($close, -21)/Ref($close, -1)-1；但 2016-2025 回测窗口早于 LLM 截止日期，存在经典量价因子先验泄露可能，且 build_us_qlib_yfinance.py 会丢弃 yfinance 缺失/退市标的，在 S&P 500 上存在潜在生存者偏差风险）
- **Critical Blockers**: 论文标注的仓库链接 https://github.com/jarrettyu/sspm 返回 404，需改用更名后的官方仓库 https://github.com/jarrettyu/alphamemo。, 下游 Qlib 组合回测链路（scripts/run_main.sh 与 export-qlib）依赖仓库外的 templates/qlib_factor_template 目录（conf_cn/us_combined_kdd_ver.yaml 与 read_exp_res.py，且 parents[3] 指向仓库父目录），开箱会触发 FileNotFoundError。, 代码与论文存在若干实现偏差：openai_compatible.py 默认 max_tokens=180 且无 disabled reasoning 参数、API 重试失败时会静默回退至启发式公式；graph_memory.py 更新记忆时使用 child category 而非论文所述 parent category；run_main.sh 默认超参（batch_size=10, success_icir=0.02, warmup=200）与论文 Table 8 不同。, 仓库未包含 Dockerfile、Qlib 原始行情数据及外部对比基线（AlphaGen/AlphaGPT/AlphaAgent/AlphaSAGE）实现。

  - **System Design & Prompt Transparency**: 架构、算法伪代码及完整的 LLM System/User Prompt 均已公开，仅论文声称的 AST 差异解析在代码中实际简化为正则/集合对比。
    - *[GitHub Repo | sspm/generation/openai_compatible.py, Lines 15-34]* `SYSTEM_PROMPT = """You are an expert quantitative alpha researcher. Generate exactly ONE formulaic alpha expression.`
    - *[GitHub Repo | sspm/core/motifs.py, Lines 52-95]* `def _ops(formula: str) -> set[str]: return set(re.findall(r"([A-Za-z][A-Za-z0-9_]*)\(", formula))`
    - *[Paper PDF | Page 12, Algorithm 1]* `Algorithm 1 AlphaMemo factor evolution loop. ... Derive realized motif m(p, c) and compute δ(p, c)`
  - **Engineering & Environment Viability**: 核心搜索、记忆与 IC/ICIR 评估链路真实完整且依赖现代（无 Dockerfile），但论文链接 404 且下游 Qlib 回测缺失外部模板目录，无法开箱跑通。
    - *[Paper PDF | Page 1, Abstract]* `Code is at https://github.com/jarrettyu/sspm.`
    - *[GitHub Repo | sspm/evaluation/qlib_data.py, Lines 32-33]* `SELF_EVO_ROOT = Path(__file__).resolve().parents[3]; FACTOR_TEMPLATE_DIR = SELF_EVO_ROOT / "templates" / "qlib_factor_template"`
    - *[GitHub Repo | requirements.txt, Lines 1-9]* `pyqlib==0.9.7, lightgbm==4.6.0, mlflow==3.12.0, yfinance>=0.2, baostock==0.9.1`
    - *[GitHub Repo | sspm/strategies/graph_memory.py, Lines 98-120]* `vetoed, severity = self.apv.check(category, motif); delta, conf = self.memory.query(category, motif)`
  - **Control Flow & Hidden Black-boxes**: 记忆更新、置信门控、否决阈值及探索比例均透明可配置，但代码与论文存在多处默认超参及异常回退逻辑不一致。
    - *[GitHub Repo | sspm/memory/residual.py, Lines 35-40, 105-107]* `if parent_quality >= 0.06: return "high" ... def __init__(self, veto_threshold: float = 0.80, min_observations: int = 5)`
    - *[GitHub Repo | sspm/generation/openai_compatible.py, Lines 49-50, 103-107]* `temperature: float = 0.7; max_tokens: int = 180 ... using fallback formula`
    - *[Paper PDF | Page 19, Appendix C]* `deepseek/deepseek-v4-flash ... temperature 0.7, a maximum output length of 1,024 tokens, and disabled reasoning.`
  - **Evaluation Replicability**: 指标与基线均为量化标准且搜索期 IC/ICIR 可纯 NumPy 复算，但仓库未附带 Qlib 回测模板、数据集及外部基线代码。
    - *[Paper PDF | Page 7, Table 2]* `Alpha158, GP, LightGBM, LSTM, AlphaGen, AlphaGPT, AlphaAgent, AlphaSAGE, AlphaMemo | IC ICIR RankIC RankICIR AR MDD Sharpe`
    - *[GitHub Repo | sspm/evaluation/formula_eval.py, Lines 18-42]* `daily_ic = rowwise_pearson(values, self.market.target); daily_ric = rowwise_spearman(values, self.market.target)`
    - *[GitHub Repo | sspm/evaluation/qlib_export.py, Lines 92-93]* `_write_qlib_config(config, out_dir / "conf.yaml", panel.spec, panel.dates); shutil.copyfile(read_exp_res_path(), ...)`
  - **Domain Adaptation Effort**: 数据接口高度解耦，仅需构造包含 OHLCV 矩阵与未来收益标签的 MarketData 对象即可接入本地 ETF 数据。
    - *[GitHub Repo | sspm/evaluation/qlib_data.py, Lines 57-66]* `def make_qlib_market_data(...) -> MarketData: ... return MarketData(features=panel.features, target=target)`
    - *[GitHub Repo | sspm/runner.py, Lines 182-193]* `if config.evaluator == "synthetic": return make_synthetic_market(...) if config.evaluator == "qlib": return make_qlib_market_data(...)`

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

### AlphaForge: A Framework to Mine and Dynamically Combine Formulaic Alpha Factors (Q=38, F=78)
- **Repo**: `found` https://github.com/DulyHao/AlphaForge
- **Adaptation Effort**: 中（预计 2-4 小时：需将本地 ETF OHLCV+VWAP 转为 Qlib bin 格式或重写 StockData._get_data，修改 gan/utils/data.py 路径与 CUDA 设置，并针对 ETF 较小截面调整 ic_thresh/ric 筛选阈值及补充回测脚本）
- **Reproduction Cost (API / Compute)**: 低（$0 LLM API 成本；非 LLM 框架，仅需单张消费级 GPU（如 RTX 3090/4090，8-16GB 显存）运行 NetG_DCGAN/NetP 与张量化因子计算，多年度×5 随机种子预计数小时、云端算力成本 <$5，无需多卡集群）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 低-中（无 LLM 预训练时间泄露风险；combine_AFF.py 显式设置 shift=21 匹配 Ref(vwap,-21)/Ref(vwap,-1)-1 目标滞后，有效避免滚动组合未来函数；但 fetch_baostock_data.py 基于当前日期拉取股票列表，若非 point-in-time 成分股则存在潜在生存者偏差风险）
- **Critical Blockers**: 非完全阻断但需手工修复：requirements.txt 固定旧版依赖（gym==0.21.0、torch==1.13.0、baostock==00.8.90 前导零笔误），且缺少 scikit-learn/tqdm 显式声明及 Dockerfile。, 仓库未包含论文 Figure 3 的 Qlib 模拟交易（Top-50、每日换手上限 5 只）组合回测脚本，exp_AFF_calc_result.ipynb 仅计算 IC/RankIC/ICIR 指标。, train_AFF.py 外层 while len(zoo_blds)<cfg.num_factors 循环无最大迭代次数保护，在小截面 ETF 数据集上若阈值过严可能死循环。, 论文正文引用了未包含在 10 页 arXiv PDF 中的 supplementary materials；且 Algorithm 2 描述按 IC 筛选排序，而 combine_AFF.py 实际按 RankIC/RankICIR 筛选排序。

  - **System Design & Prompt Transparency**: 本研究为非 LLM 的双阶段神经生成-预测模型（非 Multi-Agent Prompt 架构），生成器 NetG_DCGAN、预测器 NetP、损失函数与动态组合算法均完整开源。
    - *[Paper PDF | Page 3, Algorithm 1]* `Our factor mining model comprises a generator G and a differentiable predictor P`
    - *[GitHub Repo | train_AFF.py, Lines 225-228]* `from gan.network.predictor import NetP; NetG_CLS = NetG_DCGAN`
    - *[GitHub Repo | gan/network/loss.py, Lines 49-61]* `if cfg.l_simi != 0: loss += ...; if cfg.l_pred != 0: loss += ...`
  - **Engineering & Environment Viability**: 核心执行链路（train_AFF.py → combine_AFF.py → exp_AFF_calc_result.ipynb）完整且无空壳占位符，但缺乏 Dockerfile/environment.yml，依赖版本较旧且存在硬编码路径与 GPU 编号。
    - *[GitHub Repo | requirements.txt, Lines 1-10]* `baostock==00.8.90; gym==0.21.0; qlib==0.9.0; torch==1.13.0`
    - *[GitHub Repo | gan/utils/data.py, Lines 11-13]* `QLIB_PATH = {'day':'path/for/qlib',}`
    - *[GitHub Repo | combine_AFF.py, Line 3]* `os.environ["CUDA_VISIBLE_DEVICES"]='1'`
    - *[GitHub Repo | train_AFF.py, Lines 62, 221]* `from sklearn.model_selection import train_test_split; device = 'cuda:0'`
  - **Control Flow & Hidden Black-boxes**: 代码中给出了完整超参与早停逻辑，但论文将超参推至未附于 arXiv PDF 的补充材料，且存在外层 while 循环无上限保护及论文与代码的过滤指标差异。
    - *[Paper PDF | Page 5, Experiments]* `The hyperparameters could be found in supplementary materials`
    - *[GitHub Repo | train_AFF.py, Lines 188-200, 270]* `num_epochs_g = 200; g_es = 10; while len(zoo_blds)<cfg.num_factors:`
    - *[Paper PDF | Page 4, Algorithm 2]* `if ICtρ(f) > IC′ & ICIRt ˆρ(f) > ICIR′`
    - *[GitHub Repo | combine_AFF.py, Lines 206-210]* `aaaa = tmp[(tmp['ric']>0.02)&(tmp['ricir']>0.2)]`
  - **Evaluation Replicability**: IC/RankIC/ICIR/RankICIR 与 GP/RL/DSO/ML 基线均在仓库中实现，但缺少复现论文 Figure 3（Qlib Top-50 持仓与换手约束）的模拟交易回测脚本。
    - *[Paper PDF | Page 7, Simulated Trading]* `employed the Qlib framework... holding the top 50 stocks`
    - *[GitHub Repo | exp_AFF_calc_result.ipynb, Lines 99-106]* `tmp = dict(seed=seed, num=n_factors, ic=ic_mean, ric=rank_ic_mean, icir=..., ricir=...)`
    - *[GitHub Repo | README.md, Lines 46-64]* `GP/RL/DSO: train_RL.py; ML: exp_ML_train_and_result.ipynb`
  - **Domain Adaptation Effort**: 数据层强绑定 Microsoft Qlib REG_CN 格式及 Baostock 采集脚本，但 StockData 对外封装为 (days, features, stocks) 张量，迁移至本地 ETF 数据工作量中等。
    - *[GitHub Repo | alphagen_qlib/stock_data.py, Lines 73-74]* `from qlib.config import REG_CN; qlib.init(provider_uri=qlib_path, region=REG_CN)`
    - *[GitHub Repo | data_collection/fetch_baostock_data.py, Line 90]* `qry = bs.query_all_stock(day=str(datetime.date.today()))`

### 大语言模型投研应用：构建全自动的因子挖掘 AI 智能体 (Q=50, F=62)
- **Repo**: `found` https://github.com/OpenFinMind/CogAlpha_Prompt
- **Adaptation Effort**: 中低（若基于 thesimbl9/CogAlpha-Repro 二次开发，预计 0.5-2 天：需修复缺失的 FactorRAG 引用、重写 data/downloader.py 以接入本地 ETF OHLCV 数据并调整横截面过滤逻辑；若完全从官方 Prompts 仓库从零实现调度引擎，预计 3-5 天）
- **Reproduction Cost (API / Compute)**: 中（仅需闭源或托管 LLM API，无需本地多卡 GPU；研报实测单模型约消耗 10M Tokens、非并发约 24 小时，按主流 DeepSeek/Qwen API 单价估算单模型单次完整运行约 $5-$30）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（虽通过时序截断单元测试 FutureLeakageChecker 防范了代码层面的未来函数泄漏，但研报使用 2025-2026 年代模型 DeepSeek-v4-pro 与 Qwen3-VL-235B 回测 2020.01-2025.12 A 股行情，模型训练语料已涵盖该区间大量量化因子文献与市场规律；研报自身亦承认其创新能力主要表现为对训练语料的复现与微调，建议在模型知识截止后的严格样本外窗口重测）
- **Critical Blockers**: 研报本身未公开任何 GitHub 代码仓库或 A 股复现源码（仅含少量伪代码/类示意图）。, 所依据论文的官方仓库 OpenFinMind/CogAlpha_Prompt 仅开源 Prompt 模板（49个Markdown文件），明确不包含运行时代码、数据集与评估脚本，需结合社区复现库或自行编写调度与评估框架。, 第三方可运行复现仓库 thesimbl9/CogAlpha-Repro 在 cogalpha_runner.py 第 66 行引用了不存在的 agents.rag.factor_rag 模块，且缺少 A 股 Wind 数据清洗管道。, 研报未明确五种提示词改写模式对应的具体 temperature 参数范围及 LLM 报错修复重试次数上限，难以逐字复现相同结果。

  - **System Design & Prompt Transparency**: 广发研报详述了七级21智能体、4智能体质检器与思维进化架构，且所复现的CogAlpha官方仓库完整公开了全部49个Prompt模板，但研报自身未开源其A股改编后的提示词差异。
    - *[Paper PDF | Page 6, 一、（三）七级智能体架构]* `CogAlpha 的框架核心是一个从宏观到微观、从抽象到具体的七级智能体架构，共包含 21 个专用智能体。`
    - *[GitHub Repo | OpenFinMind/CogAlpha_Prompt: README.md, Lines 13-17]* `Seven-Level Agent Hierarchy... Multi-Agent Quality Checker... Thinking Evolution`
    - *[GitHub Repo | OpenFinMind/CogAlpha_Prompt: prompts/multi_agent_quality_checker/code_quality_agent.md, Lines 6-10]* `You are a code reviewer for quantitative alpha factors... Syntax errors... Pandas-specific issues`
    - *[GitHub Repo | OpenFinMind/CogAlpha_Prompt: prompts/thinking_evolution/mutation_agent.md, Lines 19-26]* `generate an improved version of the following alpha factor by applying intelligent mutations`
  - **Engineering & Environment Viability**: 研报本身与CogAlpha官方Prompt仓库均不包含可执行运行代码；第三方复现仓库CogAlpha-Repro具备完整核心模块，但存在缺失模块导入需手动修复。
    - *[GitHub Repo | OpenFinMind/CogAlpha_Prompt: README.md, Lines 19-21]* `This repository contains prompt templates only. It intentionally does not include runtime code`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: requirements.txt, Lines 1-10]* `pandas>=2.0.0; numpy>=1.24.0; scipy>=1.10.0; lightgbm>=3.3.0; openai>=1.0.0`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: llm_api.py, Lines 42-47]* `def call_llm(prompt, system_prompt, temperature=0.7, max_tokens=8192) -> str`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: cogalpha_runner.py, Line 66]* `from agents.rag.factor_rag import FactorRAG (文件在仓库中缺失，not_found)`
  - **Control Flow & Hidden Black-boxes**: 演化代数、种群/父代/子代规模及合格/精英阈值披露清晰，但研报未给出五种改写模式对应的具体temperature数值、记忆截断策略与完整修复重试上限。
    - *[Paper PDF | Page 12, 三、（一）设定]* `总生成代数 4，初始种群大小 8，父代池大小 4，子代倍数 3，子循环次数 3，每个子循环代数 8`
    - *[Paper PDF | Page 7, 一、（四）多样化生成提示词]* `不同模式分别对应不同的模型温度参数范围，更发散的模式则温度范围更高。`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: agents/evolution.py, Lines 38-40]* `EVOLUTION_MODES = ['mutation_only', 'crossover_only', 'crossover_then_mutation']; BATCH_SIZE = 12`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: agents/fitness.py, Lines 82-98]* `BOUNDS_ELITE = {'IC': 0.010, 'RankIC': 0.010...}; PERCENTILE_QUALIFIED = 65; PERCENTILE_ELITE = 80`
  - **Evaluation Replicability**: 采用IC、ICIR、RankIC、RankICIR等量化标准指标并给出明确10日调仓与股票过滤规则，但研报缺少经典基线策略对比与净值/换手/回撤分析。
    - *[Paper PDF | Page 12, 三、（一）设定]* `剔除非上市、摘牌、ST/*ST、涨跌停板、上市未满 1 年股票...每 10 个交易日...t+1 日均价买入`
    - *[Paper PDF | Page 8, 一、（六）评估指标]* `评估指标包括：IC、ICIR、RankIC、RankICIR...分别对每个指标取百分位数`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: ensemble_eval.py, Lines 1-14]* `Six output metrics: IC, RankIC, ICIR, RankICIR, AER, IR; Rolling training: step=126 trading days`
  - **Domain Adaptation Effort**: 因子输入高度统一为单标的OHLCV时间序列（MultiIndex (date, ticker)），将A股或美股数据接口替换为本地ETF日频数据仅需重写数据加载模块。
    - *[Paper PDF | Page 6, 一、（三）七级智能体架构]* `从原始的 OHLCV（开盘价、最高价、最低价、收盘价、成交量）数据出发，生成相应的因子代码。`
    - *[GitHub Repo | thesimbl9/CogAlpha-Repro: data/downloader.py, Lines 82-87]* `Returns DataFrame with MultiIndex (date, ticker) and columns [open, high, low, close, volume].`

### FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design (Q=58, F=52)
- **Repo**: `found` https://github.com/pipiku915/FinMem-LLM-StockTrading
- **Adaptation Effort**: 中（预计 1-3 天；需将 yfinance/Alpaca 新闻接口替换为本地 ETF 行情与资讯源，并为无 10-K/10-Q 财报的 ETF 重构中/深层记忆文档输入；data_loader 解耦度因未能读取仓库代码尚待本地核验）
- **Reproduction Cost (API / Compute)**: 中-高（闭源 LLM API 路径无需本地 GPU；单股单风险偏好约覆盖 414 个交易日，全量 5 股 × 3 风险偏好含新闻摘要、反思及 Guardrails 校验约数千至数万次调用，GPT-4 级预计 $50-$300+；若改用现代高性价比模型如 GPT-4o-mini 可显著降低预算；若复现 Llama2-70b-chat 需本地多卡 GPU）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（① 测试窗口为 2022-10 至 2023-04 [TSLA 扩展至 2022-02 至 2023-04]，使用 GPT-4/GPT-4-Turbo 等模型并直接传入 TSLA/NFLX/AMZN/MSFT/COIN 真实代码与历史日期，存在严重预训练知识泄露风险；② 正文第 15 页明确按测试集最高累计收益挑选最佳风险偏好，存在测试集过拟合/未来选择偏差；③ 收益公式未包含交易手续费与滑点。建议在 2025+ 样本外数据上盲测并固定风险偏好配置）
- **Critical Blockers**: 代码库静态核验受阻：虽然搜索命中官方高星仓库 pipiku915/FinMem-LLM-StockTrading (978 stars)，但 inspect_github_repo 与 read_github_file 对该仓库及多个 fork 均返回 not_found，核心 Prompt、记忆/决策源码、回测脚本及依赖文件均未完成静态核验（须在本地 git clone 后人工复核）。, PDF 缺少完整可复现附录与关键控制流超参：未包含 GitHub 链接及完整 Prompt 模板（多处以省略号截断），且缺失 temperature、Embedding 模型、记忆跨层迁移访问计数阈值与 Guardrails schema 定义。, 方法论与时间泄露风险：正文第 15 页在测试集上挑选最高收益的风险偏好报告结果（选择偏差），且未扣除交易成本/滑点；原实验含已弃用的 davinci-003，依赖 Alpaca/Benzinga 历史新闻 API。, ETF 场景数据结构不匹配：原设计依赖个股 SEC 10-Q/10-K 财报填充中/深层记忆，ETF 需另行构造替代性低频基本面/宏观文本。

  - **System Design & Prompt Transparency**: 论文清晰描述了单智能体三模块（Profiling、分层 Memory、Decision-making）及衰减公式，但 PDF 仅在图示中给出截断的示例 Prompt 且无完整附录 Prompt，同时仓库源码文件因工具返回 not_found 未能核验完整 Prompt。
    - *[Paper PDF | Page 5, Section 3.1 (Figure)]* `Character: As a risk-seeking trading agent, you are drawn to the thrill of high-risk, high-reward opportunities in trading.`
    - *[Paper PDF | Page 8, Section 3.2 (Figure 3)]* `Prompts: - 1)Summarize the contents: Summarize the provided documents/texts into a concise summary of {1000} tokens`
    - *[Paper PDF | Page 9, Section 3.2]* `This process is facilitated by the LLM validation tool Guardrails AI [17], which monitors critical memory IDs across different layers.`
    - *[GitHub Repo | pipiku915/FinMem-LLM-StockTrading (file inspection)]* `read_github_file on README.md and run.py returned status: not_found; prompt files could not be verified.`
  - **Engineering & Environment Viability**: 已通过搜索定位到与论文完全匹配的高星开源仓库（978 stars / 193 forks，Python），但静态检查工具对仓库文件树及依赖文件均返回 not_found，核心执行链路、依赖版本与 Guardrails/OpenAI 接口兼容性尚无法静态确认，且原实验包含已弃用的 davinci-003。
    - *[GitHub Repo | search_github_repos metadata (pipiku915/FinMem-LLM-StockTrading)]* `stars: 978, forks: 193, language: Python; description: FinMem: A Performance-Enhanced LLM Trading Agent with Layered Memory and Character Design`
    - *[GitHub Repo | pipiku915/FinMem-LLM-StockTrading (inspect_github_repo / read_github_file)]* `inspect_github_repo and read_github_file (requirements.txt, pyproject.toml, README.md, run.py) returned status: not_found.`
    - *[Paper PDF | Page 17, Section 6]* `FINMEM configured with davinci-003 and Llama2-70b-chat exhibited the lowest Annualized Volatility and Max Drawdown`
  - **Control Flow & Hidden Black-boxes**: 分层记忆衰减参数、抽样概率、淘汰阈值及检索量 K 已在正文公开，但 LLM 的 temperature、max_tokens、相关度 Embedding 模型、跨层迁移的访问计数阈值及 Guardrails 重试/回退逻辑在 PDF 中缺失且仓库配置未可核验。
    - *[Paper PDF | Page 9, Section 3.2]* `Through experimentation, we set αshallow = 0.9, αintermediate = 0.967 and αdeep = 0.988.`
    - *[Paper PDF | Page 9, Section 3.2]* `Memory events are purged when SE Recencyl is below 0.05 or SE Importancel is under 5 (pre-scaling).`
    - *[Paper PDF | Page 19, Section 6.3]* `We tested K values of 1, 3, 5, and 10, exploring FINMEM’s working memory capabilities`
  - **Evaluation Replicability**: 评估指标（累计对数收益、Sharpe、波动率、MaxDD、Wilcoxon 检验）与对比基线（Buy&Hold、SB3 DRL、GA、FinGPT）均为量化标准，但存在未计交易成本/滑点以及在测试集上挑选最佳风险偏好的方法论偏差。
    - *[Paper PDF | Page 13, Section 4.3]* `we compute Cumulative Returns over the specified period by summing daily logarithmic returns, as outlined in Equation 7.`
    - *[Paper PDF | Page 15, Section 5.1]* `The DRL algorithms were implemented using Stable Baselines 3 [41].`
    - *[Paper PDF | Page 15, Section 5.1]* `The reported performance outcomes are based on the setting that achieved the highest cumulative return during the testing phase.`
  - **Domain Adaptation Effort**: 原始数据基于 Yahoo Finance OHLCV、Alpaca News API 及 SEC 10-K/10-Q；迁移至 ETF 时除需替换行情与新闻源外，还需为缺少 10-K/10-Q 的 ETF 重新设计中/深层记忆文档源，且数据加载器解耦程度因无法读取仓库代码暂未确认。
    - *[Paper PDF | Page 10, Section 4.1]* `data from August 15, 2021, to April 25, 2023, sourced from ... Yahoo Finance (via yfinance) and Alpaca News API`
    - *[Paper PDF | Page 11, Table 1]* `Daily stock open-high-close-volume (OHLCV) data from Yahoo Finance. ... Form 10-Q ... Form 10-K`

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

### Trade in Minutes! Rationality-Driven Agentic System for Quantitative Financial Trading (Q=70, F=38)
- **Repo**: `found` https://github.com/general-liquidity/TiMi
- **Adaptation Effort**: 中高（仅替换 ETF OHLCV 数据接口约 0.5 天，但因缺少历史回测引擎、手续费/滑点模拟、闭环反思循环与指标重算模块，完整本地复现约需 3-7 天开发）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU；离线策略生成与优化每轮约 1+5N 次 API 调用。针对 5-10 只 ETF 跑 5 轮约 130-255 次调用，预计 $2-$20；若全量复现论文 213 个标的约 1,000-5,000+ 次调用，预计 $20-$150）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文 Table 1 回测 2024 年历史数据存在一定预训练截断重叠风险，但 Table 3 覆盖 2025 年 1-4 月相对样本外；代码层面 exclude_unclosed_candle 已剔除未收盘 K 线且宏观分析仅传入汇总指标，但 StrategyAdaptationAgent 仍传入标的名称，且 paper 模拟忽略手续费、滑点与排队位置导致执行结果偏乐观）
- **Critical Blockers**: 非官方实现：论文 PDF 未提供官方 GitHub 链接，所定位仓库（general-liquidity/TiMi，7 stars）为第三方研究复现且声明尚未复现论文收益与 137ms 延迟, 核心执行链路缺失（回测与评估）：timi/main.py 中 --mode backtest 未实现（直接 sys.exit(1)），且无 ARR/Sharpe/MDD 指标重算脚本及基线代码, 核心机制缩水：BotEvolutionAgent 生成的代码被硬编码为不可执行（executable: False），FeedbackReflectionAgent 仅做 LLM JSON 文本输出与启发式缩放（无 scipy/pulp 等真实 LP 求解器），run_optimization_stage 无多轮闭环仿真且冷启动跳过反思, 策略覆盖不全：仅实现现货网格交易（Binance Spot），无期货、做空、资金费率及 trend/stat-arb/mean-reversion 执行引擎, 配置缺陷：config.yaml 默认引用 gpt-5-2025-08-07 / gpt-5-pro-2025-10-06 等需手动替换的模型名；requirements.txt 误含已进入标准库的 asyncio>=3.4.3；仓库无 Dockerfile 且未经过任何实盘或测试网验证

  - **System Design & Prompt Transparency**: 论文未公开完整 Prompt 与官方仓库链接；第三方实现公开了全部 4 个 Agent 的真实 Prompt 与 LLM 调用，但存在显著简化（生成代码不可执行、无真实 LP 求解器）。
    - *[Paper PDF | Page 2, Figure 1]* `develop and optimize prototype trading bots through offline simulations`
    - *[Paper PDF | Page 15, Appendix A.1]* `sum Qi <= Qmax => sum qi <= Qmax / (A * cm * cf)`
    - *[GitHub Repo | timi/agents/macro_analysis.py, Lines 321-323]* `You are a quantitative trading strategist with expertise in technical analysis`
    - *[GitHub Repo | timi/agents/bot_evolution.py, Lines 10-13]* `The code this agent produces is inert... Nothing here may execute it`
    - *[GitHub Repo | timi/agents/feedback_reflection.py, Lines 348-350]* `Constraints are descriptive only... nothing in this dictionary sizes an order.`
  - **Engineering & Environment Viability**: 工程骨架与依赖较清晰，但缺失历史回测入口、Dockerfile 与 LP 求解库，且存在过期包声明及未经实盘/测试网验证的问题。
    - *[GitHub Repo | requirements.txt, Lines 8-22]* `openai>=1.10.0; anthropic>=0.18.0; ccxt>=4.2.0; asyncio>=3.4.3`
    - *[GitHub Repo | config.yaml, Lines 11-27]* `model: gpt-5-2025-08-07; model: gpt-5-pro-2025-10-06`
    - *[GitHub Repo | timi/main.py, Lines 522-524]* `logger.info("Backtesting mode not yet implemented"); sys.exit(1)`
    - *[GitHub Repo | README.md, Lines 39-40]* `Nothing in this repository has been run against an exchange, testnet or otherwise`
  - **Control Flow & Hidden Black-boxes**: 仓库明确配置了 Temperature、参数边界与 JSON 容错解析，但 Stage II 闭环优化实际仅单次执行、Anthropic 多轮历史被截断，且论文未披露实验所用 LLM 版本与停止条件。
    - *[GitHub Repo | config.yaml, Lines 126-132]* `historical_days: 90; max_cycles: 5; min_improvement: 0.05`
    - *[GitHub Repo | timi/main.py, Lines 267-272]* `if not reflection_enabled or not feedback: Skipping reflection`
    - *[GitHub Repo | timi/agents/feedback_reflection.py, Lines 27-28]* `MAX_INCREASE_FACTOR = 1.5; MAX_DECREASE_FACTOR = 0.25`
    - *[GitHub Repo | timi/llm/client.py, Lines 145-148]* `For simplicity, just use the last user message`
  - **Evaluation Replicability**: 论文采用标准量化指标（ARR/Sharpe/MDD）与主流基线，但仓库完全缺失回测脚本、指标重算代码及基线实现，无法开箱复现表格结果。
    - *[Paper PDF | Page 7, Table 1]* `Backtesting comparison on 2024 historical data across U.S. stock index futures`
    - *[Paper PDF | Page 8, Table 3]* `Live trading comparison... from 2025 January to April`
    - *[GitHub Repo | timi/main.py, Lines 522-524]* `Backtesting mode not yet implemented`
    - *[GitHub Repo | README.md, Lines 55-57]* `paper-mode simulation is optimistic by construction, with no queue position, no fees and no slippage`
  - **Domain Adaptation Effort**: 数据层与指标计算通过 BaseExchange 与标准 OHLCV DataFrame 解耦良好，接入本地 ETF 数据本身改动不大，但需自行补写回测撮合引擎与交易成本模型。
    - *[GitHub Repo | timi/data/market_data.py, Lines 316-328]* `volatility = (max_price - min_price) / recent_close`
    - *[GitHub Repo | timi/core/bot_engine.py, Lines 603-625]* `buy_price = current_price * ((1 - entry_depth) ** price_exp)`
    - *[GitHub Repo | timi/exchange/base.py, Lines 156-164]* `class BaseExchange(ABC): def __init__(self, api_key: str, api_secret: str`

### R&D-Agent: An LLM-Agent Framework Towards Autonomous Data Science (Q=33, F=72)
- **Repo**: `found` https://github.com/microsoft/RD-Agent
- **Adaptation Effort**: 中（若复用仓库内 qlib_rd_loop/factor_coder 扩展，约需 1-3 天接入本地 ETF 数据与 Qlib 格式；若仅按本论文 Data Science 管线从头适配量化回测，预计 3-5 天重写数据切分、grade.py 及防未来函数校验）
- **Reproduction Cost (API / Compute)**: 中-高（单任务运行 GPT-5 实测平均 API 成本 $20.74，范围 $15.82-$24.18，无需多卡但论文实验配置为 12 vCPU / 220GB RAM / 1× V100 运行 12h；若完整复现 75 任务×3 次种子，仅 LLM API 约需 ~$4,666；ETF 表格/时序轻量任务可降级模型与时间预算至单次 $5-$25、纯 CPU/单卡运行）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（论文采用 2025 年发布的 GPT-5 及 o3+GPT-4.1 在 2013-2023 年历史公开 Kaggle 竞赛如 MLE-Bench 上评估，存在显著预训练知识/高分方案记忆泄露风险；论文未涉金融回测，但迁移至 ETF 时若直接暴露标的/日期或由 ValidationSelector 多轮择优，将引入高未来函数与样本内过拟合风险，务必使用严格时序切分与 2025+ 样本外重测）
- **Critical Blockers**: 领域非直接对齐：本论文（arXiv:2505.14738）面向 Kaggle MLE-Bench 而非量化交易，若在真实 ETF 数据上复现需重写数据加载、因子/回测评估指标（替代 grade.py）并适配领域 Prompt（或切换至同仓库 R&D-Agent-Quant 模块）。, 关键超参数缺失：论文未披露交互核超参数 α/β/γ 具体数值、LLM temperature、最大迭代轮次与记忆截断策略。, 全量基准复现成本高：单任务约 $20.74 且需 1× V100 运行 12 小时，完整复现 75 任务×3 次运行预计 API 费用约 $4,666。, 审计受限提示：read_github_file 对仓库内部源码与 requirements.txt 返回 not_found，未能完成内部 Python 核心执行链路与回测脚本的逐行代码核验。

  - **System Design & Prompt Transparency**: 架构解耦清晰（Research/Development 双阶段六模块），论文附录 E 完整公开全部核心 Prompt 模板，官方仓库亦包含对应 Data Science 与 Qlib/Factor 提示词文件。
    - *[Paper PDF | Page 11, Reproducibility Statement]* `Complete prompts and technical specifications for each component are provided in Appendix E.`
    - *[Paper PDF | Pages 23-28, Appendix E.1-E.6]* `Competition Analysis Prompt —– Planning Component ... Dynamic Expert Role Assignment`
    - *[GitHub Repo | inspect_github_repo, prompt_related_files]* `rdagent/components/coder/data_science/pipeline/prompts.yaml; rdagent/app/qlib_rd_loop/prompts.yaml`
  - **Engineering & Environment Viability**: 官方仓库工程化程度高（MIT 协议、920 文件、PyPI 包入口、Docker 与约束文件齐备），但本次审计中受工具返回 not_found 限制，未能逐行核验内部 .py 核心执行脚本与 requirements.txt。
    - *[GitHub Repo | README.md, Line 28]* `arXiv-2505.14738`
    - *[GitHub Repo | pyproject.toml, Lines 32-35]* `requires-python = ">=3.10"; rdagent = "rdagent.app.cli:app"`
    - *[GitHub Repo | .env.example, Lines 12-20]* `MAX_RETRY=10; RETRY_WAIT_SECONDS=20; BACKEND=rdagent.oai.backend.LiteLLMAPIBackend`
    - *[GitHub Repo | inspect_github_repo, dependency_and_config_files]* `.devcontainer/Dockerfile; rdagent/scenarios/data_science/sing_docker/Dockerfile`
  - **Control Flow & Hidden Black-boxes**: 动态时间规划、DAG 并行探索与 10% 采样 Debug 机制描述清晰，但交互核公式中的超参数 α、β、γ、LLM temperature 及记忆窗口截断阈值未在论文正文中明确给出具体数值。
    - *[Paper PDF | Page 19, Appendix D.3.1, Eq. (1)]* `Uij = αSije−γL + β tanh(∆ij) ∈ [−2, 2]`
    - *[Paper PDF | Page 27, Appendix E.5]* `Data Sampling: Exactly 10% training data sampling with maintained class distributions`
    - *[Paper PDF | Page 6, Section 3.3]* `early stage (e.g., the first hour)... later stages (e.g., at 4h)`
  - **Evaluation Replicability**: 论文基于标准 Kaggle 基准 MLE-Bench（75 任务、3 随机种子）并披露详细消融与评分脚本规范，但指标为竞赛奖牌率而非量化金融标准指标（Sharpe/MaxDD/ICIR）。
    - *[Paper PDF | Page 8, Table 2]* `Valid Submission (%) Above Median (%) Bronze (%) Silver (%) Gold (%) Any Medal (%)`
    - *[Paper PDF | Page 28, Appendix E.6]* `Output format: "score": float, "metric": str`
    - *[Paper PDF | Page 18, Appendix D.2, Table 8]* `Average $6.99 $13.75 $20.74`
  - **Domain Adaptation Effort**: 论文主场景为通用 Kaggle MLE（非 ETF/量化回测），但同一官方仓库已集成 Qlib/因子挖掘扩展模块（对应姊妹论文 R&D-Agent-Quant），模块化目录有利于替换为本地 ETF 数据与回测接口。
    - *[GitHub Repo | README.md, Lines 38-40]* `R&D-Agent-Quant (arXiv:2505.15155) ... Apply R&D-Agent to quant trading`
    - *[GitHub Repo | inspect_github_repo, data_loader_related_files]* `rdagent/components/coder/data_science/raw_data_loader/exp.py`
    - *[GitHub Repo | inspect_github_repo, prompt_related_files]* `rdagent/components/coder/factor_coder/prompts.yaml`

### A Multimodal Foundation Agent for Financial Trading: Tool-Augmented, Diversified, and Generalist (Q=61, F=38)
- **Repo**: `not_found` 
- **Adaptation Effort**: 高（预计 3-5 天以上；因无开源代码库需从零实现 5 模块工作流、3 路向量记忆检索、K 线/交易图渲染与 XML 解析器，并将股票新闻/Expert Guidance 替换为本地 ETF 数据与适配指标）
- **Reproduction Cost (API / Compute)**: 高（FinAgent 本身无需本地 GPU；按每资产日至少 5 次 LLM/VLM 调用估算，单资产 398 日约 2,000 次、全量 6 资产约 1.2 万+ 次调用，含 K 线/交易图视觉输入与 Embedding，使用 GPT-4/4V 预计 $100-$500+；改用低价多模态 API 可显著降本）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（回测区间 2022-06-01 至 2024-01-01 覆盖 GPT-4/GPT-4V 预训练知识窗口，且 Prompt 直接输入 AAPL/TSLA 等资产名、代码、精确日期与 WWDC 等标志性新闻，存在明显预训练记忆泄露与幸存者偏差；此外低层反思模板含 price_change_description_with_next_trading，复现时必须严格隔离事后反思与当日决策时序，并在 2025+ 样本外数据重测）
- **Critical Blockers**: 无公开可访问的官方 GitHub 仓库（PDF 仅含 pyecharts 链接，图 4 路径为 FinAgentPrivate；搜索到的 effective-p/FinAgent 返回 not_found），仅文档附录披露完整 Prompts 与流程伪代码，需完全从零复现, 缺少可下载的数据集与采集脚本：原实验依赖每只资产 2,611–10,076 条历史新闻及 393–600 条 Expert Guidance，论文未提供获取渠道或数据快照, 关键工程超参与实现细节缺失：未披露 GPT-4/GPT-4V 具体模型版本、temperature、Embedding 模型、记忆检索 top-K、回看窗口（s/m/l）、交易成本/滑点及 XML 解析失败重试机制, 闭源 API 随机性与高额调用开销：论文附录 H.2 明确指出结果对 Prompt 和 OpenAI API 随机性敏感，且完整复现需大量多模态（含 K 线图与交易图）LLM 调用

  - **System Design & Prompt Transparency**: 论文附录 F 完整披露了 5 大核心模块的 HTML/XML 风格 Prompt 模板与输出格式，附录 E 提供了主流程伪代码，架构与 Prompt 透明度较高，但少量 iframe 细节需结合上下文补全。
    - *[Paper PDF | Page 17, Appendix F.1]* `2 templates and 7 iframe modules, the XML templates...`
    - *[Paper PDF | Page 24, Appendix F.2]* `analyze the summary of market intelligence and the Kline chart`
    - *[Paper PDF | Page 31, Appendix F.4]* `You should ONLY return a valid XML object.`
    - *[Paper PDF | Page 15, Appendix E.1]* `decision_res = decision.run(state, info, params, template,...)`
  - **Engineering & Environment Viability**: 无公开可访问的官方 GitHub 仓库（PDF 仅链接 pyecharts，图 4 暴露本地路径 FinAgentPrivate，候选仓库 effective-p/FinAgent 返回 not_found），缺失依赖清单、Dockerfile 与真实可执行源码，需从零搭建全部工程。
    - *[Paper PDF | Page 8, Figure 4]* `localhost:63342/FinAgentPrivate/runs/total_profit_2x3_box.html`
    - *[Paper PDF | Page 15, Appendix E.1]* `template = read_resource_file(...)`
    - *[GitHub Repo | https://github.com/effective-p/FinAgent]* `status: not_found`
  - **Control Flow & Hidden Black-boxes**: 虽给出主循环步骤与全仓买卖设定，但未公开具体 GPT-4/4V 版本、temperature、Embedding 模型、向量检索 top-K、回看窗口（s/m/l）及手续费/滑点；且论文承认受 OpenAI API 随机性影响严重。
    - *[Paper PDF | Page 38, Appendix H.2]* `controlling the randomness in the responses is not feasible.`
    - *[Paper PDF | Page 12, Appendix A Table 6]* `K Retrieved topk items; t-s, t-m, t-l price analysis`
    - *[Paper PDF | Page 43, Appendix H.5]* `buying means going all in, while selling means going all out.`
  - **Evaluation Replicability**: 评估指标（ARR%、SR、MDD%）及对比基线（B&H、MACD、KDJ&RSI、ZMR、LGBM、LSTM、Transformer、DQN、SAC、PPO、FinGPT、FinMem）均为标准量化指标与方法，但依赖的大规模新闻与 Expert Guidance 原始数据未开源。
    - *[Paper PDF | Page 8, Table 4]* `ARR% SR MDD% ... B&H MACD KDJ&RSI ZMR LGBM LSTM DQN SAC PPO`
    - *[Paper PDF | Page 7, Section 5.1 Table 3]* `Asset News 9748 10007 7923 8178 10076 2611`
    - *[Paper PDF | Page 35, Appendix H.1]* `applied OPTUNA for hyperparameter optimization`
  - **Domain Adaptation Effort**: Prompt 通过 $$asset_type$$、$$asset_name$$、$$asset_symbol$$ 等占位符与配置化数据集解耦，但因无源码且辅助规则策略针对个股设计（如 ETHUSD 性能反而下降），迁移至本地 ETF 需自建完整数据管线、图表渲染及适配后的技术指标工具。
    - *[Paper PDF | Page 14, Appendix E.1]* `dataset = DATASET.build(cfg.dataset)`
    - *[Paper PDF | Page 23, Appendix F.2]* `analyzing the price movement of a $$asset_type$$`
    - *[Paper PDF | Page 9, Section 7.1]* `auxiliary agents are specialized strategies tailored for stocks`

### TradingAgents: Multi-Agents LLM Financial Trading Framework (Q=54, F=38)
- **Repo**: `found` https://github.com/TauricResearch/TradingAgents
- **Adaptation Effort**: 中高（无法静态检查仓库data_loader解耦度；从论文工具调用看，将个股替换为ETF需改造或裁剪财报、内部人交易及个股Reddit/新闻接口，预计需重写多个数据源Tool及相应Prompt）
- **Reproduction Cost (API / Compute)**: 中高（无需本地GPU，纯API调用；论文脚注披露单次预测需11次LLM调用与20+次工具调用，若按3个月×3只股票约183次预测计算，需约2,000+次LLM调用及3,600+次工具调用；使用o1-preview/gpt-4o预计单次实验花费约$30-$150+，外加EODHD/Finnhub数据API成本）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（回测区间为2024年1-3月且直接向gpt-4o/gpt-4o-mini/o1-preview输入AAPL/GOOGL/AMZN等知名标的，论文未锁定模型版本快照，当前复现时新版本模型预训练语料已覆盖该时期行情；同时仅测试3只大盘科技股及3个月短窗口导致AAPL夏普高达8.21，存在显著样本选择与过拟合/泄露风险；且因源码不可读无法排查财务/新闻接口的时间戳泄露）
- **Critical Blockers**: 代码库静态核验受阻：官方仓库 https://github.com/TauricResearch/TradingAgents 及 search_github_repos 返回的 5 个镜像/衍生仓库在调用 inspect_github_repo 与 read_github_file 时均返回 status: not_found，无法确认核心执行脚本、Prompt源码与依赖清单的真实可用性。, 文档未公开完整System Prompts：论文正文与附录S1.4仅包含单日AAPL运行轨迹日志与工具调用记录，未提供各Agent的完整系统提示词模板，在无法读取仓库源码的情况下无法仅凭论文直接复现。, 关键超参缺失：辩论轮数 n、LLM temperature、精确API模型快照版本及记忆截断规则未在论文中披露。, 多源外部数据API依赖：运行轨迹依赖 Yahoo Finance、Finnhub、EODHD 与 Reddit 多源付费/限流API，缺失相应密钥或历史数据时无法直接复现原始实验。, 实验样本极小且存在报告不完整：正文提及AAPL/NVDA/MSFT/META/GOOGL，但Table 1仅报告AAPL/GOOGL/AMZN三个月结果，且AMZN的MACD基线数据缺失。

  - **System Design & Prompt Transparency**: 论文清晰描述了7类Agent角色与辩论协作流程，但正文及附录均未公开完整System Prompt模板（附录S1.4仅提供单日运行日志），且代码库静态读取返回not_found导致Prompt源码无法核验。
    - *[Paper PDF | Page 5, Section 3]* `TradingAgents defines seven distinct agent roles within a simulated trading firm: Fundamentals Analyst, Sentiment Analyst, News Analyst, Technical Analyst, Researcher, Trader, and Risk Manager.`
    - *[Paper PDF | Page 22, Appendix S1.4]* `We offer a comprehensive overview of the various agent roles... for Apple Inc. (Ticker: AAPL) as of November 19, 2024`
    - *[Paper PDF | Page 1-38, section_index]* `prompt_pages: [], hyperparameter_pages: [] (Appendix pages 22-38 contain execution logs and tool calls, not prompt templates)`
    - *[GitHub Repo | inspect_github_repo(TauricResearch/TradingAgents)]* `{"repo_url": "https://github.com/TauricResearch/TradingAgents", "status": "not_found"}`
  - **Engineering & Environment Viability**: 论文首页及多个高星社区衍生仓库确认官方开源地址存在，但在本次审计中inspect_github_repo与read_github_file对官方库及5个镜像库均返回not_found，无法静态核验依赖文件、Dockerfile与核心可执行链路。
    - *[Paper PDF | Page 1, Abstract]* `TRADINGAGENTS is available at https://github.com/TauricResearch/TradingAgents.`
    - *[GitHub Repo | search_github_repos('TradingAgents TauricResearch')]* `vongchu/TradingAgents_TauricResearch (307 stars); lucas8wong/multi-agent-llm-trading-framework ('Upstream study copy of TauricResearch/TradingAgents - arXiv 2412.20138')`
    - *[GitHub Repo | inspect_github_repo / read_github_file (6 repos tested)]* `All 6 tested repos (official + 5 forks/mirrors) returned status: 'not_found'; README.md, requirements.txt, and source code could not be inspected.`
    - *[Paper PDF | Page 24-29, Appendix S1.4]* `Tool calls require multiple external integrations: get_YFin_data, get_stockstats_indicators_report, get_finnhub_news, get_reddit_stock_info, get_EODHD_sentiment.`
  - **Control Flow & Hidden Black-boxes**: 论文披露了快/慢思考双模型选型与ReAct风格调用，但辩论轮数n、LLM temperature、模型快照版本号及长上下文记忆截断策略均未披露，且代码配置无法核验。
    - *[Paper PDF | Page 9, Section 4.2]* `They engage in natural language dialogue for n rounds, as determined by the debate facilitator agent.`
    - *[Paper PDF | Page 9, Section 4.3]* `Quick-thinking models, such as gpt-4o-mini and gpt-4o... deep-thinking models like o1-preview`
    - *[Paper PDF | Page 13, Section 6.1.4]* `showcasing its use of the ReAct-style prompting framework (Yao et al., 2023).`
  - **Evaluation Replicability**: 评估基线与指标均为量化标准且附录给出了公式，但回测窗口极短（仅2024 Q1三个月）且仅报告3只大盘科技股（Table 1中AMZN的MACD结果缺失，AAPL夏普高达8.21）。
    - *[Paper PDF | Page 10, Section 5.1]* `benchmark against five established strategies: Buy and Hold, MACD, KDJ+RSI, ZMR, and SMA... Cumulative Return (CR), Annualized Return (AR), Sharpe Ratio (SR), and Maximum Drawdown (MDD)`
    - *[Paper PDF | Page 19-20, Appendix S1.1-S1.2]* `SR = (R_bar - R_f) / sigma (S3); MDD = max((Peak_t - Trough_t) / Peak_t) * 100% (S4)`
    - *[Paper PDF | Page 11, Table 1]* `AAPL TradingAgents SR=8.21, CR=26.62%; AMZN MACD reported as '- - - -'`
  - **Domain Adaptation Effort**: 系统重度依赖个股专属数据（财报、内部人交易、Finnhub/EODHD新闻舆情及Reddit），迁移至ETF需重构或停用基本面/内部人交易相关工具，且因无法读取仓库代码而难以确认data_loader解耦程度。
    - *[Paper PDF | Page 10, Section 5.2]* `integrates historical stock prices, news articles, social media sentiment, insider transactions, financial statements, and 60 technical indicators per asset.`
    - *[Paper PDF | Page 33, Appendix S1.4]* `get_finnhub_company_profile, get_finnhub_company_financials_history, get_finnhub_company_insider_sentiment, get_finnhub_company_insider_transactions`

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

### EvolveTrade: Experience-Driven Policy Refinement for Self-Evolving LLM Trading Agents (Q=37, F=48)
- **Repo**: `not_found` 
- **Adaptation Effort**: 高（由于无开源仓库，需从零开发 Agent 编排、Python 沙箱、数据/新闻工具与回测框架，预计 2-4 天；若仅论将资产池替换为本地 ETF 的接口改造则约 1-2 小时）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU；采用轻量闭源 API 模型 GPT-5-mini / Gemini-2.5-Flash，单个月度窗口约 20 交易日、日均工具调用多轮交互，单次实验约 150-400 次 LLM 调用，3 次重复跨 3 个窗口预计 $5-$30，另计新闻检索 API 费用）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文明确声明回测窗口位于各模型知识截止日期之后且新闻严格截断至 t-1，降低了预训练泄露风险；但仍存在三项隐患：(1) 同收盘价 t 时刻同时决策、成交与估值，缺乏真实撮合滞后；(2) 若复现时使用实时联网搜索历史新闻，极易引入未来信息泄露，必须自建严格时间戳过滤的历史新闻库；(3) 15 只美股龙头股池存在潜在生存者偏差）
- **Critical Blockers**: 无公开 GitHub 仓库，仅文档披露完整 Prompts，需从零复现（PDF 及检索均未发现匹配的官方代码库；GitHub 上同名仓库 ezozu/EvolveTrade 为无关的 Rust NFT 市场项目）, 关键工程细节缺失：news_searcher 的检索数据源、查询参数及严格按 t-1 历史时间点过滤新闻的实现未披露；code_interpreter 持久化沙箱机制需自行构建, 推理与控制流超参缺失：未公开 temperature、max_tokens、单日工具调用上限、JSON 输出解析失败重试/回退逻辑及主实验默认更新周期 N

  - **System Design & Prompt Transparency**: 双智能体架构与核心操作 Prompt（Trading Agent 与 Policy Agent）在正文及附录 G 中完整公开，并附有进化后策略示例（附录 H），但缺乏开源代码库与工具后端实现细节。
    - *[Paper PDF | Page 5, Section 5.2]* `EvolveTrade applies refinement steps at a fixed period of N ≥ 1 trading days`
    - *[Paper PDF | Page 15, Appendix G]* `You MUST call all three tools before producing the final allocation.`
    - *[Paper PDF | Page 16, Appendix G]* `You are a **System Prompt Updater** for a single trading agent.`
  - **Engineering & Environment Viability**: 无公开 GitHub 仓库及任何依赖配置文件，需从零搭建工具调用循环、持久化 Python 执行沙箱、价格接口与按日截断的新闻检索模块；好在仅依赖标准 LLM API，无需本地 GPU。
    - *[Paper PDF | Page 15, Appendix G]* `Execute Python code in a persistent kernel. `get_price(tickers, start_date, end_date)``
    - *[Paper PDF | Page 16, Appendix G]* `Price data: Available up to trading date (t) - includes today's closing price`
  - **Control Flow & Hidden Black-boxes**: 文档披露了批更新周期 N（消融测试 1/3/5/7 天）及 50 日策略长度膨胀曲线（可达约 25k 字符），但未公开 LLM 解码超参（temperature 等）、单日最大工具调用次数、上下文截断机制与 JSON 解析失败重试策略。
    - *[Paper PDF | Page 8, Table 3 & Figure 6]* `Sensitivity to policy-update interval... 1 day / 3 days / 5 days / 7 days`
    - *[Paper PDF | Page 8, Section 6.3]* `The policy grows as new guidance is incorporated but contracts periodically`
  - **Evaluation Replicability**: 基线策略（SPY、B&H、MACD、KDJ&RSI、ZMR、SMA）、评估指标（SR、CR%、MDD%、WR%、Vol%、TO）、10 bps 交易成本口径及 15 只美股标的均清晰标准，易于本地重算；但未包含滑点/冲击成本及各技术指标的具体窗口参数。
    - *[Paper PDF | Page 11, Appendix A]* `all active strategies enforce a strict per-asset position cap of 1/N (where N = 15`
    - *[Paper PDF | Page 13, Appendix D, Table 6]* `applying a proportional transaction cost of 10 bps to traded portfolio value`
    - *[Paper PDF | Page 9, Limitations]* `do not capture slippage, market impact, or liquidity constraints.`
  - **Domain Adaptation Effort**: 因无现有代码库，需从零实现 get_price（返回 DataFrame/CSV）与 news_searcher 接口并替换 Fixed Block 中的资产列表即可适配本地 ETF 数据，接口抽象本身解耦清晰。
    - *[Paper PDF | Page 16, Appendix G]* `AAPL, MSFT, NVDA, JPM, V, JNJ, UNH, PG, KO, XOM, CAT, WMT, META, TSLA, AMZN, CASH`

### 深度学习系列之一：AI重塑量化，基于大语言模型驱动的因子改进与情绪Alpha挖掘 (Q=36, F=38)
- **Repo**: `found` https://github.com/chaseli2026/a-share-single-factor-mining
- **Adaptation Effort**: 中-高（仅复现低频Alpha158部分并切换为ETF行情数据约需1-2天；从零补齐自动化LLM调用循环及高频/AGRU/文本情绪全链路预计需2-4周）
- **Reproduction Cost (API / Compute)**: 中（仅低频Alpha158与基本面模块约50-200次DeepSeek API调用，预计$1-$5且无需GPU；若完整复现全报告，含Gemini 2.5 Pro解析近百万字调研纪要与高频AGRU训练，API预算约$10-$30+，且需单卡GPU及商业高频/文本数据源）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 高（低频主回测区间2013-12-31至2024-12-31及基本面区间至2025-06-30均完全早于DeepSeek/Gemini 2.5 Pro知识截止日期，存在LLM记忆经典因子结构的预训练泄露风险；多轮迭代直接在全样本区间筛选因子存在多重检验过拟合风险，尽管低频部分补充了2025-03至2025-12约9个月的样本外跟踪，但时间仍较短且基本面未见独立OOS检验）
- **Critical Blockers**: 无官方开源GitHub仓库：仅检索到0星第三方部分复现仓库(chaseli2026/a-share-single-factor-mining)，该仓库仅覆盖低频Alpha158单因子评估，缺少自动化LLM API调用与Prompt循环（仅人工在环静态JSON），核心执行链路不完整, 关键模块代码与Prompt缺失：第三方仓库未包含研报的基本面因子挖掘、高频分钟级Python代码生成、AGRU神经网络及Gemini 2.5 Pro调研纪要情绪Alpha提取模块；且PDF超过工具60页提取上限，第61-106页（高频、AGRU与情绪模块Prompt及超参）未能静态核验, LLM超参黑盒：研报未披露DeepSeek/Gemini具体模型版本、temperature、top_p及上下文窗口截断策略，仅在风险提示中承认依赖特定版本且输出具随机性, 商业与专有数据依赖：原始Wind财务数据、高频分钟线及近百万字上市公司调研纪要未随文或随仓库分发，外部个人研究者难以获取等价数据

  - **System Design & Prompt Transparency**: 研报无官方仓库，但正文披露了低频Alpha158与基本面因子的完整Prompt模板；所定位第三方仓库仅人工在环复现了低频模块且不含自动化LLM调用代码，且PDF第61-106页（高频代码生成、AGRU与调研纪要情绪Prompt）未能提取核验。
    - *[Paper PDF | Pages 14-15, Section 2.1.2]* `假如你是一位资深的量化选股因子专家，你将根据现有的截面日频量化选股因子的相关信息`
    - *[Paper PDF | Pages 42-43, Section 3.2]* `以 JSON 格式返回结果，确保输出是纯 JSON，没有额外文本，内容能被 json.loads 正确解析。`
    - *[GitHub Repo | README.md, Lines 34-35]* `LLM 提议器（人工在环）对最强基础因子提改进方案并迭代 2 轮`
  - **Engineering & Environment Viability**: 无官方代码库；第三方复现仓库（0星）依赖现代且精简，核心算子库与单因子评估/回测脚本真实可运行，但缺失LLM API自动调度、基本面挖掘、高频因子+AGRU及情绪提取四大核心执行链路，无法端到端拉起研报全系统。
    - *[GitHub Repo | README.md, Lines 1-4]* `仿东吴《深度学习系列1》的 LLM 驱动因子改进与生成`
    - *[GitHub Repo | requirements.txt, Lines 1-6]* `numpy>=1.24 pandas>=2.0 scipy>=1.10 torch>=2.0 matplotlib>=3.7 tushare>=1.2`
    - *[GitHub Repo | sf/run.py, Lines 28-40]* `def eval_one(expr: str, T: dict, ctx: dict, w: int = 20) -> dict: F = O.eval_expr(expr, T, w)`
  - **Control Flow & Hidden Black-boxes**: 研报明确了低频优化迭代停止规则（至少3次、达1.5倍RankIC提前终止、最多5次），但完全未披露DeepSeek/Gemini具体版本号、temperature、top_p及长上下文截断策略；第三方仓库以静态JSON候选替代了在线反思循环。
    - *[Paper PDF | Page 13, Section 2.1.2]* `至少进行 3 次深度优化...达到原始因子的 1.5 倍直接终止...最多尝试 5 次`
    - *[Paper PDF | Page 2, 风险提示 3)]* `依赖于特定版本的大语言模型，且大语言模型的输出具有随机性...导致报告结果无法复现`
    - *[GitHub Repo | sf/opt_candidates.json, Lines 1-8]* `"name": "KLEN_opt1", "expr": "ts_mean(max2(H-L, max2(abs(H-ref(A,1)), abs(L-ref(A,1)))),%d)/A"`
  - **Evaluation Replicability**: 评估指标高度标准化（RankIC、ICIR、分层多头/多空年化超额、收益波动比、最大回撤、Sharpe），研报交代了剔新股/ST、市值行业中性化及周频VWAP成交口径，第三方仓库亦内置完整回测与低相关性验证脚本，易于本地重算。
    - *[Paper PDF | Page 12, Section 2.1.2]* `回测区间：2013年12月31日至2024年12月31日...市值行业中性化...周频调仓，VWAP价格成交`
    - *[GitHub Repo | e2e/backtest.py, Lines 53-62]* `return {"ann_ret": ann, "ann_vol": vol, "sharpe": ann / vol, "mdd": mdd, "calmar": ann / abs(mdd)}`
  - **Domain Adaptation Effort**: 第三方仓库数据层高度解耦，仅需将本地行情/ETF长表通过make_panel.py转为(D,S) numpy面板即可复用算子与回测框架；但研报依赖Wind财务表、高频分钟线及调研纪要文本，替换为ETF需重写基本面/另类数据模块。
    - *[Paper PDF | Page 38, Section 3.1]* `从上市公司的利润表、资产负债表与现金流量表中，筛选出字段覆盖率高于 75%的核心财务项目`
    - *[GitHub Repo | data/make_panel.py, Lines 11-12]* `只做「长表 → 面板」的形状转换与标签计算，不带任何数据源凭据。`
    - *[GitHub Repo | sf/ops.py, Lines 33-35]* `BASE = Path(os.environ.get("SF_BASE", ...)); PAN = Path(os.environ.get("SF_PANEL", BASE / "panel"))`

### Decision Tree Induction Through LLMs via Semantically-Aware Evolution (Q=14, F=55)
- **Repo**: `found` https://github.com/tennisonliu/LLEGO
- **Adaptation Effort**: 中（预计 1-2 天：基于表格接口替换特征为 ETF 技术/量价指标工作量低，但需重构为严格时序滚动划分、替换已退役的 gpt-35-turbo-0301 并适配 logprobs，同时从零接入交易信号与回测评估模块）
- **Reproduction Cost (API / Compute)**: 低至中（无需本地 GPU，纯 LLM API + 轻量 CPU 树评估；按 N=25, G=25 估算单数据集单次运行约 250-1,250 次 API 调用，使用 gpt-4o-mini/3.5 级模型预计 $0.5-$3，gpt-4 级约 $3-$15；若完整复现 12 数据集×2 深度×3 种子共 72 次实验，总成本按比例放大）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文原基准使用早期 OpenML 表格数据集，作者通过移除语义信息的 LLEGO_no_semantics 与 2 个私有医疗数据集 MAGGIC/CUTRACT 验证非单纯记忆；但迁移至 ETF 量化时存在高风险陷阱：① 若沿用随机 train_test_split 会导致严重时序未来函数泄露；② 类别特征按全样本正类占比排序若在切分前执行将导致目标泄露；③ 若在 Prompt 中暴露历史标的/日期特征名称则存在 LLM 预训练时间泄露风险，建议严格采用匿名特征及 2025+ 样本外滚动回测）
- **Critical Blockers**: 静态代码核验受限：官方仓库 tennisonliu/LLEGO（5 stars，Python，2026-01 更新）与 nicolashuynh/LLEGO（4 stars，3 forks）均已通过论文与 GitHub 搜索确认存在，但本审计环境的 inspect_github_repo 与 read_github_file 对所有仓库（含无关对照仓库）均返回 not_found，无法静态核验依赖文件、Dockerfile 及真实可执行代码（如 JSON 解析容错与非空壳状态）, API 模型版本过期与 logprobs 强依赖：实验基于已逐步退役的 Azure OpenAI gpt-35-turbo (version 0301)，且变异算子 LLEGO_MUT 强依赖生成序列的 token log-probabilities 计算结构距离替代指标，部分新版闭源 API 或推理模型可能不支持或不兼容, 非量化金融回测系统：论文面向通用表格数据决策树归纳，不包含 ETF 因子工程、时序滚动切分、交易成本/滑点建模及 Sharpe/MaxDD/IC 等量化评估回测链路，直接用于量化复现需自行补全回测层

  - **System Design & Prompt Transparency**: 论文附录完整公开了变异/交叉双算子的 Prompt 模板、JSON 树表示及消融 Prompt，系统为单 LLM 驱动的进化搜索框架（非复杂多角色对话代理），透明度高；但因仓库静态读取受限，代码级 Prompt 拼接与解析容错未核验。
    - *[Paper PDF | Page 18, Appendix B, Figure 8]* `You should generate a diverse decision tree that is more interpretable. ... Return only the JSON in the format ## tree ##.`
    - *[Paper PDF | Page 18, Appendix B, Figure 9]* `Generate a different, interpretable decision tree which should have the improved fitness. ... only allowed to use operators [<, >, <=, >=].`
    - *[Paper PDF | Page 20, Appendix B, Figure 10]* `We represent trees in natural language as a nested dictionary.`
  - **Engineering & Environment Viability**: 论文与 GitHub 搜索均确认官方 Python 仓库存在（tennisonliu/LLEGO 与 nicolashuynh/LLEGO），但本环境无法读取任何仓库文件内容（工具均返回 not_found），依赖清单与入口脚本无法静态核验；且论文使用的 gpt-35-turbo-0301 版本已过期并依赖 token logprobs。
    - *[Paper PDF | Page 11, Reproducibility Statement]* `We provide the code to reproduce our results at https://github.com/nicolashuynh/LLEGO, and https://github.com/tennisonliu/LLEGO.`
    - *[GitHub Repo | GitHub Search Metadata (tennisonliu/LLEGO)]* `Official code repository for our ICLR'25 paper ... language: Python, stars: 5, updated_at: 2026-01-20T17:00:10Z`
    - *[Paper PDF | Page 24, Appendix C.3]* `we use gpt-35-turbo, version 0301 with default hyperparameters temperature = 0.7 and top_p = 0.95.`
  - **Control Flow & Hidden Black-boxes**: 核心进化超参（G=25, N=25, α=0.1, τ=10, arity=4, temp=0.7, top_p=0.95）和 CART 自助法初始化均已披露，但 JSON 失败重试/截断策略、κ_ops 具体值及 logprobs 长度归一化方式需源码确认；且文中存在 λ=4 与 ν=4 记号微差。
    - *[Paper PDF | Page 24, Appendix C.3]* `elitism selection to preserve the top 25 trees ... α = 0.1 ... τ = 10 ... λ = 4 parent trees.`
    - *[Paper PDF | Page 28, Appendix D.5, Table 10]* `LLEGO (N = 25, G = 25)`
    - *[Paper PDF | Page 31, Appendix D.7]* `LLEGOInit. 1 initializes populations using CART models trained on 25% bootstrap samples`
  - **Evaluation Replicability**: 原实验在 OpenML 通用表格分类/回归基准上采用 BAcc、MSE 及 DEO 等标准 ML 指标，易于在原领域重算；但完全缺少量化金融基准（Buy&Hold、动量、Fama-French）、金融指标（Sharpe/MaxDD/IC）及回测框架，且随机划分不适用于时间序列。
    - *[Paper PDF | Page 22, Appendix C.1]* `The 12 open-source tabular datasets are sourced from OpenML ... 7 are classification tasks, and 5 are regression tasks.`
    - *[Paper PDF | Page 23, Appendix C.1]* `train-validation-test split ratio of [0.2, 0.4, 0.4] ... we use train_test_split(seed=0).`
    - *[Paper PDF | Page 24, Appendix C.4]* `MSE (sklearn.metrics.mean_squared_error) ... balanced accuracy (sklearn.metrics.balanced_accuracy_score)`
  - **Domain Adaptation Effort**: 因仓库源码不可读无法确认 data_loader.py 的解耦程度，但从架构设计看仅需提供表格特征 (X, y)、特征范围/语义描述及标量适应度函数；迁移至 ETF 需额外编写时序滚动切分、信号回测及成本核算模块，整体改动量中等。
    - *[Paper PDF | Page 18, Appendix B, Figure 8]* `The features and their ranges are: {feature_semantics}.`
    - *[Paper PDF | Page 23, Appendix C.1]* `For categorical features ... we rank each category of the predictor by calculating the proportion of observations that fall into the outcome class 1`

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


### Evolving code with a large language model (Q=11, F=38)
- **Repo**: `found` https://github.com/ALFA-group/Tutorial_GP-LLM
- **Adaptation Effort**: 高（预计 2-4 天，因仓库代码无法读取且原方案仅做简单符号回归，需自行重写现代 LLM API 封装、ETF data_loader、时序因子原语及 IC/Sharpe 回测引擎）
- **Reproduction Cost (API / Compute)**: 低（仅需 LLM API，无需 GPU；论文 Table 5 实测单次 30 代实验 LLM GP 仅约 $3.90 / LLM GP Mu XO 约 $1.87，30 次重复预算 $50-$120，若换用现代轻量模型成本可降至 $1 以下/次）
- **LLM Temporal Leakage / Look-ahead Bias Risk**: 中（论文本身无历史金融行情回测窗口，但使用教科书级目标函数 x0^2+x1^2 且第 24 页已警示预训练数据记忆泄露风险；若迁移至 ETF 量化回测需对代码名称脱敏并在 LLM 知识截止日之后做样本外检验）
- **Critical Blockers**: 匹配的 GitHub 仓库 ALFA-group/Tutorial_GP-LLM 在静态审查（inspect_github_repo / read_github_file）时返回 not_found，无法核验真实可执行源码、requirements.txt 及完整目录结构，当前实质仅可依赖论文附录 Prompts 从零实现, 论文代码示例依赖已废弃的 openai<1.0 接口（openai.ChatCompletion.create）及已退役的 gpt-3.5-turbo-0613 模型快照，需重写 API 调用层, 论文与附录未包含独立的初始化 Prompt 模板（Appendix C 仅给出 C.0.2 单次生成 PROMPT 及变异/交叉/选择等模板），且缺乏金融原语、数据加载及量化回测脚本

  - **System Design & Prompt Transparency**: 论文正文与附录完整披露了 LLM_GP 算法框架、算子定义及绝大多数核心 Prompt 模板（但 GitHub 仓库代码无法静态读取以交叉核验）。
    - *[Paper PDF | Page 7, Algorithm 1]* `Operators iLLM, eLLM, ϕLLM, sLLM, vxoLLM, vmuLLM, rLLM, bLLM`
    - *[Paper PDF | Page 29, Appendix C.0.1]* `REPHRASE_MUTATION_PROMPT_FEW_SHOT = """ {n_samples} examples of mathematical expressions`
    - *[Paper PDF | Page 29-30, Appendix C.0.1-C.0.2]* `SELECTION_PROMPT_FEW_SHOT, CROSSOVER_PROMPT_FEW_SHOT, PROMPT`
  - **Engineering & Environment Viability**: 检索到匹配的官方实验室仓库但静态检查返回 not_found，无法验证源码与依赖文件；且论文示例使用已废弃的 OpenAI 旧版 SDK 与退役模型快照。
    - *[GitHub Repo | ALFA-group/Tutorial_GP-LLM (search metadata)]* `Code for Tutorial on Genetic Programming and Large Language Models (Python, 10 stars)`
    - *[GitHub Repo | ALFA-group/Tutorial_GP-LLM (inspect_github_repo)]* `status: not_found; README.md read_github_file status: not_found`
    - *[Paper PDF | Page 16, Figure 6]* `openai.ChatCompletion.create(model="gpt-3.5-turbo", messages=message, temperature=temp)`
  - **Control Flow & Hidden Black-boxes**: 种群规模、代数、温度、交叉/变异概率及 JSON 解析失败回退机制均已明确公开，但超 4,096 Token 时的上下文截断策略未详细给出。
    - *[Paper PDF | Page 17, Table 3 & Table 4]* `Population size 10, Generations 30, Crossover 0.8, Mutation 0.2, Token max size 4,096`
    - *[Paper PDF | Page 10, Figure 5]* `except (JSONDecodeError, KeyError, TypeError): phenotype = expression`
    - *[Paper PDF | Page 21, Section 5.3.4]* `The highest error rate is for selection. Replacement also throw errors... prompt size.`
  - **Evaluation Replicability**: 论文仅在简单合成符号回归（x0^2 + x1^2）上统计耗时、Token 与 API 成本，缺乏金融领域标准基线（如 Buy&Hold、Sharpe、MaxDD、IC/ICIR）与回测脚本。
    - *[Paper PDF | Page 17, Table 4]* `Primitives +,-,*, x0, x1, 1, 0; Solution x0^2 + x1^2; Exemplars 121 / 10`
    - *[Paper PDF | Page 18, Table 5]* `LLM GP: Mean Duration 1664.30s, Cost 3.90 USD; Tutorial GP: 0.10s, 0.00 USD`
  - **Domain Adaptation Effort**: 该框架为通用符号回归教学原型，不包含任何量化金融数据加载器、因子原语或回测引擎，迁移至 ETF 量化场景需从零搭建整条数据与评估链路。
    - *[Paper PDF | Page 15, Section 5.1.1-5.1.2]* `Problem Environments... example use case - Simplified Symbolic Regression`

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
