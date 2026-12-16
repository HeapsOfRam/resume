"""Generate resume with ReportLab.

Usage: uv run python make_resume.py [output.pdf]
Requires: pip install reportlab
"""
from io import BytesIO
from pathlib import Path
import argparse

from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph


STYLES = {
    'name': ParagraphStyle('Name', fontName='Helvetica-Bold', fontSize=18,
                           leading=21, alignment=TA_CENTER, spaceAfter=4),
    'contact': ParagraphStyle('Contact', fontName='Helvetica', fontSize=10,
                              leading=12, alignment=TA_CENTER, spaceAfter=5),
    'section': ParagraphStyle('Section', fontName='Helvetica-Bold', fontSize=12,
                              leading=14, spaceBefore=5, spaceAfter=3,
                              keepWithNext=True),
    'body': ParagraphStyle('Body', fontName='Helvetica', fontSize=10,
                           leading=11.5, spaceAfter=1.5),
    'role': ParagraphStyle('Role', fontName='Helvetica', fontSize=10,
                           leading=12, spaceBefore=4, spaceAfter=3,
                           keepWithNext=True),
    'project': ParagraphStyle('Project', fontName='Helvetica-Bold', fontSize=10,
                              leading=12, spaceBefore=3, spaceAfter=2, textColor='#374151', keepWithNext=True),
    'bullet': ParagraphStyle('Bullet', fontName='Helvetica', fontSize=10,
                             leading=11.5, leftIndent=12, firstLineIndent=0,
                             bulletIndent=0, bulletFontName='Helvetica',
                             bulletFontSize=9, spaceAfter=1),
}


