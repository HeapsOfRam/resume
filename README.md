# Resume Generator

Generate a single-page PDF resume using ReportLab.

## Usage

```bash
uv sync --locked
uv run --locked python src/make_resume.py
```

Optionally, specify an alternative input/output path:

```bash
uv run --locked python src/make_resume.py --input input.yaml --output output.pdf
```

The generator rejects resumes exceeding one page.

## Structure

- `content/` -- the data used to build the resume from
  - `resume.yaml` -- my resume data
- `src/` -- application logic
  - `constants.py` -- constants used across the application
  - `make_resume.py` -- main entrypoint
  - `styles.py` -- typography and formatting
  - `models/` -- the data models describing the structure of the resume content
  - `view/` -- the rendering abstractions to produce the final output
- `target/` -- the resulting output
  - `ryan_march_resume.pdf` -- my current resume built off my resume data
