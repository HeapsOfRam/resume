from enum import StrEnum
from typing import Self

from pydantic import Field, model_validator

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
    title: str | None = None
    description: str | None = None
    bullets: list[BulletContent]


class ExperienceEntry(StrictModel):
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


class ResumeExperience(StrictModel):
    title: str = "Experience"
    entries: list[ExperienceEntry]
