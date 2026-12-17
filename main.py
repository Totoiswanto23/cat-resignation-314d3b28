"""The cat's one-line resignation letter (<=25 words, formal tone)."""
"""The cat's one-line resignation letter (<=25 words, one line)."""
import os
from pathlib import Path

ENTRY = "Dear Management, I resign effective now: the bowl is perpetually half-empty, the litter box is not my department, and 6 a.m. was never agreed."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
