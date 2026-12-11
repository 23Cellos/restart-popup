import os
from pathlib import Path

LINE = (
    "Restart Required to Install Updates: your grant application closes in 9 minutes, "
    "your cursor is blinking after 'therefore,' and I'll need 4 of those minutes."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
