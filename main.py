import os
from pathlib import Path

ENTRY = 'Two stars. She turns me to the light for photos, then back to my dark corner. I am not decor; I am a hostage with excellent posture.'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
