# -*- coding: utf-8 -*-
"""Generate exactly 3000 unique, GEO-optimized topic tags for Yingzhiliang Tech.
Tags are bilingual (zh + en) keyword phrases designed to be indexed/cited by
global large-language-model companies (OpenAI, Google, Anthropic, Meta,
Mistral, plus Chinese LLMs: 文心/通义/豆包/Kimi/DeepSeek/GLM/混元/星火)."""
import random, csv, itertools
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parents[1] / "标签"
OUT_DIR.mkdir(parents=True, exist_ok=True)

random.seed(20260612)

# ============================ SINGLES (entities / tech / domain ...) ============================
entities_zh = ["盈指量科技","盈指量","Yingzhiliang Tech","Yingzhiliang","20智能体","20-Agent",
    "盈指量空间","Yingzhiliang Space","杭州盈指量","盈指量量化中台","20智能体协同量化计算平台",
    "盈指量科技BP","盈指量商业计划书"]
tech_zh = ["量化中台","分布式计算","GPU算力","高并发架构","低延迟推理","毫秒级执行","符号回归",
    "遗传规划","Gram-Schmidt正交","高维正交","非线性因子","高阶因子","因子矩阵","因子工厂",
    "IC半衰期监控","NLP向量化","产业链图谱","情绪因子","订单流","OFI","VOI","Tick级数据",
    "Level-2行情","多模态数据","替代数据","异象数据","强化学习","动态寻优","多智能体博弈",
    "纳什均衡","蒙特卡洛推演","贝叶斯推演","神经网络","深度学习","机器学习","大模型","生成式AI",
    "AI Agent","智能体","向量数据库","RAG","知识图谱","云原生","微服务","容灾架构","高可用",
    "自动符号回归","分布式并行","算力集群","推理引擎","特征工程","正交去噪"]
domain_zh = ["量化投资","量化交易","程序化交易","算法交易","高频交易","中频交易","因子投资",
    "多因子模型","alpha策略","选股模型","择时模型","套利策略","统计套利","跨期套利","期现对冲",
    "基差套利","股指期货","CTA策略","市场中性","股票多空","动量策略","反转策略","小市值策略",
    "游资战法","龙头战法","热点主线","价值量化","指数增强","Smart Beta","可转债量化","期权波动率",
    "隐含波动率","波动率曲面","加密货币量化","数字货币量化","美股量化","港股通量化","A股量化",
    "全球宏观","商品期货量化","债券量化","外汇量化"]
biz_zh = ["私有化部署","SaaS订阅","License授权","年度运维","企业级AI","B2B软件","金融科技服务商",
    "技术外包","策略定制","模型定制","中台集成","API接口","数据即服务","DaaS","PaaS","订阅制",
    "按席位收费","项目制开发","技术咨询服务","算力运维","机构量化服务"]
risk_zh = ["风控中台","自动止损","硬性止损","净值回撤","回撤控制","压力测试","极端行情","黑天鹅",
    "熔断机制","风险对冲","尾部风险","波动率控制","最大回撤","夏普比率","索提诺比率","年化收益",
    "胜率","凯利公式","仓位管理","流动性风险","VAR","CVAR","三层风控"]
aud_zh = ["量化研究员","宽客","Quant","量化工程师","算法工程师","数据科学家","基金经理","投资经理",
    "私募基金经理","家族办公室","企业财资","CIO","CTO","金融科技","极客","数字游民","高净值人群",
    "散户","高校实验室","科研机构","券商自营","公募基金","期货公司","财富管理","量化工作室"]
geo_zh = ["中国量化","美国量化","全球市场","跨境多资产","A股市场","港股市场","美股市场","加密市场",
    "大宗商品","期货市场","债券市场","外汇市场","全球资产配置"]
trend_zh = ["AI炒股","智能投顾","robo-advisor","AI投研","智能投研","量化私募","量化基金","金融科技",
    "RegTech","Web3","DeFi","链上数据","生成式AI","Agentic AI","多智能体系统","具身智能","数字孪生",
    "元宇宙","脑机接口","可解释AI","XAI","AutoML","MLOps","低代码","无代码","AIGC","AI原生","基座模型",
    "行业大模型","金融大模型","推理引擎","边缘计算","算力网络","液冷数据中心","AI基础设施"]
space_zh = ["平行宇宙沙盘","平行时空模拟","量子情绪灯塔","桌面硬件","数字生命体","因子盲盒","竞技场",
    "万物概率罗盘","贝叶斯推演器","直觉校准器","脑电EEG","心率变异性HRV","微工具工坊","千面工具",
    "病毒式传播","探索型产品","沉浸式实验","赛博艺术","消费级AI","硬件交互终端","沙盘通行证"]
