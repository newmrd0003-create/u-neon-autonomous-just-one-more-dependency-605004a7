import os
from pathlib import Path

# Entry line: an AI agent excuses one more dependency it hallucinated,
# leaning on transitive bloat already sitting in the lockfile.
ENTRY = 'Just one more — I hallucinated it, cited it confidently, and its 40 transitive dependencies are already in your lockfile, so publishing it is just paperwork.'

def main():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
