from .base import StrictModel
from .education import ResumeEducation
from .experience import ResumeExperience
from .header import ResumeHeader
from .metadata import ResumeMetadata
from .patents import ResumePatents
from .skills import ResumeSkills
from .summary import ResumeSummary


class ResumeData(StrictModel):
    metadata: ResumeMetadata
    header: ResumeHeader
    summary: ResumeSummary
    experience: ResumeExperience
    education: ResumeEducation
    patents: ResumePatents
    skills: ResumeSkills
