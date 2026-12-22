from typing import Literal

from .base import StrictModel


class PatentFiling(StrictModel):
    number: int
    link: str


class PatentContinuation(StrictModel):
    status: Literal["pending"] = "pending"


class PatentEntry(StrictModel):
    title: str
    role: Literal["Co-inventor"] = "Co-inventor"
    filings: list[PatentFiling]
    continuation: PatentContinuation | None = None


class ResumePatents(StrictModel):
    title: str = "U.S. Patents"
    entries: list[PatentEntry]
