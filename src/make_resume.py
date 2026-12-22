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
    ExperienceEntry,
    ExperienceRole,
    ExperienceSubsection,
    PatentEntry,
    ResumeData,
    ResumeEducation,
    ResumeExperience,
    ResumeHeader,
    ResumePatents,
    ResumeSummary,
    RoleMode,
)
from styles import (
    paragraph,
    bullets,
    section,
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
    summary_data: ResumeSummary = resume_data.summary
    return [
        section(summary_data.title),
        paragraph(summary_data.content),
    ]

def build_experience_roles(entry: ExperienceEntry) -> list[str]:
    entry_data: list[str] = []
    org_str = f" | {entry.organization}" if entry.organization else ""

    if entry.role_mode == RoleMode.SEPARATE_LINES:
        for idx, single_role in enumerate(entry.roles):
            role_line: str = f"<b>{single_role.title}</b>"

            if idx == 0:
                role_line += f" | {entry.company}{org_str}"
            role_line += f" | {single_role.dates}"

            entry_data.append(role_line)
    elif entry.role_mode == RoleMode.COMBINED_ONELINE:
        if len(entry.roles) == 1:
            role_data: ExperienceRole = entry.roles[0]
            return [f"<b>{role_data.title}</b>{org_str} | {entry.company} | {role_data.dates}"]
        for single_role in entry.roles:
            entry_data.append(f"{single_role.title} ({single_role.dates})")

        entry_data = [f"<b>{' | '.join(entry_data)}</b>{org_str} | {entry.company}"]

    return entry_data


def build_experience(resume_data: ResumeData) -> list[Paragraph]:
    experience_data: ResumeExperience = resume_data.experience
    content: list[Paragraph] = [section(experience_data.title)]
    for entry in experience_data.entries:
        content.append(
            paragraph("<br/>".join(build_experience_roles(entry)), "role")
        )

        # TODO: we can probably fix the data model so even single section roles are subsections
        subsections: list[ExperienceSubsection] = entry.subsections or [
            ExperienceSubsection(
                id="empty",
                title=None,
                description=None,
                bullets=entry.bullets if entry.bullets else []
            )
        ]

        for subsection in subsections:
            if subsection.title:
                title  = " | ".join(
                    filter(None, (subsection.title, subsection.description))
                )
                content.append(paragraph(title, "project"))

            content += bullets(*[b.content for b in subsection.bullets])

    return content


def build_education(resume_data: ResumeData) -> list[Paragraph]:
    education_data: ResumeEducation = resume_data.education
    content: list[Paragraph] = [section(education_data.title)]

    content += [
        paragraph(f"<b>{degree.degree}</b> - {degree.school}, {degree.date}")
        for degree in education_data.degrees
    ]
    return content

def build_patent_entry(entry: PatentEntry) -> str:
    filings = ", ".join(
        f"<link href=\"{filing.link}\" color=\"#245580\">{filing.number:,}</link>"
        for filing in entry.filings
    )

    content = f"<b>{entry.role}:</b> <i>{entry.title}</i> | {filings}"

    if entry.continuation:
        content = f"{content}; continuation {entry.continuation.status}."

    return content

def build_patents(resume_data: ResumeData) -> list[Paragraph]:
    patent_data: ResumePatents = resume_data.patents
    content: list[Paragraph] = [section(patent_data.title)]

    content += [
        paragraph(build_patent_entry(entry))
        for entry in patent_data.entries
    ]
    return content


def build_skills(resume_data: ResumeData) -> list[Paragraph]:
    skill_data = resume_data.skills
    content: list[Paragraph] = [section(skill_data.title)]

    content += [
        paragraph(f"<b>{category.title}:</b> {', '.join(category.items)}")
        for category in skill_data.categories
    ]

    return content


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
