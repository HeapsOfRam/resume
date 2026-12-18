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
    EXPERIENCE_AGENT,
    PATENTS,
    SKILLS,
    SUMMARY_CONTENT,
)
from styles import (
    paragraph,
    bullets,
    section,
    role,
)


def build_header() -> list[Paragraph]:
    return [
        paragraph('Ryan March', 'name'),
        paragraph(
            'Philadelphia, PA • binaryram1010@gmail.com • 732-501-5507 • '
            '<link href="https://www.linkedin.com/in/ryan-m-9b003254" color="#245580">LinkedIn</link>',
            'contact'
        ),
    ]


def build_summary() -> list[Paragraph]:
    return [
        section('Summary'),
        paragraph(SUMMARY_CONTENT),
    ]


def build_experience() -> list[Paragraph]:
    return [
        section('Experience'),
        paragraph('<b>Principal Machine Learning Engineer (E5)</b> | Comcast | DNA AI Platforms Engineering | 2026-Present<br/>'
                  '<b>Lead Machine Learning Engineer (E4)</b> | 2023-2025', 'role'),
        paragraph('Ask-Me-Anything (AMA) | Enterprise search, agentic RAG and tool-enabled LLM workflows', 'project'),
        *bullets(*EXPERIENCE_AMA),
        paragraph('Evaluation and agent infrastructure', 'project'),
        *bullets(*EXPERIENCE_AGENT),
        role("Lead Research Engineer (2022-2023) | Senior Research Engineer (2019-2022)", "AMP | Comcast"),
        *bullets(*EXPERIENCE_AMP),
        role('Senior Software Engineer / Data Scientist', 'Comcast', '2016-2019'),
        *bullets(*EXPERIENCE_DATA_SCIENTIST),
        role('CORE Technology Associate (Rotational Program)', 'Comcast/NBCUniversal', '2014-2016'),
        *bullets(*EXPERIENCE_CORE),
    ]


def build_education() -> list[Paragraph]:
    return [
        section('Education'),
        *[paragraph(degree) for degree in DEGREES],
    ]


def build_patents() -> list[Paragraph]:
    return [
        section('U.S. Patents'),
        paragraph(PATENTS),
    ]


def build_skills() -> list[Paragraph]:
    return [
        section('Skills'),
        *[paragraph(skill) for skill in SKILLS],
    ]


def build_resume(output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer, pagesize=LETTER,
        rightMargin=36, leftMargin=36, topMargin=34, bottomMargin=34,
        title='Ryan March - Resume', author='Ryan March',
    )
    content = [
        *build_header(),
        *build_summary(),
        *build_experience(),
        *build_education(),
        *build_patents(),
        *build_skills()
    ]

    def reject_overflow(canvas, doc):
        return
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
