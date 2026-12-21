"""Generate resume with ReportLab.

Usage: uv run python make_resume.py [output.pdf]
Requires: pip install reportlab
"""
from io import BytesIO
from pathlib import Path
import argparse

from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import SimpleDocTemplate, Paragraph

from models import (
    ResumeData,
    ResumeEducation,
    ResumeExperience,
    ResumeHeader,
    ResumeMetadata,
    ResumePatents,
    ResumeSkills,
)
from styles import (
    paragraph,
    bullets,
    section,
    role,
)


def build_header(resume_data: ResumeData) -> list[Paragraph]:
    header_data: ResumeHeader = resume_data.header
    return [
        paragraph(header_data.name, 'name'),
        paragraph(
            f"{header_data.contact.location} • {header_data.contact.email} • {header_data.contact.phone} • "
            f"<link href=\"{header_data.contact.references.linkedin}\" color=\"#245580\">LinkedIn</link>",
            'contact'
        ),
    ]


def build_summary(resume_data: ResumeData) -> list[Paragraph]:
    summary_data: str = resume_data.summary
    return [
        section('Summary'),
        paragraph(summary_data),
    ]


def build_experience(resume_data: ResumeData) -> list[Paragraph]:
    experience_data: list[ResumeExperience] = resume_data.experience
    content: list[Paragraph] = []
    for role in experience_data:
        content.append(paragraph(role.produce_roles(), "role"))
        for section_title,section_content in role.produce_sections().items():
            if section_title:
                content.append(paragraph(section_title, "project"))
            content += bullets(*section_content)

    return content

def build_education(resume_data: ResumeData) -> list[Paragraph]:
    education_data: ResumeEducation = resume_data.education
    return [
        section(education_data.title),
        *[paragraph(degree) for degree in education_data.produce_degrees()],
    ]


def build_patents(resume_data: ResumeData) -> list[Paragraph]:
    patent_data: ResumePatents = resume_data.patents
    return [
        section(patent_data.title),
        paragraph(*patent_data.produce_filings()),
    ]


def build_skills(resume_data: ResumeData) -> list[Paragraph]:
    skill_data = resume_data.skills
    return [
        section(skill_data.title),
        *[paragraph(skill) for skill in skill_data.produce_skills()],
    ]


def build_resume(output: Path) -> None:
    resume_content = ResumeData.from_yaml("content/resume.yaml")

    output.parent.mkdir(parents=True, exist_ok=True)
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=LETTER,
        rightMargin=resume_content.metadata.right_margin,
        leftMargin=resume_content.metadata.left_margin,
        topMargin=resume_content.metadata.top_margin,
        bottomMargin=resume_content.metadata.bottom_margin,
        title=resume_content.metadata.title,
        author=resume_content.metadata.author,
    )

    content = [
        *build_header(resume_content),
        *build_summary(resume_content),
        *build_experience(resume_content),
        *build_education(resume_content),
        *build_patents(resume_content),
        *build_skills(resume_content)
    ]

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
