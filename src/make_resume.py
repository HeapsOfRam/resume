"""Generate resume with ReportLab.

Usage: uv run python make_resume.py [output.pdf]
Requires: pip install reportlab
"""
from io import BytesIO
from pathlib import Path
import argparse

from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import SimpleDocTemplate, Paragraph

from content import (
    DEGREES,
    EXPERIENCE_AMA,
    EXPERIENCE_AMP,
    EXPERIENCE_CORE,
    EXPERIENCE_DATA_SCIENTIST,
    EXPERIENCE_EVALUATION,
    PATENTS,
    SKILLS,
    SUMMARY_CONTENT,
)
from styles import STYLES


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
        SUMMARY_CONTENT
    )

    section('Experience')
    paragraph('<b>Principal Engineer (E5)</b> | Comcast | DNA AI Platforms Engineering | 2026–Present<br/>'
              '<b>Lead Research Engineer (E4)</b> | 2021–2025', 'role')
    paragraph('Ask-Me-Anything (AMA) | Enterprise search, agentic RAG and tool-enabled LLM workflows', 'project')
    bullets(
        *EXPERIENCE_AMA
    )
    paragraph('Evaluation and agent infrastructure', 'project')
    bullets(
        *EXPERIENCE_EVALUATION
    )

    role('Senior Research Engineer — Applied AI ML Platform (AMP)', 'Comcast', '2019–2021')
    bullets(
        *EXPERIENCE_AMP
    )

    role('Senior Software Engineer / Data Scientist', 'Comcast', '2016–2019')
    bullets(
        *EXPERIENCE_DATA_SCIENTIST
    )

    role('CORE Technology Associate (Rotational Program)', 'Comcast/NBCUniversal', '2014–2016')
    bullets(
        *EXPERIENCE_CORE
    )

    section('Education')
    for degree in DEGREES:
        paragraph(degree)

    section('U.S. Patents')
    paragraph(
        PATENTS
    )

    section('Skills')
    for skill in SKILLS:
        paragraph(skill)

    def reject_overflow(canvas, doc):
        raise RuntimeError("Resume exceeds one page; PDF not updated.")

    doc.build(content, onLaterPages=reject_overflow)
    output.write_bytes(buffer.getvalue())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output', nargs='?', type=Path,
                        default=Path(__file__).with_name('ryan_march_resume.pdf'))
    args = parser.parse_args()
    build_resume(args.output)
    print(f'Generated {args.output}')




