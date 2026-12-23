from pathlib import Path
from typing import Final

_DEFAULT_INPUT_FILE: Final[str] = "content/resume.yaml"
_DEFAULT_OUTPUT_FILE: Final[str] = "target/ryan_march_resume.pdf"

DEFAULT_INPUT_PATH: Final[Path] = Path(_DEFAULT_INPUT_FILE)
DEFAULT_OUTPUT_PATH: Final[Path] = Path(_DEFAULT_OUTPUT_FILE)
