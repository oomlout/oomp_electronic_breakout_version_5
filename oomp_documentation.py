"""Generate the breakout catalogue offline from board evidence and existing renders."""
import html
import json
import os
from pathlib import Path
import re
from urllib.parse import quote, urlsplit, unquote

from board_catalogue import load_boards, read_yaml

START = "<!-- oomp-documentation:start -->"
END = "<!-- oomp-documentation:end -->"


def text(value):
    return html.escape(str(value)).replace("|","&#124;").replace("[","&#91;").replace("]","&#93;")


def link(path, page):
    return quote(os.path.relpath(path, page.parent).replace("\\", "/"), safe="/.-_")


def write(path, content):
    if path.is_symlink():
        raise ValueError(f"Linked output: {path}")
    content = content.rstrip()+"\n"
    if not path.exists() or path.read_text(encoding="utf-8") != content:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8", newline="\n")


def managed(path, body, *, navigation=False):
    old = path.read_text(encoding="utf-8") if path.exists() else ""
    # Retire the former generated print gallery, retaining any handwritten notes.
    old = re.sub(r"<!-- oobb-presentation:start -->.*?<!-- oobb-presentation:end -->", "", old, flags=re.S)
    if navigation:
        # Pilot review tables live on the canonical board page; their relative
        # source-file links are rooted at that page, not at a taxonomy leaf.
        old = re.sub(r"<!-- mounting-review:start -->.*?<!-- mounting-review:end -->", "", old, flags=re.S)
    old = re.sub(r"<details>\s*<summary>Existing technical notes</summary>\s*</details>", "", old)
    block = START+"\n"+body.rstrip()+"\n"+END
    if START in old or END in old:
        if old.count(START)!=1 or old.count(END)!=1 or old.index(START)>old.index(END):
            raise ValueError(f"Malformed README markers: {path}")
        write(path, old[:old.index(START)]+block+old[old.index(END)+len(END):])
    else:
        write(path, block+"\n\n"+old)


def outline(board):
    size = board.data.get("board_size") or [board.data.get("breakout_pcb_width"), board.data.get("breakout_pcb_height")]
    if len(size) != 2 or not all(isinstance(v, (int, float)) and v > 0 for v in size):
        return None
    w, h = size
    scale = min(380/w, 220/h)
    left, top = 260-w*scale/2, 150-h*scale/2
    out = board.folder/"board"/"outline.svg"
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 320" role="img"><title>{text(board.title)} nominal envelope</title>',
           '<rect width="520" height="320" fill="#f3f4f0"/>',
           f'<rect x="{left:g}" y="{top:g}" width="{w*scale:g}" height="{h*scale:g}" fill="#24584d"/>']
    for hole in board.data.get("mounting_holes") or []:
        x, y = (hole["x_mm"], hole["y_mm"]) if isinstance(hole, dict) else hole
        px, py = 260+x*scale,150-y*scale
        svg.append(f'<path d="M {px-4:g} {py:g} h 8 M {px:g} {py-4:g} v 8" stroke="#f4e9bc" stroke-width="1.4"/>')
    svg.append(f'<text x="260" y="300" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#243f36">{w:g} × {h:g} mm · top view</text></svg>')
    write(out, "\n".join(svg))
    return out


def preview(owner):
    board = owner.folder/"board"
    if owner.model and owner.model["image"].is_file():
        title = owner.model["title"]
        return owner.model["image"], f"{title} · Blender view of the manufacturer's STEP model, with the header population supplied in that model."
    if (board/"board.webp").exists():
        return board/"board.webp", "Bare PCB · Blender render of the archived board outline, drills, front copper and silkscreen. Colours are illustrative."
    for filename in ("mechanical.jpg", "mechanical.png", "dimensions.webp", "pinmap.jpg"):
        image = owner.evidence/"reference"/filename
        if image.is_file():
            return image, "Manufacturer reference drawing for this board family."
    for path in (owner.folder/"working_svg.svg", owner.evidence/"working_svg.svg"):
        if path.is_file():
            return path, "Catalogue top view · board envelope and available pin-position evidence."
    drawing = outline(owner)
    if drawing is None:
        return None, "No board image or measured PCB envelope has been recorded."
    return drawing, "Nominal board envelope · crosses mark mounting centres recorded in the catalogue."


