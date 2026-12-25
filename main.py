import os
from pathlib import Path


ENTRY = (
    "It’s 3 PM. I’m the empty mug on your desk. Please refill me with coffee. "
    "You just blew on me. The air’s cool enough to sip now."
)


if __name__ == "__main__":
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
