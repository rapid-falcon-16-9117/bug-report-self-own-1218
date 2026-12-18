import os
from pathlib import Path

LINE = "[P1] App deleted my unsaved draft the second time I clicked 'Delete unsaved draft' to check it meant it"

def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
