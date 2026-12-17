"""Emit the self-incriminating bug-report subject line for the comedy jam."""

from pathlib import Path

THUMB_OVER_LENS_COMPLAINT = (
    "BUG: Camera keeps photographing my thumb "
    "whenever I hold it over the lens"
)


def deliver_subject_line(destination: Path) -> int:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(THUMB_OVER_LENS_COMPLAINT, encoding="utf-8")
    return len(THUMB_OVER_LENS_COMPLAINT)


if __name__ == "__main__":
    written = deliver_subject_line(Path("/output/entry.txt"))
    assert 1 <= written <= 200, written
