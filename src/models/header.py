from .base import StrictModel


class ResumeContactReferences(StrictModel):
    linkedin: str


class ResumeHeaderContact(StrictModel):
    location: str
    email: str
    phone: str
    references: ResumeContactReferences


class ResumeHeader(StrictModel):
    name: str
    contact: ResumeHeaderContact
