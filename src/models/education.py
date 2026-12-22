from math import degrees

from .base import StrictModel


class ResumeDegree(StrictModel):
    degree: str
    school: str
    date: str


class ResumeEducation(StrictModel):
    title: str = "Education"
    degrees: list[ResumeDegree]
