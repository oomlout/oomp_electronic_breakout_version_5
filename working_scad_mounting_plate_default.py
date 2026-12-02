"""Catalogue adapter for the shared OOBB PCB holder."""
from components.oobb_holder_electronic_breakout.working import append_holder, add_mounting_hole
from components.oobb_holder_electronic_breakout.layouts import dimensions as get_plate_dimensions


def get_base(thing, **kwargs):
    append_holder(thing, **dict(kwargs, wire_adapter=False))
    if kwargs.get("prepare_print"):
        import scad_help
        pos = kwargs.pop("pos", [0, 0, 0])
        scad_help.prepare_base_for_print(thing, pos, **kwargs)
