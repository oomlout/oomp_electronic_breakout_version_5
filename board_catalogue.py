"""Resolve a board's sources once for both CAD generation and the catalogue pages."""
from collections import defaultdict
from dataclasses import dataclass
import json
from pathlib import Path
from urllib.parse import urlsplit

import yaml


def read_yaml(path):
    return yaml.load(path.read_bytes(), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


@dataclass
class Board:
    folder: Path
    data: dict
    evidence: Path
    review: dict
    sources: list
    model: dict | None = None

    @property
    def title(self):
        if self.data.get("name_readable"):
            return self.data["name_readable"]
        return self.data.get("name_proper", self.folder.name).removeprefix("Electronic Breakout ")

    @property
    def pcb_input(self):
        # Two product families have unresolved carrier/SKU conflicts in their reviews.
        # Their sources remain accessible, but cannot identify the exact physical board.
        if self.data.get("part_number") in ("qt_py_esp32_s3", "xiao_esp32s3"):
            return None
        candidates = []
        for src in self.sources:
            path = self.local(src)
            if not path or path.suffix.lower() not in (".brd", ".kicad_pcb"):
                continue
            if path.suffix.lower() == ".brd" and b"<eagle" not in path.read_bytes()[:2048]:
                continue
            key = src.get("id", "")
            approved = self.review.get("status") in ("verified", "no_holes")
            primary = approved and key == "mounting_" + str(self.review.get("geometry_source_id"))
            if primary or (approved and key.startswith("mounting_cad")) or key == "cad" or (key == "research_cad" and self.data.get("part_number") == "163"):
                candidates.append((0 if primary else 1, src))
        return min(candidates, key=lambda item: item[0])[1] if candidates else None

    def local(self, source):
        name = source.get("local_file")
        if not name:
            return None
        path = (self.evidence / name).resolve()
        if not path.is_relative_to(self.evidence.resolve()):
            return None
        if path.suffix.lower() in (".step",".stp"):
            compressed = path.with_suffix(path.suffix+".gz")
            if compressed.is_file():
                path = compressed
        return path if path.is_file() else None


def product_key(data):
    maker = str(data.get("manufacturer", "")).lower()
    part = str(data.get("part_number", "")).lower().replace("_","-")
    # These older taxonomy records split the manufacturer and order code differently.
    if maker == "sparkfun_dev" and part == "18288":
        return "sparkfun", "dev-18288"
    if maker == "hstx_adafruit" and part == "6000":
        return "adafruit", "6000"
    return maker, part


def assembly_image(**kwargs):
    root = Path(kwargs["root"]).resolve()
    record = kwargs["record"]
    key = kwargs["key"]
    archive = (root / record["archive"]).resolve()
    relative = archive.relative_to(root / "parts")
    if len(relative.parts) < 2 or not key or Path(key).name != key:
        raise ValueError(f"Invalid part archive or model key for {key}")
    destination = (root / "parts" / relative.parts[0] / "board" / f"assembly_{key}.webp").resolve()
    if not destination.is_relative_to(root / "parts" / relative.parts[0]):
        raise ValueError(f"Assembly image escapes the part folder for {key}")
    return destination


def load_boards(root):
    root = Path(root).resolve()
    boards = {}
    researched = defaultdict(list)
    model_file = root/"catalogue/mechanical_models.json"
    models = json.loads(model_file.read_text(encoding="utf-8")) if model_file.is_file() else {}
    by_code = {(m["manufacturer"], code): dict(m, image=assembly_image(root=root, record=m, key=key))
               for key,m in models.items() for code in m["order_codes"]}
    for meta in sorted((root/"parts").glob("*/working.yaml")):
        data = read_yaml(meta)
        if data.get("taxonomy_2") != "breakout":
            continue
        folder = meta.parent
        evidence = folder/"source"
        review_path = evidence/"mounting.yaml"
        review = read_yaml(review_path) if review_path.exists() else {}
        sources = list(data.get("sources", []))
        sources.extend(dict(s, id="research_"+s["id"]) for s in review.get("sources", []))
        if data.get("webpage_aliexpress"):
            sources.append(dict(id="retailer", url=data["webpage_aliexpress"]))
        sources = [s for s in sources if urlsplit(s.get("url") or "").scheme in ("http", "https")]
        board = Board(folder, data, evidence, review, sources, by_code.get((data.get("manufacturer"), data.get("part_number"))))
        boards[folder.name] = board
        if data.get("sources"):
            researched[product_key(data)].append(board)
    owners = {}
    for board in boards.values():
        key = product_key(board.data)
        candidates = researched[key]
        owners[board.folder.name] = (candidates[0] if key[1] and len(candidates) == 1
                                     and not board.data.get("sources") else board)
    return boards, owners
