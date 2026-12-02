"""Recover unmapped layers in KiCad 10's Eagle PCB import using the source artwork."""
from collections import defaultdict
from decimal import Decimal
import re
import xml.etree.ElementTree as ET


def restore_layers(path, original):
    text = path.read_text(encoding="utf-8")
    token = '(layer "UNDEFINED")'
    before = text.count(token)
    if not before:
        return 0, 0
    drawing = r'^(\t+)\((?:(?:fp|gr)_(?:arc|line|circle|rect|poly|text)|dimension|property)\b.*?^\1\)$'
    text = re.sub(drawing, lambda m: m[0].replace(token, '(layer "Cmts.User")'),
                  text, flags=re.M | re.S)
    graphics = before - text.count(token)
    # Imported tRestrict/bRestrict rectangles otherwise reopen as invalid copper zones.
    # Identify all four original corners, including Eagle's inverted Y axis.
    rectangles = defaultdict(list)
    for rect in ET.parse(original).findall(".//board/plain/rectangle"):
        side = {"41": "F.Cu", "42": "B.Cu"}.get(rect.get("layer"))
        if side and rect.get("rot", "R0") == "R0":
            points = frozenset((Decimal(rect.get(x)), -Decimal(rect.get(y)))
                               for x in ("x1", "x2") for y in ("y1", "y2"))
            rectangles[points].append(side)

    def resolve_zone(match):
        zone = match[0]
        if token not in zone:
            return zone
        points = re.findall(r"\(xy ([-.\d]+) ([-.\d]+)\)", zone)
        sides = rectangles.get(frozenset((Decimal(x), Decimal(y)) for x,y in points), [])
        if len(points) != 4 or len(set(sides)) != 1:
            raise ValueError("Unmapped zone could not be identified in the original Eagle layout")
        side = sides.pop()
        keepout = "(keepout (tracks not_allowed) (vias not_allowed) (pads not_allowed) (copperpour not_allowed) (footprints allowed))"
        return zone.replace(token, f'(layer "{side}")\n\t\t{keepout}')

    text = re.sub(r'^\t\(zone\b.*?^\t\)$', resolve_zone, text, flags=re.M | re.S)
    if token in text:
        raise ValueError("Unmapped layer requires manual review")
    path.write_text(text, encoding="utf-8", newline="\n")
    return graphics, before - graphics
