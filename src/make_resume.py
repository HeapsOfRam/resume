"""Generate résumé with ReportLab.

Usage: uv run python make_resume_updated.py [output.pdf]
Requires: pip install reportlab
"""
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
                              leading=12, alignment=TA_CENTER, spaceAfter=7),
    'section': ParagraphStyle('Section', fontName='Helvetica-Bold', fontSize=12,
                              leading=14, spaceBefore=7, spaceAfter=4,
                              keepWithNext=True),
    'body': ParagraphStyle('Body', fontName='Helvetica', fontSize=10,
                           leading=12, spaceAfter=2),
    'role': ParagraphStyle('Role', fontName='Helvetica', fontSize=10,
                           leading=12, spaceBefore=5, spaceAfter=4,
                           keepWithNext=True),
    'bullet': ParagraphStyle('Bullet', fontName='Helvetica', fontSize=10,
                             leading=12, leftIndent=12, firstLineIndent=0,
                             bulletIndent=0, bulletFontName='Helvetica',
                             bulletFontSize=9, spaceAfter=2),
}


def build_resume(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output), pagesize=LETTER,
        rightMargin=40, leftMargin=40, topMargin=36, bottomMargin=36,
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
        '<link href="https://www.linkedin.com/in/ryan-m-9b003254">LinkedIn</link>',
        'contact',
    )

    section('Summary')
    paragraph(
        'Principal Engineer with 12+ years of software engineering experience specializing in distributed systems, '
        'production AI infrastructure, and ML platforms. Technical lead for enterprise-scale LLM '
        'infrastructure, including retrieval-augmented generation (RAG), agent orchestration, '
        'evaluation, memory, and context management. Experienced in developer-facing API design, multi-tenant'
        'platform architecture, cross-team delivery and production ML infrastructure.'
    )

    section('Experience')
    role('Principal Engineer (E5) / Lead Research Engineer — AMA Team', 'Comcast', '2021–Present')
    bullets(
        'Built and led technical direction for <b>Ask-Me-Anything (AMA)</b>, a self-service enterprise RAG, search, and LLM API/platform '
        'supporting employee and customer applications, including xfinity.com search traffic and its AI-generated search answers. ',
        'Co-lead development of a <b>multi-tenant agent memory platform</b> exposing provider-agnostic APIs backed by '
        'AWS Bedrock AgentCore Memory; contribute to architectural planning and hands-on implementation.',
        'Architected and oversaw development of <b>automated LLM evaluation infrastructure</b> combining '
        'LLM-as-a-judge and deterministic metrics; evaluated conventional and agentic RAG architectures.',
        'Extended platform APIs to support <b>tool use and multi-agent orchestration</b>; led technical planning, '
        'provided engineering oversight and mentored engineers.',
        'Architected a <b>self-service onboarding framework</b> enabling dozens of internal teams to integrate '
        'data into AMA with minimal engineering support.',
        'Overhauled and led "Knowledge Agent", an agentic RAG experience in Google ADK that relies on AMA APIs to '
        'provide stateful, conversational experiences to customer care agents',
        'Designed and built Databricks/Spark pipelines for document ingestion, chunking and embedding, '
        'powering <b>semantic and keyword retrieval</b> through a vector database.',
        'Delivered <i>Explain My Bill</i>, an applied LLM agent that <b>reduced call center handle time by 70 seconds</b> '
        'per billing-related customer call.',
        'Developed the <i>Cresta HeroAssist</i> integration, enabling an external technology partner to consume '
        'AMA APIs to assist customer service agents during live voice interactions.',
        'Oversaw LLM model upgrades and evaluations to improve cost/performance trade-offs while maintaining '
        'reliability and safety; led on-call support and addressed security compliance issues.',
    )

    role('Senior/Lead Research Engineer — Applied AI ML Platform (AMP)', 'Comcast', '2019–2021')
    bullets(
        'Deployed real-time ML inference services on Kubernetes (bare metal and AWS); led on-call rotations supporting them.',
        'Designed and implemented a Redis-backed online feature store for low-latency model inference using periodic telemetry and other data across 30 million Comcast customers.',
        'Created a GPU-enabled Kubeflow cluster to accelerate deep learning model training.',
    )

    role('Senior Software Engineer / Data Scientist', 'Comcast', '2015–2019')
    bullets(
        'Built Spark-based predictive pipelines to detect service issues from large-scale log data; '
        'engineered structured features from unstructured logs for training and production inference.',
    )

    role('CORE Technology Associate (Rotational Program)', 'Comcast/NBCUniversal', '2013–2015')
    bullets(
        'Researched and deployed ML solutions with Spark, H2O and Hadoop; built cybersecurity analytics '
        'and WiFi monitoring tools.',
    )

    section('Education')
    paragraph('<b>M.S. Computer Science (Data Science)</b> — University of Illinois Urbana-Champaign, 2023')
    paragraph('<b>B.S. Computer Science</b> — Villanova University, 2014')

    section('Skills')
    paragraph('<b>AI/ML:</b> LLMs, RAG, agent orchestration, agent memory, LLM evaluation, deep learning, experiment design')
    paragraph('<b>Platforms:</b> AWS Bedrock AgentCore, Azure Cognitive Services, Google Vertex AI, Google ADK')
    paragraph('<b>Systems:</b> Python, Kubernetes, Docker, Databricks, Spark, Redis, Kubeflow')
    paragraph('<b>Engineering:</b> Multi-tenant platforms, API design, CI/CD (GitHub Actions, Concourse), GitOps (Flux, Kustomize), AI-assisted development (OpenCode, Codex)')

    doc.build(content)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', type=Path,
                        default=Path(__file__).with_name('ryan_march_resume.pdf'))
    args = parser.parse_args()
    build_resume(args.output)
    print(f'Generated {args.output}')

