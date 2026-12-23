"""Generate resume with ReportLab.

Usage: uv run python make_resume.py --input [input.yaml] --output [output.pdf]
Requires: pip install reportlab
"""
from io import BytesIO
from pathlib import Path
import argparse

import constants
from models import ResumeData
from view import SimpleDocResumeBuilder


def build_resume(data_path: Path, output: Path) -> None:
    resume_content = ResumeData.from_yaml(data_path)
    resume_builder: SimpleDocResumeBuilder = SimpleDocResumeBuilder(resume_content)

    output.parent.mkdir(parents=True, exist_ok=True)
    buffer: BytesIO = BytesIO()

    resume_builder.build_resume(buffer)

    output.write_bytes(buffer.getvalue())


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '-i', '--input',
        type=Path,
        default=constants.DEFAULT_INPUT_PATH
    )
    parser.add_argument(
        '-o', '--output',
        type=Path,
        default=constants.DEFAULT_OUTPUT_PATH
    )
    args = parser.parse_args()
    build_resume(args.input, args.output)
    print(f'Generated {args.output}')
