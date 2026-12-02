"""Extract two-dimensional PCB contours with the Python bundled with KiCad 10."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

import wx
import pcbnew as k

wx.DisableAsserts()  # Standalone pcbnew has no editor process or interactive dialogs.


def loops(poly):
    def chain(line):
        return [[round(k.ToMM(p.x), 4), round(-k.ToMM(p.y), 4)]
                for p in line.CPoints()]
    rings = []
    for i in range(poly.OutlineCount()):
        rings.append(chain(poly.COutline(i)))
        rings.extend(chain(poly.CHole(i, j)) for j in range(poly.HoleCount(i)))
    return rings


def board_outline(board, eagle):
    outline = k.SHAPE_POLY_SET()
    if board.GetBoardPolygonOutlines(outline, False) and outline.OutlineCount():
        return outline
    # Some Eagle designs route an interior slot with a tool-width Dimension wire.
    # Recover only exact straight cuts from the original drawing for the image.
    # The native PCB and dimension-layer artwork remain available for review.
    if not eagle:
        raise ValueError("Board has no closed Edge.Cuts outline")
    wires = {}
    for wire in ET.parse(eagle).findall(".//board/plain/wire"):
        width = k.FromMM(float(wire.get("width", "0")))
        if wire.get("layer") == "20" and width > 0 and not wire.get("curve"):
            ends = frozenset((k.FromMM(float(wire.get("x"+i))), -k.FromMM(float(wire.get("y"+i))))
                             for i in ("1", "2"))
            wires[ends] = width
    slots = k.SHAPE_POLY_SET()
    for drawing in list(board.GetDrawings()):
        if drawing.GetLayer() != k.Edge_Cuts or drawing.GetShape() != k.SHAPE_T_SEGMENT:
            continue
        a,b = drawing.GetStart(), drawing.GetEnd()
        width = wires.get(frozenset(((a.x,a.y),(b.x,b.y))))
        if width:
            drawing.SetWidth(width)
            drawing.TransformShapeToPolygon(slots, k.Edge_Cuts, 0, k.FromMM(0.01), k.ERROR_INSIDE)
            drawing.SetLayer(k.Cmts_User)
    outline = k.SHAPE_POLY_SET()
    if not slots.OutlineCount() or not board.GetBoardPolygonOutlines(outline, False) or not outline.OutlineCount():
        raise ValueError("Board perimeter requires manual review")
    outline.BooleanSubtract(slots)
    return outline


def extract(source, eagle=None):
    board = k.LoadBoard(str(source))
    if not board:
        raise ValueError(f"KiCad could not reopen {source}")
    outline = board_outline(board, eagle)
    holes = k.SHAPE_POLY_SET()
    for pad in board.GetPads():
        pad.TransformHoleToPolygon(holes, 0, k.FromMM(0.015))
    for track in board.GetTracks():
        if isinstance(track, k.PCB_VIA):
            track.GetEffectiveHoleShape().TransformToPolygon(holes, k.FromMM(0.015), k.ERROR_INSIDE)
    outline.BooleanSubtract(holes)
    result = {"board": loops(outline), "thickness": k.ToMM(board.GetDesignSettings().GetBoardThickness())}
    def layer(number):
        poly = k.SHAPE_POLY_SET()
        board.ConvertBrdLayerToPolygonalContours(number, poly)
        poly.BooleanIntersection(outline)
        return poly
    copper = layer(k.F_Cu)
    result["traces"] = loops(copper)
    copper.BooleanIntersection(layer(k.F_Mask))
    result["contacts"] = loops(copper)
    result["silk"] = loops(layer(k.F_SilkS))
    return result


if __name__ == "__main__":
    Path(sys.argv[2]).write_text(json.dumps(extract(Path(sys.argv[1]), sys.argv[3] if len(sys.argv)>3 else None)), encoding="utf-8")
