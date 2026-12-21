from enum import StrEnum
from pydantic import Field, model_validator
from typing import Self

from .base import StrictModel


class RoleMode(StrEnum):
    SEPARATE_LINES = "separate_lines"
    COMBINED_ONELINE = "combined_oneline"


class ExperienceRole(StrictModel):
    title: str
    dates: str


# TODO: extend this to have more flexibility rather than just hold a string
class BulletContent(StrictModel):
    content: str


class ExperienceSubsection(StrictModel):
    section_id: str = Field(alias="id")
    title: str
    description: str | None = None
    bullets: list[BulletContent]


class ResumeExperience(StrictModel):
    role_id: str = Field(alias="id")
    role_mode: RoleMode
    organization: str | None = None
    company: str
    roles: list[ExperienceRole]
    bullets: list[BulletContent] | None = None
    subsections: list[ExperienceSubsection] | None = None

    @model_validator(mode="after")
    def validate(self) -> Self:
        if self.bullets is None and self.subsections is None:
            raise ValueError("either provide subsection or bullets!")
        if self.bullets and self.subsections:
            raise ValueError("only provide either bullets or subsections!")
        return self

    def render_single_line_roles(self) -> str:
        role_line_list: list[str] = []

        for idx,role in enumerate(self.roles):
            role_line = f"<b>{role.title}</b> | {self.company}"
            role_line += f"| {self.organization}" if self.organization and idx == 0 else ""
            role_line += f"| {role.dates}"

            role_line_list.append(role_line)

        return "<br/>".join(role_line_list)

    def render_combined_line_roles(self) -> str:
        role_line_list: list[str] = []

        org_str = f"| {self.organization}" if self.organization else ""

        if len(self.roles) == 1:
            role = self.roles[0]
            return f"{role.title} {org_str} | {self.company} | {role.dates}"

        for role in self.roles:
            role_line_list.append(
                f"{role.title} ({role.dates})"
            )

        return f"{' '.join(role_line_list)} {org_str} | {self.company}"


    def produce_roles(self) -> str:
        if self.role_mode == RoleMode.SEPARATE_LINES:
            return self.render_single_line_roles()
        return self.render_combined_line_roles()

    def produce_sections(self) -> dict[str | None, list[str]]:
        if self.bullets:
            return {None: [b.content for b in self.bullets]}

        return {
            section.title: [b.content for b in section.bullets]
            for section in self.subsections
        }



