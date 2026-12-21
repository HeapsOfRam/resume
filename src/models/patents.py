from typing import Literal

from .base import StrictModel


class PatentFiling(StrictModel):
    number: int
    link: str

    def produce_filing(self) -> str:
        return f"<link href=\"{self.link}\" color=\"#245580\">{self.number}</link>"


class PatentContinuation(StrictModel):
    status: Literal["pending"] = "pending"


class PatentEntry(StrictModel):
    title: str
    role: Literal["Co-inventor"] = "Co-inventor"
    filings: list[PatentFiling]
    continuation: PatentContinuation | None = None

    def produce_entry(self) -> str:
        return ", ".join([filing.produce_filing() for filing in self.filings])


class ResumePatents(StrictModel):
    title: str = "U.S. Patents"
    entries: list[PatentEntry]

    def produce_filings(self) -> list[str]:
        return [
            entry.produce_entry() for entry in self.entries
        ]
