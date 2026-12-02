"""Shared populate/CAD scheduling and export metadata for mounting plates."""
import json
from pathlib import Path

from mounting_layouts import LABELS, plan

from components.oobb_holder_electronic_breakout.variants import FAMILIES, GEOMETRY_KEYS, details_for


def apply_variants(records):
    for record in records:
        record['oobb_details'] = details_for(record)
    return records


def manifest_for(parts):
    variants = []
    for part in parts:
        name = part['oobb_name']
        if name not in FAMILIES:
            continue
        params = part['kwargs']
        family, default_stem = FAMILIES[name]
        layout = params.get('mounting_layout', 'full_wrap')
        variants.append(dict(source=(params.get('scad_output') or default_stem)+'.scad',
                             label=family+' — '+LABELS[layout], family=family, layout=layout,
                             geometry=plan(**dict(params, wire_adapter=name=='mounting_plate_oobb'))))
    return dict(schema=1, variants=variants)


def write_manifests(parts, directory='parts'):
    groups = {}
    for part in parts:
        if part['oobb_name'] in FAMILIES:
            groups.setdefault(part['id'], []).append(part)
    for identifier, group in groups.items():
        path = Path(directory)/identifier/'mounting_variants.json'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(manifest_for(group), indent=2)+'\n', encoding='utf-8')
