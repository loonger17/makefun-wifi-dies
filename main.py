import os
from pathlib import Path


# The mock-news phrasing turns an ordinary mailman alert into a tiny crisis report.
ENTRY = "When Wi-Fi dies, I trust the dog's breaking news: the mailman is back, and tensions are rising."


def main():
    output_path = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    output_dir = Path(output_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    assert len(ENTRY) <= 240, "Entry must be at most 240 characters"
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