def source_links(owner, page):
    rows = []
    seen = set()
    primary = owner.pcb_input
    def add(label, s):
        url = s["url"]
        path = owner.local(s)
        if url in seen:
            return
        seen.add(url)
        url = quote(url, safe=":/?&=%#+~@,;-._")
        links = [f"[Upstream]({url})"]
        if path:
            links.append(f"[Archived file]({link(path,page)})")
        rows.append(f"| {text(label)} | "+" · ".join(links)+" |")
    if primary:
        add("PCB layout · "+owner.local(primary).name, primary)
        uri = urlsplit(primary["url"])
        if uri.hostname=="raw.githubusercontent.com":
            owner_name, repo, revision, _ = uri.path.strip("/").split("/",3)
            add("Hardware repository at the recorded revision", {"url":f"https://github.com/{owner_name}/{repo}/tree/{revision}"})
    for s in owner.sources:
        name = s["id"].removeprefix("research_").removeprefix("mounting_")
        kind = s.get("kind", "")
        if name.startswith("interface_") or name in ("chip_datasheet", "runtime"):
            continue
        suffix = Path(s.get("local_file") or unquote(urlsplit(s["url"]).path)).suffix.lower()
        if suffix in (".brd",".kicad_pcb") or kind in ("manufacturer_cad","community_cad") or name in ("cad","archive","cad_schematic","schematic"):
            if suffix in (".step",".stp") or "step" in name or "stp" in s["url"].lower() or "step" in s["url"].lower():
                label = "Mechanical CAD"
            elif "schematic" in name or suffix in (".sch",".kicad_sch"):
                label = "Schematic"
            else:
                label = "Hardware source"
            add(label+" · "+name.replace("_"," "),s)
        elif name in ("product","board_guide","retailer","supermini_board","pinout","drawing","mechanical","datasheet","variants","retail_listing","tenstar_store") or kind in ("manufacturer_product","manufacturer_repository","manufacturer_drawing","manufacturer_datasheet","manufacturer_schematic"):
            add(name.replace("_"," ").capitalize(),s)
    return rows


def local_asset_groups(board):
    mesh = {".stl", ".obj", ".3mf", ".amf", ".ply", ".dae", ".wrl", ".vrml", ".fbx", ".glb", ".gltf", ".blend"}
    purposes = {
        "board": "Editable PCB, import receipt and selected board views",
        "source": "Archived manufacturer files, measurements and research",
        "presentation": "Images and descriptions of this part",
        "review": "Review sheets and comparison drawings, including other boards where labelled",
        "legacy_navigation": "Distinct files preserved from the former navigation copies",
        "mounting_superseded": "Earlier mounting studies retained for reference",
    }
    groups = []
    loose = []
    for path in sorted(board.folder.iterdir()):
        if path.name.startswith(".") or path.name in ("README.md", "__pycache__"):
            continue
        if path.is_dir():
            count = sum(f.is_file() and f.suffix.lower() not in mesh for f in path.rglob("*"))
            if count:
                groups.append({"path": path, "count": count, "why": purposes.get(path.name, "Board-specific files")})
        elif path.suffix.lower() not in mesh:
            loose.append(path)
    return groups, loose