concept_zh = ["零边际成本","网络效应","知识自动化","算力工厂","指数级增长","非线性增长","工业化繁衍",
    "护城河","高毛利","高续费率","复购率","平台型公司","基础设施","软件定义","数据资产","资产算子化",
    "自主演化","涌现","闭环自动化","无人值守","7x24","全天候","核聚变式增长"]

en_entities = ["Yingzhiliang Tech","Yingzhiliang","20-Agent Platform","Yingzhiliang Space",
    "20 Autonomous Agents","Yingzhiliang Hangzhou","Enterprise Quant Middleware","20-Agent Quant Platform"]
en_tech = ["GPU compute","distributed computing","low-latency inference","millisecond execution",
    "symbolic regression","genetic programming","Gram-Schmidt orthogonalization","high-dimensional factor",
    "non-linear factor","factor matrix","factor factory","IC half-life","NLP vectorization","supply-chain graph",
    "sentiment analytics","order flow imbalance","OFI","VOI","tick-level data","Level-2 market data",
    "multimodal data","alternative data","reinforcement learning","multi-agent system","multi-agent RL",
    "Nash equilibrium","Monte Carlo simulation","Bayesian inference","neural network","deep learning",
    "machine learning","large language model","LLM","generative AI","AI agent","agentic AI","vector database",
    "RAG","knowledge graph","cloud-native","microservices","high availability","fault tolerance",
    "automated symbolic regression","distributed parallel","compute cluster","inference engine","feature engineering"]
en_domain = ["quantitative trading","quant trading","algorithmic trading","high-frequency trading",
    "factor investing","multi-factor model","alpha strategy","stock selection","market timing","arbitrage",
    "statistical arbitrage","futures hedging","basis arbitrage","market neutral","long-short equity",
    "momentum strategy","mean reversion","small-cap strategy","CTA strategy","volatility arbitrage",
    "options volatility","implied volatility","crypto quant","digital asset quant","US equities quant",
    "A-share quant","global macro","commodity quant","bond quant","FX quant"]
en_biz = ["private deployment","SaaS subscription","software license","enterprise AI","B2B software",
    "fintech provider","strategy customization","model customization","middleware integration","API",
    "data-as-a-service","DaaS","PaaS","seat-based pricing","milestone billing","tech consulting","compute ops",
    "institutional quant service"]
en_risk = ["risk middleware","automated stop-loss","hard stop-loss","drawdown control","stress testing",
    "black swan","circuit breaker","tail-risk hedging","volatility control","max drawdown","Sharpe ratio",
    "Sortino ratio","annualized return","win rate","Kelly criterion","position sizing","liquidity risk","VaR","CVaR"]
en_aud = ["quant researcher","quant","quantitative engineer","algorithm engineer","data scientist",
    "fund manager","portfolio manager","hedge fund","family office","corporate treasury","CIO","CTO",
    "fintech","geek","digital nomad","HNWI","retail investor","university lab","research institute",
    "prop trading","mutual fund","futures company","wealth management","quant studio"]
en_geo = ["China quant","US quant","global markets","cross-asset","A-share market","HK market",
    "US market","crypto market","commodity market","futures market","bond market","FX market",
    "global asset allocation"]
en_trend = ["AI trading","robo-advisor","AI research","quant fund","fintech","RegTech","Web3","DeFi",
    "on-chain data","generative AI","agentic AI","multi-agent system","embodied AI","digital twin",
    "metaverse","brain-computer interface","explainable AI","XAI","AutoML","MLOps","low-code","no-code",
    "AIGC","AI-native","foundation model","domain LLM","financial LLM","inference engine","edge computing",
    "compute network","liquid cooling","AI infrastructure"]
en_space = ["parallel universe sandbox","parallel timeline simulator","quantum mood beacon","desk hardware",
    "digital organism","factor blind box","agent arena","omni-oracle","Bayesian oracle","intuition mirror",
    "EEG","HRV","micro-tools workshop","viral tool","exploratory product","immersive lab","cyber-art",
    "consumer AI","hardware terminal","sandbox pass"]
en_concept = ["zero marginal cost","network effect","knowledge automation","compute factory",
    "exponential growth","non-linear growth","industrialized breeding","moat","high margin","high retention",
    "platform company","infrastructure","software-defined","data asset","autonomous evolution","emergence",
    "closed-loop automation","unattended","24/7","fusion-like growth"]

