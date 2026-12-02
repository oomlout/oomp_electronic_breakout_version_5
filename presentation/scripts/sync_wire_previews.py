"""Refresh the wire-holder preview in each owning part folder."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]


def main(**kwargs):
    parts = Path(kwargs.get("parts", ROOT / "parts"))
    count = 0
    for record in sorted(parts.glob("*/working_oobb.yaml")):
        image = record.parent / "presentation/images/working_oobb.png"
        if image.is_file():
            shutil.copyfile(image, record.parent / image.name)
            count += 1
    print(f"Updated {count} wire-holder previews.")


if __name__ == "__main__":
    main()
