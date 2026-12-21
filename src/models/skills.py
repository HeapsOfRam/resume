from .base import StrictModel


class SkillCategory(StrictModel):
    title: str
    items: list[str]

    def produce_category(self) -> str:
        return f"<b>{self.title}:</b> {', '.join(self.items)}"


class ResumeSkills(StrictModel):
    title: str = "Skills"
    categories: list[SkillCategory]

    def produce_skills(self) -> list[str]:
        return [
            category.produce_category() for category in self.categories
        ]