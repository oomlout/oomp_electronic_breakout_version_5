"""Publish offline Markdown navigators and the evidence behind each board's assets."""
from pathlib import Path
import json

from board_catalogue import product_key, read_yaml
from oomp_documentation import link, managed, text


def file_link(**kwargs):
    page = kwargs["page"]
    path = kwargs["path"]
    label = kwargs["label"]
    return f"[{text(label)}]({link(path, page)})"


def board_label(**kwargs):
    board = kwargs["board"]
    page = kwargs["page"]
    return file_link(path=board.folder / "README.md", label=board.title, page=page)



def discover_assets(**kwargs):
    board = kwargs["board"]
    owner = kwargs["owner"]
    view = kwargs["view"]
    project = kwargs.get("project") or {}
    page = kwargs["page"]
    root = kwargs["root"]
    picture, caption = view
    def asset(path, label):
        return file_link(path=path, label=label, page=page)

    if picture is None:
        illustration = "No view recorded"
    elif "STEP model" in caption:
        illustration = "Assembly render"
    elif "Blender" in caption:
        illustration = "Bare PCB render"
    elif picture.name == "outline.svg":
        illustration = "Nominal outline"
    elif picture.name == "working_svg.svg":
        illustration = "Pin diagram"
    else:
        illustration = "Manufacturer drawing"

    pcb_folder = owner.folder / "board"
    pcb = pcb_folder / "board.kicad_pcb"
    receipt = pcb_folder / "source.json"
    reasons = []
    layout = "No verified PCB file"
    if pcb.is_file():
        layout = asset(pcb, "KiCad PCB")
        if receipt.is_file():
            record = json.loads(receipt.read_text(encoding="utf-8"))
            reasons.append(asset(receipt, record["format"] + " source"))
    elif owner.pcb_input:
        layout = asset(owner.local(owner.pcb_input), "Original layout")
        reasons.append("The original PCB is archived. Its standardized KiCad output is pending.")
    elif owner.data.get("part_number") in ("qt_py_esp32_s3", "xiao_esp32s3"):
        reasons.append("The carrier revision is unresolved.")
    elif owner.data.get("manufacturer") == "aliexpress":
        reasons.append("The seller identifies the module. An exact PCB layout is unverified.")
    else:
        reasons.append("The collected evidence has no verified native or importable PCB for this record.")

    schematics = []
    upstream_schematic = None
    datasheet = None
    for source in owner.sources:
        path = owner.local(source)
        kind = (source.get("id", "") + " " + source.get("kind", "")).lower()
        if path and "datasheet" in kind and datasheet is None:
            datasheet = path
        if "schematic" in kind and source.get("url") and upstream_schematic is None:
            upstream_schematic = source["url"]
        if not path:
            continue
        suffix = path.suffix.lower()
        if suffix in (".sch", ".kicad_sch") or (
            suffix == ".pdf" and ("schematic" in (source.get("id", "") + source.get("kind", "") + path.stem).lower()
                                  or path.stem.lower().startswith("sch_"))
        ):
            if path not in schematics:
                schematics.append(path)
    schematic = "No identified schematic"
    if schematics:
        path = schematics[0]
        schematic = asset(path, {".sch": "Eagle", ".pdf": "Drawing", ".kicad_sch": "KiCad"}[path.suffix.lower()])
    elif upstream_schematic:
        schematic = f"[Supplier schematic]({upstream_schematic})"
    if project.get("schematic"):
        archive = f"[Archived KiCad]({project['schematic']})"
        schematic = schematic + " · " + archive if schematics or upstream_schematic else archive

    mechanical = "No identified STEP"
    if owner.model:
        model_path = root / owner.model["archive"]
        if model_path.is_file():
            mechanical = asset(model_path, "Supplier STEP archive")
    else:
        for source in owner.sources:
            path = owner.local(source)
            if path and (path.name.lower().endswith((".step",".stp",".step.gz",".stp.gz")) or
                         (path.suffix.lower() == ".zip" and "step" in path.stem.lower())):
                mechanical = asset(path, "Supplier STEP")
                break
    pattern = board.data.get("mounting_holes")
    ready = board.data.get("mounting_geometry_ready")
    status = board.data.get("mounting_hole_status") or "unrecorded"
    details = board.data.get("oobb_details") or []
    if isinstance(details, dict):
        details = [details]
    legacy = any(d.get("mounting_holes") for d in details if isinstance(d, dict))
    mounting = "No screw pattern"
    if ready is False:
        mounting = "Geometry under review"
    elif pattern or legacy:
        mounting = asset(board.folder/"working.yaml", "Recorded screw pattern")
    if status == "no_holes":
        mounting = "Confirmed hole-free"
    holder_manifest = board.folder / "mounting_variants.json"
    if holder_manifest.is_file():
        entries = json.loads(holder_manifest.read_bytes()).get("variants", [])
        cad_count = sum((board.folder / entry["source"]).is_file() for entry in entries)
        if cad_count:
            mounting += " · " + asset(holder_manifest, f"{cad_count} CAD layouts")
    if (board.evidence/"mounting.yaml").is_file():
        mounting += " · " + asset(board.evidence/"mounting.yaml", "Evidence")

    archive = []
    for field, label in (("conversion_report", "Library report"), ("validation", "Validation")):
        if project.get(field):
            archive.append(f"[{label}]({project[field]})")
    explorer = project.get("hosted_explorer") or project.get("explorer")
    if explorer:
        archive.append(f"[Explorer]({explorer})")
    if project:
        reasons.append("Matched archived Eagle layout.")
    if owner is not board:
        reasons.append("Shares a manufacturer order code with the " + asset(owner.folder/"README.md", "researched record") + ".")
    if picture is None:
        reasons.append(caption)
    if illustration == "Nominal outline":
        reasons.append("Only the nominal envelope was available for the image.")
    references = [f"[Hardware sources]({link(owner.folder/'README.md', page)}#hardware-sources)"]
    if owner.evidence.is_dir():
        references.append(asset(owner.evidence, "Archive"))
    if datasheet:
        references.append(asset(datasheet, "Datasheet"))
    for filename, label in (("working_coordinate_diagram.pdf", "Coordinate sheet"),
                            ("working_svg.svg", "Pin diagram")):
        path = next((base/filename for base in (board.folder, owner.folder, owner.evidence)
                     if (base/filename).is_file()), None)
        if path and path != picture:
            references.append(asset(path, label))
    evidence = " · ".join(references)
    if illustration == "Assembly render":
        reasons.append("Supplier STEP supplies the assembly view.")
    elif illustration == "Bare PCB render":
        reasons.append("The board view uses the layout layers.")
    if not reasons:
        reasons.append("Availability follows the archived evidence for this board.")
    image = asset(picture, illustration) if picture else illustration
    return [image, evidence, layout, schematic, mechanical, mounting,
            " · ".join(archive) or "No matched project assets", " ".join(reasons)]


