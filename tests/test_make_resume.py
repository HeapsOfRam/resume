from pathlib import Path

from make_resume import build_resume


def test_build_resume(tmp_path: Path) -> None:
    """Verify that a resume can be generated successfully."""
    output = tmp_path / "resume.pdf"

    build_resume(Path("content/resume.yaml"), output)

    assert output.is_file()
    assert output.read_bytes().startswith(b"%PDF-")
