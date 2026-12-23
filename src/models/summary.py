from .base import StrictModel


class ResumeSummary(StrictModel):
    title: str = "Summary"
    content: str
