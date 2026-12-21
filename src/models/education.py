from math import degrees

from .base import StrictModel


class ResumeDegree(StrictModel):
    degree: str
    school: str
    date: str

    def produce_degree(self) -> str:
        return f"<b>{self.degree}</b> - {self.school}, {self.date}"


class ResumeEducation(StrictModel):
    title: str = "Education"
    degrees: list[ResumeDegree]

    def produce_degrees(self) -> list[str]:
        return [
            degree.produce_degree() for degree in self.degrees
        ]