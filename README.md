# Resume Generator

Generate a single-page PDF resume using ReportLab.

## Usage

```bash
uv sync --locked
uv run --locked python make_resume.py
```

Specify an alternative output path:

```bash
uv run --locked python make_resume.py output.pdf
```

The generator rejects resumes exceeding one page.

## Structure

- `make_resume.py` — document generation and layout
- `content.py` — resume content
- `styles.py` — typography and formatting