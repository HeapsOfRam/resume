from abc import ABC, abstractmethod
from io import BytesIO

from models import ResumeData

class ResumeBuilder(ABC):
    REJECT_OVERFLOW: bool = True

    def __init__(self, resume_data: ResumeData):
        self.resume_data = resume_data

    def extra_pages_handler(self, *args, **kwargs):
        if self.REJECT_OVERFLOW:
            raise RuntimeError("Resume exceeds one page; PDF not updated.")

    @abstractmethod
    def build_resume(self, buffer: BytesIO) -> None:
        ...