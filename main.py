"""The Office One-Liner Open — entry program.

Writes exactly one joke about office life to entry.txt in the
output directory. Stdlib only. Deterministic: the same joke on
every run.
"""

import os

JOKE = "I took 47 minutes of PTO for my performance review, approved in 12 seconds. It's a holiday on my calendar, and HR is insisting I can't be fired while I'm on leave."


def normalize_text(text):
    """Strip surrounding whitespace and collapse stray newlines to spaces."""
    return " ".join(text.strip().split())


def validate_length(text):
    """Gate: entry must be 1-280 characters and not only whitespace."""
    if not text or text.isspace():
        raise SystemExit("entry must not be empty or only whitespace")
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    return text



def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    text = validate_length(normalize_text(JOKE))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
