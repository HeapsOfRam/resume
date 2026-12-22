from pathlib import Path
from pydantic import BaseModel, ConfigDict
from typing import Self
import yaml

class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", populate_by_name=True, use_attribute_docstrings=True)

    @classmethod
    def from_yaml(cls, path: Path |  str) -> Self:
        if isinstance(path, str):
            path = Path(path)

        with path.open() as f:
            data = yaml.safe_load(f)

        return cls.model_validate(data)

