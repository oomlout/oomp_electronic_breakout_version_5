"""Build native PCB layouts and optional bare-board Blender images from archived source."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from board_catalogue import load_boards
from tools.eagle_import_layers import restore_layers

ROOT = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run(command, env):
    result = subprocess.run([str(c) for c in command], env=env, capture_output=True,
                            encoding="utf-8", errors="replace", timeout=240)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout)[-1600:].strip())
    return result.stdout.strip()


def build(board, cli, version, python, blender, env, render):
    source = board.pcb_input
    original = board.local(source)
    checksum = sha(original)
    if source.get("sha256") and source["sha256"] != checksum:
        raise ValueError(f"Archived source checksum changed: {original}")
    out = board.folder/"board"
    out.mkdir(exist_ok=True)
    pcb, manifest = out/"board.kicad_pcb", out/"source.json"
    image = out/"board.webp"
    record = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else {}
    pending = out/"source.pending.json"
    if pending.exists() and pcb.exists():
        recovery = json.loads(pending.read_text(encoding="utf-8"))
        if sha(pcb) == recovery.get("pcb_sha256"):
            pending.replace(manifest)
            record = recovery
    if pcb.exists() and sha(pcb) != record.get("pcb_sha256"):
        raise ValueError(f"Locally edited or untracked PCB: {pcb}")
    with tempfile.TemporaryDirectory(dir=out) as directory:
        tmp = Path(directory)
        if not pcb.exists() or record.get("sha256") != checksum or record.get("url") != source["url"]:
            candidate = tmp/"board.kicad_pcb"
            converted = original.suffix.lower() == ".brd"
            count = keepouts = 0
            if converted:
                run([cli, "pcb", "import", "--format", "eagle", "-o", candidate, original], env)
                count, keepouts = restore_layers(candidate, original)
            else:
                shutil.copyfile(original, candidate)
            run([cli, "pcb", "export", "pos", "-o", tmp/"positions.pos", candidate], env)
            record = dict(source=original.relative_to(ROOT).as_posix(), url=source["url"],
                          sha256=checksum, format="Eagle XML" if converted else "KiCad",
                          kicad_version=version, pcb_sha256=sha(candidate),
                          graphics_moved_to_comments=count, restored_restrict_rectangles=keepouts, scope="PCB layout only")
            # Publish the manifest last, allowing readers to cross-check the PCB hash.
            staged = tmp/"source.json"
            staged.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
            staged.replace(pending)
            image.unlink(missing_ok=True)
            candidate.replace(pcb)
            pending.replace(manifest)
        if render:
            layers = tmp/"layers.json"
            run([python, ROOT/"tools/board_layers.py", pcb, layers] +
                ([original] if original.suffix.lower()==".brd" else []), env)
            preview = tmp/"board.webp"
            run([blender, "-b", "-t", "4", "--python-exit-code", "1",
                 "-P", ROOT/"tools/board_blender.py", "--", layers, preview], env)
            if not preview.is_file():
                raise RuntimeError("Blender finished without writing the board preview")
            preview.replace(image)
    return board.folder.name


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--part", action="append", help="Exact catalogue folder ID")
    parser.add_argument("--render", action="store_true", help="Regenerate the Blender WebP")
    parser.add_argument("--kicad-cli", default=shutil.which("kicad-cli") or
                        next(iter(sorted(Path("C:/Program Files/KiCad").glob("*/bin/kicad-cli.exe"), reverse=True)), None))
    parser.add_argument("--kicad-python", help="Python with KiCad pcbnew and wx")
    parser.add_argument("--blender", default=shutil.which("blender"))
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    boards, owners = load_boards(ROOT)
    if args.part and set(args.part)-boards.keys():
        parser.error("Unknown board ID: "+", ".join(sorted(set(args.part)-boards.keys())))
    if not args.kicad_cli or (args.render and not args.blender):
        parser.error("Set --kicad-cli and, for rendering, --blender")
    cli = Path(args.kicad_cli)
    python = args.kicad_python or (cli.with_name("python.exe") if os.name=="nt" else sys.executable)
    env = os.environ.copy()
    env.pop("PYTHONPATH", None)
    # Batch imports and renders can run while the desktop KiCad profile is in use.
    with tempfile.TemporaryDirectory() as config_dir:
        env.setdefault("KICAD_CONFIG_HOME", config_dir)
        version = run([cli, "version"], env)
        selected = {owners[key].folder.name: owners[key] for key in (args.part or boards)}
        failures = []
        def process(board):
            try:
                if not board.pcb_input:
                    return
                build(board, cli, version, python, args.blender, env, args.render)
                print("Built", board.folder.name, flush=True)
            except Exception as exc:
                failures.append(board.folder.name)
                print("Failed", board.folder.name, exc, file=sys.stderr, flush=True)
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            list(pool.map(process, selected.values()))
        return bool(failures)


if __name__ == "__main__":
    sys.exit(main())
