"""Render the catalogued manufacturer STEP archives to small, shareable board images."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

from board_catalogue import assembly_image

ROOT = Path(__file__).resolve().parent


def render(key, record, blender):
    archive = ROOT/record["archive"]
    if hashlib.sha256(archive.read_bytes()).hexdigest() != record["sha256"]:
        raise ValueError(f"Source archive changed: {archive}")
    out = assembly_image(root=ROOT, record=record, key=key)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as tmp, zipfile.ZipFile(archive) as z:
        members = [n for n in z.namelist() if n.lower().endswith((".stp",".step")) and not n.startswith("__MACOSX/")]
        if len(members)!=1:
            raise ValueError(f"Expected one manufacturer model in {archive}")
        source = Path(tmp)/"supplier.step"
        source.write_bytes(z.read(members[0]))
        preview = Path(tmp)/"assembly.webp"
        axes = ",".join(map(str,record["axes"]))
        command = [blender, "-b", "-t", "4", "--python-exit-code", "1",
                   "-P", str(ROOT/"tools/board_step_view.py"), "--", str(source), str(preview), sys.executable, axes]
        subprocess.run(command, check=True, timeout=300)
        preview.replace(out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--blender", default=shutil.which("blender"))
    parser.add_argument("--model", action="append")
    args = parser.parse_args()
    if not args.blender:
        parser.error("Set --blender to the Blender executable")
    records = json.loads((ROOT/"catalogue/mechanical_models.json").read_text(encoding="utf-8"))
    for key in args.model or records:
        render(key, records[key], args.blender)
