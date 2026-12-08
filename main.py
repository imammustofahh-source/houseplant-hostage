"""Write the houseplant review entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Two stars. She turns me to the light for photos, then back to my "
    "dark corner. I am not decor; I am a hostage with excellent posture."
)


def output_dir():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main():
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
