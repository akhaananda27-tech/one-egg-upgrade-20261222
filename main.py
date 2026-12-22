import os
from pathlib import Path


def main():
    base = Path(__file__).resolve().parent
    line = (base / "line.txt").read_text(encoding="utf-8").strip()
    assert line and "\n" not in line and len(line) < 180
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir)
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