def write_taxonomy(**kwargs):
    folder = Path(kwargs.get("folder", "parts"))
    destination = Path(kwargs["destination"])
    fields = kwargs["fields"]
    svg = kwargs.get("svg", False)
    groups = {}
    for record in sorted(folder.glob("*/working.yaml")):
        part = read_yaml(record)
        if not isinstance(part.get("kwargs"), dict):
            continue
        segments = []
        for field in fields:
            value = part["kwargs"].get(field, "default")
            if field == "oobb_name" or (value == "default" and not svg):
                value = part.get(field, "default")
            if not svg and value in ("default", ""):
                continue
            if isinstance(value, list):
                value = "_".join(map(str, value))
            segment = str(value) if not svg and field.startswith("taxonomy_") else f"{field}_{value}"
            segments.append(segment.replace(".", "d"))
        page = destination.joinpath(*segments, "README.md")
        title = part.get("name_readable") or part.get("name_proper") or record.parent.name
        item = file_link(path=record.parent/"README.md", page=page, label=title)
        groups.setdefault(page, []).append("- " + item)
    for page, rows in groups.items():
        managed(page, "# Board records\n\n" + "\n".join(rows), navigation=True)


def main(**kwargs):
    root = Path(kwargs["root"])
    boards = kwargs["boards"]
    owners = kwargs["owners"]
    views = kwargs["views"]
    projects = kwargs["projects"]
    file_counts = kwargs["file_counts"]
    navigation = root / "navigation"
    pages = []
    pages.append({"slug": "all", "title": "All boards", "manufacturer": None})
    pages.append({"slug": "adafruit", "title": "Adafruit boards", "manufacturer": "adafruit"})
    pages.append({"slug": "sparkfun", "title": "SparkFun boards", "manufacturer": "sparkfun"})

    targets = [(s["title"], navigation/s["slug"]/"README.md") for s in pages]
    inventory = navigation/"assets"/"README.md"
    targets.append(("Asset coverage", inventory))
    targets.append(("Catalogue", root/"README.md"))
    def menu(page):
        return " · ".join(file_link(path=target, page=page, label=label) for label, target in targets if target != page)

    ordered = sorted(boards.values(), key=lambda b: (owners[b.folder.name].title.casefold(), b.folder.name))
    for spec in pages:
        page = navigation/spec["slug"]/"README.md"
        rows = []
        for board in ordered:
            key = board.folder.name
            owner = owners[key]
            maker = product_key(owner.data)[0]
            if spec["manufacturer"] and maker != spec["manufacturer"]:
                continue
            image_path = views[key]["file"]
            title = board_label(board=board, page=page)
            thumbnail = "No view recorded"
            if image_path:
                picture = root / image_path
                thumbnail = f'[<img src="{link(picture, page)}" width="100" alt="">]({link(board.folder/"README.md", page)})'
            code = owner.data.get("manufacturer_part_number") or owner.data.get("part_number") or "—"
            rows.append(f"| {thumbnail} | {title} | {text(maker.replace('_', ' '))} | {text(code)} |")
        lines = [f"# {spec['title']}", "", f"{len(rows)} board records. {menu(page)}", "",
                 "| Board view | Board | Manufacturer | Order code |", "| --- | --- | --- | --- |", *rows]
        managed(page, "\n".join(lines))

    lines = ["# Board asset coverage", "", f"{len(boards)} board records. {menu(inventory)}", "",
             "The PCB and schematic columns distinguish editable designs, drawings and links to the electronic project archive. A missing entry means the catalogue has no identified file of that kind. Legacy IDs may share the same reviewed hardware revision.", "",
             "| Board | Board view | Sources and drawings | PCB layout | Schematic | Mechanical CAD | Mounting and holders | Migration and explorer | Why |",
             "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for board in ordered:
        key = board.folder.name
        owner = owners[key]
        image_path = views[key]["file"]
        view = (root / image_path if image_path else None, views[key]["caption"])
        values = discover_assets(board=board, owner=owner, view=view, page=inventory, root=root,
                                 project=projects.get(owner.folder.name))
        name = board_label(board=board, page=inventory)
        detail = link(board.folder/"README.md", inventory) + "#local-asset-files"
        name += f" · [{file_counts[key]} files]({detail})"
        lines.append("| " + " | ".join([name, *values]) + " |")
    managed(inventory, "\n".join(lines))
