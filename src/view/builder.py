from abc import ABC, abstractmethod
from io import BytesIO
from typing import Any

from models import ResumeData


class ResumeBuilder(ABC):
    REJECT_OVERFLOW: bool = True

    def __init__(self, resume_data: ResumeData) -> None:
        self.resume_data = resume_data

    def extra_pages_handler(self, *args: object, **kwargs: dict[str, Any]) -> None:  # noqa: U100
        if self.REJECT_OVERFLOW:
            raise RuntimeError("Resume exceeds one page; PDF not updated.")

    @abstractmethod
    def build_resume(self, buffer: BytesIO) -> None: ...  # noqa: U100
