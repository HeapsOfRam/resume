# Re-import dependencies after reset
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_LEFT

import copy

# Define styles
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='Header', fontSize=16, leading=20, spaceAfter=10, alignment=1))
styles.add(ParagraphStyle(name='SubHeader', fontSize=12, leading=14, spaceAfter=6, textColor="black", spaceBefore=6))
styles.add(ParagraphStyle(name='Body', fontSize=10, leading=12))
styles.add(ParagraphStyle(name='Summary', fontSize=10, leading=12, spaceAfter=6))

# File path
#resume_filename_updated = "/mnt/data/Resume_AI_ML_Hybrid_Updated.pdf"
resume_filename_updated = "./ryan_march_resume.pdf"

# Create document
doc = SimpleDocTemplate(resume_filename_updated, pagesize=LETTER,
                        rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

content = []

header_intro_style = copy.deepcopy(styles['Body'])
header_intro_style.alignment = 1

# Header
content.append(Paragraph("<b>Ryan March</b>", styles['Header']))
content.append(Paragraph("Philadelphia, PA • binaryram1010@gmail.com • 732-501-5507 • <link href=https://www.linkedin.com/in/ryan-m-9b003254>LinkedIn</link>", header_intro_style))
content.append(Spacer(1, 8))

# Summary
content.append(Paragraph("<b>Summary</b>", styles['SubHeader']))
content.append(Paragraph("Machine learning engineer with 10+ years building large-scale ML systems and applied AI products. Led design of enterprise LLM platforms (RAG, agent workflows, evaluation pipelines) used across Comcast. Skilled in bridging research and engineering — from model training and deployment to production-scale APIs supporting millions of users.", styles['Summary']))

# Experience section
content.append(Paragraph("<b>Experience</b>", styles['SubHeader']))

bullet_style = ParagraphStyle(
    name='BulletStyle',
    parent=styles['Body'],
    alignment=TA_LEFT,
    #leftIndent=0.10 * inch,        # Indents the entire paragraph
    #firstLineIndent=-0.25 * inch,  # Pulls the first line back
    bulletIndent=0 * inch,         # Controls bullet position within the left indent
    bulletFontName='Symbol',
    bulletFontSize=10,
    bulletAnchor='start',
)

# AMA Team
content.append(Paragraph("<b>Lead Research Engineer — Ask-Me-Anything (AMA) Team</b> | Comcast — 2021–Present", styles['Body']))
content.append(Spacer(1, 6))
content.append(
        ListFlowable(
            [
                Paragraph(
                    "Developed AMA, an enterprise <b>LLM platform</b> (retrieval augmented generation, agent workflows, automated evaluation) enabling safe and auditable LLM adoption across Comcast.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Lead AMA team; <b>planned new features, provided technical guidance and oversight, and mentored</b> junior engineers.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Designed and built <b>end-to-end pipelines</b> (Databricks, Spark) for ingesting, chunking, and embedding documents for upload to a vector database powering semantic and keyword document searches.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Supported and implemented a variety of <b>client integrations</b> within AMA to improve both employee and customer experiences.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Extended <b>API functionality</b> enabling tool use, multi-agent orchestration, and automated evaluation using LLM-as-a-judge.",
                    bullet_style
                ),
                Paragraph(
                    "Oversaw and evaluated <b>LLM model upgrades</b> for the AMA platform (such as from GPT 3.5-turbo to GPT 4o-mini), improving cost/performance trade-offs while maintaining reliability and safety.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Delivered applied LLM agents including <i>Explain My Bill</i> which reduced call center handle time by 70 seconds per customer for billing-related calls.",
                    bullet_style
                ),
                Paragraph(
                    "Architected a <b>self-service onboarding framework</b> enabling dozens of internal teams to rapidly integrate data into AMA with minimal engineering support.",
                    bullet_style
                ),
                Paragraph(
                    "Ensured stability and security of the AMA platform by <b>leading rotational on-call support and promptly addressing security compliance issues.</b>"
                )
            ],
            bulletType="bullet"
        )
)
content.append(Spacer(1, 6))

# AMP Team
content.append(Paragraph("<b>Senior/Lead Research Engineer — Applied AI Machine Learning Platform (AMP)</b> | Comcast — 2019–2021", styles['Body']))
content.append(Spacer(1, 6))
content.append(
        ListFlowable(
            [
                Paragraph(
                    "Deployed <b>real-time ML inference services</b> on Kubernetes (bare metal + AWS).<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Designed and implemented <b>Redis-backed</b> online feature store to serve low-latency models.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Created <b>GPU-enabled Kubeflow cluster</b> to accelerate deep learning model training.<br/>",
                    bullet_style
                )
            ],
            bulletType="bullet"
        )
)
content.append(Spacer(1, 6))

# Senior Software Engineer / Data Scientist
content.append(Paragraph("<b>Senior Software Engineer / Data Scientist</b> | Comcast — 2015–2019", styles['Body']))
content.append(Spacer(1, 6))
content.append(
        ListFlowable(
            [
                Paragraph(
                    "Built <b>Spark-based predictive pipelines</b> to detect service issues from large-scale log data.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Engineered structured features from <b>unstructured logs</b>, supporting both model development and production inference.<br/>",
                    bullet_style
                )
            ],
            bulletType="bullet"
        )
)
content.append(Spacer(1, 6))

# CORE Program
content.append(Paragraph("<b>CORE Technology Associate (Rotational Program)</b> | Comcast/NBCUniversal — 2013–2015", styles['Body']))
content.append(Spacer(1, 6))
content.append(
        ListFlowable(
            [
                Paragraph(
                    "Researched and deployed <b>ML solutions</b> using Spark, H2O, and Hadoop on enterprise-scale datasets.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "Built <b>cybersecurity analytics</b> and WiFi monitoring tools to track high-risk activities and monitor system reliability.<br/>",
                    bullet_style
                )
            ],
            bulletType="bullet"
        )
)
content.append(Spacer(1, 6))

# Education
content.append(Paragraph("<b>Education</b>", styles['SubHeader']))
content.append(Spacer(1, 6))

content.append(
        ListFlowable(
            [
                Paragraph(
                    "M.S. Computer Science (Data Science) — University of Illinois Urbana-Champaign, 2023",
                    bullet_style
                ),
                Paragraph(
                    "B.S. Computer Science — Villanova University, 2014",
                    bullet_style
                )
            ],
            bulletType='bullet'
        )
)
content.append(Spacer(1, 6))

# Skills
content.append(Paragraph("<b>Skills</b>", styles['SubHeader']))
content.append(
        ListFlowable(
            [
                Paragraph(
                    "<b>ML/AI</b>: LLMs (RAG, evaluation, agent workflows), deep learning, predictive modeling, experiment design.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "<b>Systems</b>: Kubernetes (Flux, Gitops, Kustomize), Docker, Databricks, Redis.<br/>",
                    bullet_style
                ),
                Paragraph(
                    "<b>Programming/Workflow</b>: Python, CI/CD (GitHub Actions, Concourse).<br/>",
                    bullet_style
                ),
                Paragraph(
                    "<b>Other</b>: Leadership & mentorship.",
                    bullet_style
                )
            ],
            bulletType="bullet"
        )
)

# Build PDF
doc.build(content)

resume_filename_updated

