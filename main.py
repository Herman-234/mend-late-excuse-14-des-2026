# SPDX-License-Identifier: MIT
"""Write the winning one-line excuse to entry.txt (gate: 1-140 chars)."""
import os
from pathlib import Path

LINE = "I left at 8:02, then Maya hid my left shoe in the rice cooker and charged me three grapes to reveal it."
LIMIT = 140


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./output")


def main() -> None:
    assert "\n" not in LINE and LINE.strip(), "entry must be one non-empty line"
    assert 1 <= len(LINE) <= LIMIT, f"entry is {len(LINE)} chars, limit is {LIMIT}"
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    path = out / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")
    written = path.read_text(encoding="utf-8").strip()
    assert written == LINE and "\n" not in written
    assert 1 <= len(written) <= LIMIT
    print(f"{path}: {len(written)} chars (limit {LIMIT})")
    print(LINE)


if __name__ == "__main__":
    main()