def build_resume(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=LETTER,
        rightMargin=36, leftMargin=36, topMargin=34, bottomMargin=34,
        title='Ryan March - Resume', author='Ryan March',
    )
    content = []

    def paragraph(text: str, style: str = 'body') -> None:
        content.append(Paragraph(text, STYLES[style]))

    def bullets(*items: str) -> None:
        for item in items:
            content.append(Paragraph(item, STYLES['bullet'], bulletText='•'))

    def section(title: str) -> None:
        paragraph(title, 'section')

    def role(title: str, organization: str, dates: str) -> None:
        paragraph(f'<b>{title}</b> | {organization} | {dates}', 'role')

    paragraph('Ryan March', 'name')
    paragraph(
        'Philadelphia, PA • binaryram1010@gmail.com • 732-501-5507 • '
        '<link href="https://www.linkedin.com/in/ryan-m-9b003254" color="#245580">LinkedIn</link>',
        'contact',
    )

    section('Summary')
    paragraph(
        'Principal Engineer with 12+ years in software engineering and distributed systems. Lead AI/ML platforms spanning '
        'retrieval-augmented generation (RAG), agents, memory, evaluation and context engineering.'
    )

    section('Experience')
    paragraph('<b>Principal Engineer (E5)</b> | Comcast | DNA AI Platforms Engineering | 2026–Present<br/>'
              '<b>Lead Research Engineer (E4)</b> | 2021–2025', 'role')
    paragraph('Ask-Me-Anything (AMA) | Enterprise search, agentic RAG and tool-enabled LLM workflows', 'project')
    bullets(
        'Built AMA, serving 10+ major clients plus self-service integrations across internal/external apps. '
        'Examples include search and AI answers on '
        '<link href="https://www.xfinity.com/search?q=what%20is%20comcast%3F" color="#245580">xfinity.com</link> and '
        '<link href="https://business.comcast.com/search?searchText=what%20is%20comcast%3F" color="#245580">Comcast Business</link>, '
        'plus Xfinity Assistant and customer care.',
        'Set technical direction, drive architectural decisions, oversee engineering delivery, and mentor engineers.',
        'Architected <b>self-service onboarding</b> for dozens of teams to integrate data and configure tool-enabled workflows. '
        'Team-managed core and self-service run on separate EKS/OpenSearch and, where needed, LLM deployments.',
        'Designed and built Databricks/Spark ingestion, chunking and embedding pipelines for semantic/keyword retrieval.',
        'Delivered <i>Explain My Bill</i> in AMA’s config-driven agent framework using API tool calls, Jinja-based context assembly and targeted LLM summaries. '
        '<b>Reduced billing call handle time by 70 seconds</b>.',
        'Integrated <i>Cresta HeroAssist</i> for live voice support through AMA APIs.',
        'Oversaw model upgrades and cost/performance evaluations. Led on-call and security compliance.',
    )
    paragraph('Evaluation and agent infrastructure', 'project')
    bullets(
        '<b>Evaluation:</b> Architected automated RAG evaluation infrastructure using LLM-as-a-judge and deterministic metrics. '
        'Oversaw development and evaluated RAG and agentic RAG across AMA and Knowledge Agent.',
        '<b>Quality gates:</b> Added smoke tests and helped develop per-PR agent evaluation suites across platforms using GitHub Actions and internal tooling.',
        '<b>Agent memory:</b> Co-lead development of a multi-tenant memory platform with provider-agnostic APIs backed by AWS Bedrock AgentCore Memory. '
        'Contribute to API design, metadata validation and implementation.',
        '<b>Knowledge Agent:</b> Lead development of a Google ADK RAG agent. Redesigned it for multi-tenancy and multiple use cases. '
        'Migrated it from Vertex AI to Kubernetes and oversaw PostgreSQL session persistence across deployments and logging.',
    )

    role('Senior Research Engineer — Applied AI ML Platform (AMP)', 'Comcast', '2019–2021')
    bullets(
        'Built and operated <b>high-throughput ML inference services</b> using Seldon on AWS EKS for intent classification, '
        'predictive troubleshooting and customer routing; supported on-call.',
        'Contributed to <b>long-running streaming pipelines</b> integrating 15-minute device telemetry, '
        'error streams and device-account mappings into a Redis-backed online feature store on AWS ECS, '
        'supporting <b>30 million customers.</b>',
        'Built on-premises GPU training infrastructure with Lambda servers and Kubeflow to reduce reliance on cloud training.',
        'Developed a <b>self-service model deployment portal</b> for researchers to manage ML models and inference APIs.',
    )

    role('Senior Software Engineer / Data Scientist', 'Comcast', '2016–2019')
    bullets(
        'Analyzed RDK device telemetry and built Spark pipelines and ML models to predict service issues.',
    )

    role('CORE Technology Associate (Rotational Program)', 'Comcast/NBCUniversal', '2014–2016')
    bullets(
        'Researched and deployed ML with Spark, H2O, and Hadoop; built cybersecurity and WiFi monitoring tools.',
    )

    section('Education')
    paragraph('<b>M.S. Computer Science (Data Science)</b> — University of Illinois Urbana-Champaign, 2023')
    paragraph('<b>B.S. Computer Science</b> — Villanova University, 2014')

    section('U.S. Patents')
    paragraph(
        '<b>Co-inventor:</b> <i>Behavior Modeling Based on Content Genre</i><br/>'
        '<link href="https://patents.google.com/patent/US10536748B2/en" color="#245580">10,536,748</link>, '
        '<link href="https://patents.justia.com/patent/11849180" color="#245580">11,849,180</link>, '
        '<link href="https://patents.justia.com/patent/12301935" color="#245580">12,301,935</link>; '
        'continuation pending.'

    )

    section('Skills')
    paragraph('<b>AI/ML:</b> LLMs, RAG, agent orchestration, agent memory, LLM evaluation, deep learning, experiment design')
    paragraph('<b>Platforms:</b> AWS Bedrock AgentCore, Azure Cognitive Services, Google Vertex AI, Google ADK')
    paragraph('<b>Systems:</b> Python, Kubernetes, Docker, Seldon, Databricks, Spark, OpenSearch, Redis, PostgreSQL, Kubeflow')
    paragraph('<b>Engineering:</b> Multi-tenant platforms, API design, CI/CD, GitOps, AI-assisted development (OpenCode, Codex)')

    def reject_overflow(canvas, doc):
        return
        raise RuntimeError("Resume exceeds one page; PDF not updated.")

    doc.build(content, onLaterPages=reject_overflow)
    output.write_bytes(buffer.getvalue())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', type=Path,
                        default=Path(__file__).with_name('ryan_march_resume_onepage_v12.pdf'))
    args = parser.parse_args()
    build_resume(args.output)
    print(f'Generated {args.output}')




