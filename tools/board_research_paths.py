"""Resolve a research capture key to its owning part or a shared catalogue index."""
import json
from pathlib import Path


def locations(**kwargs):
    root = Path(kwargs["root"])
    index = root / "research/microcontrollers/locations.json"
    return json.loads(index.read_text(encoding="utf-8"))


def capture_path(**kwargs):
    root = Path(kwargs["root"]).resolve()
    relative = Path(kwargs["relative"])
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError(f"Expected a relative research key, got {relative}")
    mapping = locations(root=root)
    for key in (relative, *relative.parents):
        if key.as_posix() in mapping:
            destination = (root / mapping[key.as_posix()] / relative.relative_to(key)).resolve()
            if not destination.is_relative_to(root / "parts"):
                raise ValueError(f"Research capture escapes parts: {destination}")
            return destination
    raise ValueError(f"Assign {relative} to its part in research/microcontrollers/locations.json")
