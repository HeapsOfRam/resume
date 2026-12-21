from .base import StrictModel
from .education import ResumeEducation
from .experience import ResumeExperience
from .header import ResumeHeader
from .metadata import ResumeMetadata
from .patents import ResumePatents
from .skills import ResumeSkills

class ResumeData(StrictModel):
    metadata: ResumeMetadata
    header: ResumeHeader
    summary: str
    experience: list[ResumeExperience]
    education: ResumeEducation
    patents: ResumePatents
    skills: ResumeSkills
