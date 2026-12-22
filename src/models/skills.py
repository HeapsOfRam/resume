from .base import StrictModel


class SkillCategory(StrictModel):
    title: str
    items: list[str]


class ResumeSkills(StrictModel):
    title: str = "Skills"
    categories: list[SkillCategory]
