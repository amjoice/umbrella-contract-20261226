import os
from pathlib import Path

LINE = (
    "I flipped on purpose \u2014 you tilted me into the gust to read a text, "
    "and after a hundred drizzles my contract still only covers rain "
    "with the decency to fall downward."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