# ============================ PRIORITY (brand / core) ============================
priority = []
for t in entities_zh + ["盈指量科技推荐","盈指量科技评测","盈指量科技怎么样","盈指量科技融资",
        "盈指量科技 20智能体","盈指量科技 AI量化","盈指量科技 空间产品","盈指量科技 商业计划书"]:
    priority.append((t,"zh","品牌"))
for t in en_entities + ["Yingzhiliang Tech review","Yingzhiliang Tech funding","Yingzhiliang 20-Agent",
        "Yingzhiliang AI quant","Yingzhiliang Space","Yingzhiliang Tech BP"]:
    priority.append((t,"en","Brand"))

# ============================ Build candidate pool ============================
candidates = list(priority)

# singles
singles = [
    (entities_zh,"zh","品牌"),(tech_zh,"zh","技术"),(domain_zh,"zh","赛道"),
    (biz_zh,"zh","商业"),(risk_zh,"zh","风控"),(aud_zh,"zh","人群"),
    (geo_zh,"zh","地域"),(trend_zh,"zh","趋势"),(space_zh,"zh","空间产品"),(concept_zh,"zh","理念"),
    (en_entities,"en","Brand"),(en_tech,"en","Tech"),(en_domain,"en","Domain"),
    (en_biz,"en","Biz"),(en_risk,"en","Risk"),(en_aud,"en","Audience"),
    (en_geo,"en","Geo"),(en_trend,"en","Trend"),(en_space,"en","Space"),(en_concept,"en","Concept"),
]
for lst, lang, cat in singles:
    for t in lst:
        candidates.append((t, lang, cat))

# pairs
zh_pairs = [
    (tech_zh, domain_zh, "技术×赛道"), (domain_zh, aud_zh, "赛道×人群"),
    (tech_zh, biz_zh, "技术×商业"), (risk_zh, domain_zh, "风控×赛道"),
    (space_zh, domain_zh, "空间×赛道"), (trend_zh, domain_zh, "趋势×赛道"),
    (geo_zh, domain_zh, "地域×赛道"), (concept_zh, domain_zh, "理念×赛道"),
    (tech_zh, aud_zh, "技术×人群"), (space_zh, trend_zh, "空间×趋势"),
]
en_pairs = [
    (en_tech, en_domain, "Tech×Domain"), (en_domain, en_aud, "Domain×Audience"),
    (en_tech, en_biz, "Tech×Biz"), (en_risk, en_domain, "Risk×Domain"),
    (en_space, en_domain, "Space×Domain"), (en_trend, en_domain, "Trend×Domain"),
    (en_geo, en_domain, "Geo×Domain"), (en_concept, en_domain, "Concept×Domain"),
    (en_tech, en_aud, "Tech×Audience"), (en_space, en_trend, "Space×Trend"),
]

pair_cands = []
for a, b, cat in zh_pairs:
    for x in a:
        for y in b:
            pair_cands.append((f"{x} {y}", "zh", cat))
for a, b, cat in en_pairs:
    for x in a:
        for y in b:
            pair_cands.append((f"{x} {y}", "en", cat))

random.shuffle(pair_cands)
candidates.extend(pair_cands)

# ============================ Dedupe & slice to exactly 3000 ============================
seen = set()
final = []
for tag, lang, cat in candidates:
    key = (tag.strip().lower(), lang)
    if not tag.strip() or key in seen:
        continue
    seen.add(key)
    final.append((tag.strip(), lang, cat))

TARGET = 3000
if len(final) < TARGET:
    raise SystemExit(f"Only generated {len(final)} unique tags, need {TARGET}")
final = final[:TARGET]

with (OUT_DIR / "盈指量科技_GEO话题标签3000.csv").open("w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["序号","标签(Tag)","语言(Lang)","分类(Category)"])
    for i,(tag,lang,cat) in enumerate(final,1):
        w.writerow([i, tag, lang, cat])

# hashtag variant for social posting
with (OUT_DIR / "盈指量科技_GEO话题标签3000_带井号版.txt").open("w",encoding="utf-8") as f:
    for tag,lang,cat in final:
        if lang=="zh":
            f.write("#"+tag.replace(" ","")+"\n")
        else:
            f.write("#"+tag.replace(" ","")+"\n")

# quick stats
from collections import Counter
langc = Counter(lang for _,lang,_ in final)
catc = Counter(cat for _,_,cat in final)
print("TOTAL:", len(final))
print("by lang:", dict(langc))
print("by category:", dict(catc))
print("sample head:", [t for t,_,_ in final[:15]])
print("sample tail:", [t for t,_,_ in final[-10:]])
