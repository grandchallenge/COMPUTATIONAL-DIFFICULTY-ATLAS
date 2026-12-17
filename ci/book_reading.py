"""Shared book-level reading projection; chapter source and review records stay intact."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BOOK = json.loads((ROOT / "architecture/BOOK_READING_PATH.json").read_text(encoding="utf-8"))
assert [n for part in BOOK["parts"] for n in range(part["start"], part["end"]+1)] == list(range(1,24))
assert len(BOOK["bridges"]) == 22

def reading_chapter(source: str, n: int) -> str:
    # Remove the leading status and explicitly enumerated production notes only.
    # Preserve the source and fail if an allowlisted line drifts.
    lines = source.splitlines(keepends=True)
    assert lines[0].startswith(f"# C{n:02} ")
    status = [i for i,line in enumerate(lines[:6]) if line.startswith("**Status:**")]
    assert len(status)==1, n
    del lines[status[0]]
    for edit in BOOK["reader_projection_edits"].get(f"C{n:02}", []):
        matches=[i for i,line in enumerate(lines) if line.rstrip("\r\n")==edit["old"]]
        assert len(matches)==1,(n,edit["old"])
        i=matches[0]
        if edit["new"]:
            lines[i]=edit["new"]+"\n"
        else:
            del lines[i]
    return "".join(lines)

def part_for(n):
    return next(part for part in BOOK["parts"] if part["start"] <= n <= part["end"])


# A separate cumulative workshop shares one source with the print and web editions.
WORKSHOP = (ROOT / "architecture/TRANSFER_WORKSHOP.md").read_text(encoding="utf-8")
SOLUTIONS = (ROOT / "architecture/TRANSFER_SOLUTIONS.md").read_text(encoding="utf-8")
WORKSHOP_IDS = [f"W{i:02}" for i in range(1, 11)]

def part_workshop_ids(n):
    """Return the two investigations assigned to the part ending at chapter n."""
    for i, part in enumerate(BOOK["parts"]):
        if part["end"] == n:
            return WORKSHOP_IDS[2*i:2*i+2]
    return []