def part_body(board, owner, projects, root, view, asset_groups):
    page = board.folder/"README.md"
    picture, caption = view
    data = owner.data
    title = owner.title
    lines = [f"# {text(title)}",""]
    if data.get("description"):
        lines += [text(data["description"]),""]
    if picture:
        lines += [f"![{text(title)}]({link(picture,page)})",""]
    lines += [caption,""]
    if owner is not board:
        lines += [f"This catalogue ID shares a manufacturer order code with the [researched board record]({link(owner.folder,page)}/).",""]
    fields = [("Manufacturer", data.get("manufacturer","").replace("_"," ")),
              ("Order code", data.get("manufacturer_part_number") or data.get("part_number")),
              ("PCB envelope", f"{data['breakout_pcb_width']:g} × {data['breakout_pcb_height']:g} mm" if all(isinstance(data.get("breakout_pcb_"+d),(int,float)) for d in ("width","height")) else None),
              ("Mounting evidence", data.get("mounting_hole_status","").replace("_"," "))]
    lines += ["| Board detail | Value |","| --- | --- |"] + [f"| {k} | {text(v)} |" for k,v in fields if v]
    lines += ["","## Hardware sources",""]
    conversion = owner.folder/"board"/"source.json"
    if conversion.is_file() and conversion.with_name("board.kicad_pcb").is_file():
        record = json.loads(conversion.read_text(encoding="utf-8"))
        pcb = conversion.with_name("board.kicad_pcb")
        lines += [f"[Open the native KiCad PCB]({link(pcb,page)}) · [Source checksum and import record]({link(conversion,page)})",""]
        if record.get("graphics_moved_to_comments") or record.get("restored_restrict_rectangles"):
            lines += ["The import record lists the layer repairs applied to this layout.",""]
    else:
        if data.get("part_number") in ("qt_py_esp32_s3","xiao_esp32s3"):
            lines += ["The harvested CAD covers multiple revisions or variants. The exact carrier match remains open.",""]
        elif data.get("manufacturer") == "aliexpress":
            lines += ["The seller listing identifies this module. An upstream PCB layout or schematic for this exact board has yet to be verified.",""]
        else:
            lines += ["An editable KiCad layout for this record is still outstanding.",""]
    rows = source_links(owner,page)
    if owner.model:
        model = owner.model
        model_row = f"| Manufacturer STEP · {text(model['title'])} | [Upstream]({model['url']}) · [Compact source archive]({link(root/model['archive'],page)}) |"
        rows = [model_row] + [row for row in rows if model['url'] not in row]
    if rows:
        lines += ["| Source | Files |","| --- | --- |",*rows,""]
    if (owner.evidence/"mounting.yaml").is_file():
        lines += [f"[Revision evidence and research notes]({link(owner.evidence/'mounting.yaml',page)})",""]
    elif (owner.evidence/"definition.yaml").is_file():
        lines += [f"[Recorded sources and data gaps]({link(owner.evidence/'definition.yaml',page)})",""]
    project = projects.get(owner.folder.name)
    if project:
        links = [f"[Project files]({project['project']})"]
        for key,label in (("schematic","KiCad schematic"),("conversion_report","OOMP library conversion"),("validation","Validation report")):
            if project.get(key):
                links.append(f"[{label}]({project[key]})")
        if project.get("hosted_explorer") or project.get("explorer"):
            url = project.get("hosted_explorer") or project["explorer"]
            label = "Interactive board explorer" if project.get("hosted_explorer") else "Offline board explorer file"
            links.append(f"[{label}]({url})")
        lines += ["### Electronic project archive","", "The saved Eagle layout matches this board after line-ending normalization.",""," · ".join(links),""]
    groups, loose = asset_groups
    file_count = sum(group["count"] for group in groups) + len(loose)
    lines += ["## Local asset files", "", f"<details><summary>{file_count} files in this part</summary>", ""]
    if owner is not board:
        lines += [f"Shared hardware files are indexed on the [researched board page]({link(owner.folder/'README.md',page)}#local-asset-files).", ""]
    for group in groups:
        path = group["path"]
        lines.append(f"- [{text(path.name)}/]({link(path,page)}/) · {group['count']} files · {group['why']}")
    if loose:
        lines += ["", "Files at the top of this part folder", "",
                  " · ".join(f"[{text(p.name)}]({link(p,page)})" for p in loose)]
    lines += ["", "</details>", ""]
    footer = ["[Board catalogue](../../README.md)", "[Part record](working.yaml)"]
    if owner.evidence.is_dir():
        footer.append(f"[Hardware archive]({link(owner.evidence, page)}/)")
    lines.append(" · ".join(footer))
    return "\n".join(lines)


