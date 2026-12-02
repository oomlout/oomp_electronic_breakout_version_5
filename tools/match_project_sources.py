"""Match the version-five electronic project archive by upstream path and PCB bytes."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from board_catalogue import load_boards

REPO = "oomlout/oomp_electronic_project_version_5"
REF = "44ee412ee5f3708f166e2a58b3380410dedfe43d"
RAW = f"https://raw.githubusercontent.com/{REPO}/{REF}"


def github_file(url):
    parsed = urlsplit(url)
    parts = unquote(parsed.path).strip("/").split("/")
    if parsed.hostname == "raw.githubusercontent.com" and len(parts) > 3:
        return parts[0].lower(), parts[1].lower(), "/".join(parts[3:])
    if parsed.hostname == "github.com" and len(parts) > 4 and parts[2] in ("blob", "raw"):
        return parts[0].lower(), parts[1].lower(), "/".join(parts[4:])


def fetch(url):
    r = requests.get(url, timeout=45)
    r.raise_for_status()
    return r


def exists(url):
    r = requests.head(url, allow_redirects=True, timeout=30)
    if r.status_code == 404:
        return False
    r.raise_for_status()
    return True


def match():
    api = f"https://api.github.com/repos/{REPO}/git/trees/"
    entry = next(i for i in fetch(api+REF).json()["tree"] if i["path"]=="parts")
    folders = [i["path"] for i in fetch(entry["url"]).json()["tree"]]
    paths = {}
    compact = lambda s: re.sub("[^a-z0-9]", "", s.lower())
    for owner in ("adafruit", "sparkfun"):
        catalog = yaml.safe_load(fetch(f"{RAW}/project_data/{owner}/working.yaml").content)
        for project in catalog["projects"]:
            for v in project["versions"]:
                key = github_file(v.get("board_url",""))
                if not key:
                    continue
                suffix = "_"+v["board"]+"_"+v["version"]
                expected = compact("oomp_project_github_"+owner+"_"+project["github_repository"]+suffix)
                ids = [f for f in folders if compact(f)==expected]
                if len(ids)==1:
                    paths[key] = ids[0]
    boards, _ = load_boards(ROOT)
    def probe(board):
        s = board.pcb_input
        project = paths.get(github_file(s["url"])) if s else None
        if not project:
            return
        folder = f"{RAW}/parts/{project}"
        archived = requests.get(folder+"/data/source_eagle.brd", timeout=45)
        if archived.status_code == 404:
            return
        archived.raise_for_status()
        local = board.local(s).read_bytes()
        digest = sha256(local).hexdigest()
        if archived.content.replace(b"\r\n", b"\n") != local.replace(b"\r\n", b"\n"):
            return
        tree = f"https://github.com/{REPO}/tree/{REF}/parts/{project}"
        result = dict(project=tree, pcb_sha256=digest, comparison="Eagle XML, normalised line endings")
        for name, file in (("schematic", "data/kicad_file.kicad_sch"),
                           ("conversion_report", "data/oomp_design/conversion_report.json"),
                           ("validation", "data/oomp_design/validation.json"),
                           ("explorer", "board_explorer.html")):
            if exists(folder+"/"+file):
                result[name] = tree.replace("/tree/", "/blob/")+"/"+file
        pages = f"https://oomlout.github.io/oomp_electronic_project_version_5/parts/{project}/board_explorer.html"
        if "explorer" in result and exists(pages):
            result["hosted_explorer"] = pages
        return board.folder.name, result
    with ThreadPoolExecutor(max_workers=6) as workers:
        links = dict(item for item in workers.map(probe, boards.values()) if item)
    out = ROOT/"catalogue"/"electronic_project_links.json"
    out.write_text(json.dumps(links, indent=2, sort_keys=True)+"\n", encoding="utf-8")
    print(f"{len(links)} identical source boards")


if __name__ == "__main__":
    match()
