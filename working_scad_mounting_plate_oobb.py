"""Catalogue adapter for the shared OOBB PCB holder."""
from components.oobb_holder_electronic_breakout.working import append_holder, add_adapter
from components.oobb_holder_electronic_breakout.layouts import adapter_positions as get_adapter_positions


def get_base(thing, **kwargs):
    append_holder(thing, **dict(kwargs, wire_adapter=True))
    if kwargs.get("prepare_print"):
        import scad_help
        pos = kwargs.pop("pos", [0, 0, 0])
        scad_help.prepare_base_for_print(thing, pos, **kwargs)