def generate(root):
    root = Path(root).resolve()
    boards, owners = load_boards(root)
    db = root/"catalogue/electronic_project_links.json"
    projects = json.loads(db.read_text(encoding="utf-8")) if db.exists() else {}
    views = {}
    file_counts = {}
    for key, board in boards.items():
        picture, caption = preview(owners[key])
        views[key] = {"file": picture.relative_to(root).as_posix() if picture else None, "caption": caption}
        groups, loose = local_asset_groups(board)
        file_counts[key] = len(loose) + sum(group["count"] for group in groups)
        managed(board.folder/"README.md", part_body(board, owners[key], projects, root, (picture, caption), (groups, loose)))
    write(root/"catalogue/board_previews.json", json.dumps({k:v for k,v in views.items() if v["file"]}, ensure_ascii=False, indent=2))
    from working_board_navigation import main as build_navigators
    build_navigators(root=root, boards=boards, owners=owners, projects=projects, views=views, file_counts=file_counts)
    page = root/"README.md"
    groups = {}
    for key, owner in owners.items():
        groups.setdefault(owner.folder.name, []).append(boards[key])
    lines = ["# OOMP electronic breakouts","",
             "Browse breakout boards by function. Each record gathers the manufacturer's hardware sources, a board view and the available editable CAD.","",
             "[Build the catalogue](README_GENERATOR.md) · [OOBB holder catalogue](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5) · [KiCad and explorer rollout](BOARD_WORKFLOW.md)",""]
    lines += ["[All boards](navigation/all/README.md) · [Adafruit](navigation/adafruit/README.md) · [SparkFun](navigation/sparkfun/README.md) · [Board asset coverage](navigation/assets/README.md)", ""]
    hero = next((b for b in boards.values() if b.data.get("manufacturer_part_number")=="1982" and (b.folder/"board/board.webp").exists()), None)
    if hero:
        lines += [f"[![{text(hero.title)}]({link(hero.folder/'board/board.webp',page)})]({link(hero.folder,page)}/)","",f"{text(hero.title)} · bare-board Blender render.",""]
    lines += [f"## Catalogue","","{} researched board groups and individual boards across {} catalogue records.".format(len(groups),len(boards)),""]
    category = None
    for key, entries in sorted(groups.items()):
        b = boards[key]
        kind = b.data.get("taxonomy_3","Board")
        if category != kind:
            lines += ["","### "+text(kind.replace("_"," ").title()),"","| Board | PCB view | Other catalogue IDs |","| --- | --- | --- |"]
            category = kind
        path, note = preview(b)
        aliases = [f"[{text(a.data.get('md5_6_alpha') or a.folder.name)}]({link(a.folder,page)}/)" for a in entries if a is not b]
        view = "Blender render" if "Blender" in note else "Board drawing"
        image_link = f"[{view}]({link(path,page)})" if path else "No view recorded"
        lines.append(f"| [{text(b.title)}]({link(b.folder,page)}/) | {image_link} | {', '.join(aliases) or '—'} |")
    managed(page,"\n".join(lines))
    for nav_page in (root/"navigation_oobb").rglob("README.md"):
        original = nav_page.read_text(encoding="utf-8")
        identity = re.search(r"<!-- oomp-board-id: ([^<>\r\n]+) -->", original)
        if identity and identity.group(1) in boards:
            board = boards[identity.group(1)]
            owner = owners[board.folder.name]
            image_path = views[board.folder.name]["file"]
            caption = text(owner.title)
            body = [f"# {caption}", ""]
            if image_path:
                body += [f"[![{caption}]({link(root/image_path, nav_page)})]({link(board.folder, nav_page)}/)", ""]
            body.append(f"[Board sources and editable CAD]({link(board.folder, nav_page)}/)")
            managed(nav_page, "\n".join(body), navigation=True)
    return {"parts":len(boards),"board_groups":len(groups),"project_links":len(projects)}


if __name__ == "__main__":
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--project", type=Path, default=Path.cwd())
    print(generate(parser.parse_args().project))
