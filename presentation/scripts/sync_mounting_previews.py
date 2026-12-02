"""Refresh the full-wrap preview images in their owning part folders."""
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[2]


def main(**kwargs):
    parts = Path(kwargs.get("parts", ROOT / "parts"))
    stems = kwargs.get("stems", ("3dpr", "working_oobb"))
    count = 0
    for record in sorted(parts.glob("*/mounting_variants.json")):
        for stem in stems:
            image = record.parent / "presentation/images" / (stem + ".png")
            if image.is_file():
                shutil.copyfile(image, record.parent / image.name)
                count += 1
    print(f"Updated {count} part previews.")


if __name__ == "__main__":
    main()
