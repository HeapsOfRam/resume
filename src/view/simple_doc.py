"""Generate resume with ReportLab.

Usage: uv run python make_resume.py [output.pdf]
Requires: pip install reportlab
"""
from io import BytesIO

from reportlab.lib.pagesizes import LETTER
from reportlab.platypus import Paragraph, SimpleDocTemplate

from models import (
    ExperienceEntry,
    ExperienceRole,
    ExperienceSubsection,
    PatentEntry,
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

from .builder import ResumeBuilder


class SimpleDocResumeBuilder(ResumeBuilder):

    def build_header(self) -> list[Paragraph]:
        header_data: ResumeHeader = self.resume_data.header
        return [
            paragraph(header_data.name, 'name'),
            paragraph(
                f"{header_data.contact.location} • {header_data.contact.email} • {header_data.contact.phone} • "
                f"<link href=\"{header_data.contact.references.linkedin}\" color=\"#245580\">LinkedIn</link>",
                'contact'
            ),
        ]

    def build_summary(self) -> list[Paragraph]:
        summary_data: ResumeSummary = self.resume_data.summary
        return [
            section(summary_data.title),
            paragraph(summary_data.content),
        ]

    @staticmethod
    def _build_experience_section(entry: ExperienceEntry) -> list[str]:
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


    def build_experience(self) -> list[Paragraph]:
        experience_data: ResumeExperience = self.resume_data.experience
        content: list[Paragraph] = [section(experience_data.title)]
        for entry in experience_data.entries:
            content.append(
                paragraph("<br/>".join(self._build_experience_section(entry)), "role")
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

    def build_education(self) -> list[Paragraph]:
        education_data: ResumeEducation = self.resume_data.education
        content: list[Paragraph] = [section(education_data.title)]

        content += [
            paragraph(f"<b>{degree.degree}</b> - {degree.school}, {degree.date}")
            for degree in education_data.degrees
        ]
        return content

    @staticmethod
    def _build_patent_entry(entry: PatentEntry) -> str:
        filings = ", ".join(
            f"<link href=\"{filing.link}\" color=\"#245580\">{filing.number:,}</link>"
            for filing in entry.filings
        )

        content = f"<b>{entry.role}:</b> <i>{entry.title}</i> | {filings}"

        if entry.continuation:
            content = f"{content}; continuation {entry.continuation.status}."

        return content

    def build_patents(self) -> list[Paragraph]:
        patent_data: ResumePatents = self.resume_data.patents
        content: list[Paragraph] = [section(patent_data.title)]

        content += [
            paragraph(self._build_patent_entry(entry))
            for entry in patent_data.entries
        ]
        return content


    def build_skills(self) -> list[Paragraph]:
        skill_data = self.resume_data.skills
        content: list[Paragraph] = [section(skill_data.title)]

        content += [
            paragraph(f"<b>{category.title}:</b> {', '.join(category.items)}")
            for category in skill_data.categories
        ]

        return content

    def build_resume(self, buffer: BytesIO) -> None:
        doc = SimpleDocTemplate(
            buffer,
            pagesize=LETTER,
            rightMargin=self.resume_data.metadata.right_margin,
            leftMargin=self.resume_data.metadata.left_margin,
            topMargin=self.resume_data.metadata.top_margin,
            bottomMargin=self.resume_data.metadata.bottom_margin,
            title=self.resume_data.metadata.title,
            author=self.resume_data.metadata.author,
        )

        content = [
            *self.build_header(),
            *self.build_summary(),
            *self.build_experience(),
            *self.build_education(),
            *self.build_patents(),
            *self.build_skills()
        ]

        doc.build(content, onLaterPages=self.extra_pages_handler)
