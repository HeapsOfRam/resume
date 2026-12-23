from .base import StrictModel


class ResumeMetadata(StrictModel):
    title: str
    author: str
    right_margin: int
    left_margin: int
    top_margin: int
    bottom_margin: int
