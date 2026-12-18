from typing import Final

_XFINITYCOM_LINK: Final[str] = "https://www.xfinity.com/search?q=what%20is%20comcast%3F"
_CB_LINK: Final[str] = "https://business.comcast.com/search?searchText=what%20is%20comcast%3F"
_LINK_COLOR: Final[str] = "#245580"

SUMMARY_CONTENT: Final[str] = (
    "Principal Machine Learning Engineer with 12+ years in software engineering and distributed systems. "
    "Lead AI/ML platforms spanning retrieval-augmented generation (RAG), agents, memory, "
    "evaluation and context engineering."
)

EXPERIENCE_AMA: Final[list[str]] = [
    (
        "Built AMA, serving 10+ major clients plus self-service integrations across internal/external apps, "
        "including search and AI answers on "
        f"<link href=\"{_XFINITYCOM_LINK}\" color=\"{_LINK_COLOR}\">xfinity.com</link> and "
        f"<link href=\"{_CB_LINK}\" color=\"{_LINK_COLOR}\">Comcast Business</link>, "
        "plus Xfinity Assistant and customer care."
    ),
    (
        "Set technical direction, drive architectural decisions, oversee engineering delivery, "
        "and mentor engineers. "
        "Contribute to MCP service design exposing AMA tools to agents."
    ),
    (
        "Architected <b>self-service onboarding</b> for dozens of teams to integrate data and configure tool-enabled workflows. "
        "Team-managed core and self-service run on separate EKS/OpenSearch and, where needed, LLM deployments."
    ),
    (
        "Designed and built Databricks/Spark ingestion, chunking and embedding pipelines for semantic/keyword retrieval. "
        "Contributed to reranking with behavioral and freshness signals, and to OpenSearch optimization."
    ),
    (
        "Delivered <i>Explain My Bill</i> in AMA’s config-driven agent framework using API tool calls, Jinja-based context assembly and targeted LLM summaries. "
        "<b>Reduced billing call handle time by 70 seconds</b>."
    ),
    (
        "Integrated <i>Cresta HeroAssist</i> for live voice support through AMA APIs."
    ),
    (
        "Oversaw model upgrades and cost/performance evaluations. Led on-call and security compliance."
    ),
]

EXPERIENCE_AGENT: Final[list[str]] = [
    (
        "<b>Evaluation:</b> Architected automated RAG/agentic RAG eval infrastructure "
        "(LLM-as-a-judge, deterministic metrics); "
        "oversaw development for AMA and Knowledge Agent; "
        "extending access to help stakeholders identify content gaps."
    ),
    '<b>Quality gates:</b> Added smoke tests and helped develop per-PR agent evaluation suites across platforms using GitHub Actions and internal tooling.',
    '<b>Agent memory:</b> Co-lead development of a multi-tenant memory platform with provider-agnostic APIs backed by AWS Bedrock AgentCore Memory. '
    'Contribute to API design, metadata validation and implementation.',
    (
        "<b>Knowledge Agent:</b> Lead Google ADK RAG agent development; "
        "redesigned for multi-tenancy and varied use cases; "
        "migrated from Vertex AI to Kubernetes; "
        "oversaw PostgreSQL session persistence across deployments and logging."
    ),
]

EXPERIENCE_AMP: Final[list[str]] = [
    'Built and operated <b>high-throughput ML inference services</b> using Seldon on AWS EKS for intent classification, '
    'predictive troubleshooting and customer routing; supported on-call.',
    'Contributed to <b>long-running streaming pipelines</b> integrating 15-minute device telemetry, '
    'error streams and device-account mappings into a Redis-backed online feature store on AWS ECS, '
    'supporting <b>30 million customers.</b>',
    'Built on-premises GPU training infrastructure with Lambda servers and Kubeflow to reduce reliance on cloud training.',
    'Developed a <b>self-service model deployment portal</b> for researchers to manage ML models and inference APIs.',
]

EXPERIENCE_DATA_SCIENTIST: Final[list[str]] = [
    'Analyzed RDK device telemetry and built Spark pipelines and ML models to predict service issues.',
]

EXPERIENCE_CORE: Final[list[str]] = [
    'Researched and deployed ML with Spark, H2O, and Hadoop; built cybersecurity and WiFi monitoring tools.',
]

DEGREES: Final[list[str]] = [
    '<b>Master of Computer Science (Data Science)</b> - University of Illinois Urbana-Champaign, 2023',
    '<b>B.S. Computer Science</b> - Villanova University, 2014',
]

PATENTS: Final[str] = (
    '<b>Co-inventor:</b> <i>Behavior Modeling Based on Content Genre</i> | '
    '<link href="https://patents.google.com/patent/US10536748B2/en" color="#245580">10,536,748</link>, '
    '<link href="https://patents.justia.com/patent/11849180" color="#245580">11,849,180</link>, '
    '<link href="https://patents.justia.com/patent/12301935" color="#245580">12,301,935</link>; '
    'continuation pending.'
)

SKILLS: Final[list[str]] = [
    '<b>AI/ML:</b> LLMs, RAG, agent orchestration, agent memory, LLM evaluation, deep learning, experiment design',
    '<b>Platforms:</b> AWS Bedrock AgentCore, Azure Cognitive Services, Google Vertex AI, Google ADK',
    '<b>Systems:</b> Python, Kubernetes, Docker, OpenSearch, Databricks, Helm, Spark, Seldon, Redis, PostgreSQL, Kubeflow',
    '<b>Engineering:</b> Multi-tenant platforms, API design, CI/CD, GitOps, AI-assisted development (OpenCode, Codex)',
]
