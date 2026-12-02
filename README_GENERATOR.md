# Rebuilding the breakout catalogue

The board records live in `parts/<id>/working.yaml`. Harvested files, manufacturer links, revision notes and mounting evidence live in `parts/<id>/source/`. The catalogue groups older folder names with a researched record only when the manufacturer and order code identify the same board. Each folder keeps its own page.

## Board pages

Run from the repository root with Python and PyYAML. The normal `python action_make_all.py` build refreshes these pages after the board records and drawings. To update just the documentation, run the following command.

```shell
python action_documentation.py
```

This offline command rebuilds the index and part pages from the available evidence and images. Descriptions and dimensions come from the catalogue. Update the underlying populate or research definition when correcting the data. Handwritten text outside the generated markers survives regeneration.

### Browse and audit the boards

The same build writes [all boards](navigation/all/README.md), [Adafruit](navigation/adafruit/README.md), [SparkFun](navigation/sparkfun/README.md) and [asset coverage](navigation/assets/README.md). Each catalogue ID gets a row. Legacy IDs link to the part that owns the reviewed hardware revision.

Store board evidence in `parts/<id>/source/`, native PCBs and Blender views in `parts/<id>/board/`, and board drawings in the owning part folder. Navigation directories hold README links. Shared manifests index the part files. A multi-board contact sheet or coordinate PDF lives in the first participating part’s `review/` folder. The review index and drawing manifest record its participants. The holder consumer can continue reading `catalogue/board_previews.json` for each image's repository-relative path under the owning part.

## Editable PCB layouts and Blender images

```shell
python action_board_cad.py --render --jobs 2
python action_board_models.py
python action_documentation.py
```

The PCB command reads the archived Eagle XML or native KiCad PCB selected by the board evidence. It writes `parts/<id>/board/board.kicad_pcb` and `source.json`, which records the input URL, original and output SHA-256, importer version and layer repairs. Each exported layout must reopen in KiCad. A source PCB with a different checksum or a locally edited generated PCB stops that conversion for review.

Use KiCad 10.x and optionally Blender for the bare-board images. Supply `--kicad-cli`, `--kicad-python` and `--blender` for nonstandard installations. KiCad's Python needs `pcbnew` and `wx`. Pass `--part <folder-id>` to process a single record or its researched equivalent. Without `--render` the command only prepares layouts and provenance.

The bare-board render uses the physical outline, drilled holes, outer copper, exposed contacts and silkscreen. Solder-mask colour and finish are illustrative. A supplier STEP archive can supply an assembly view. Rebuilding those views with `action_board_models.py` also requires NumPy and the OpenCascade Python package `cadquery-ocp`. Its model list records exact archive checksums and orientations in [mechanical_models.json](catalogue/mechanical_models.json). Both renderers publish WebP images. The STEP renderer passes display geometry to Blender in memory.

## Generate the linked holders

From the holder repository, run the following command after materializing the board records. Change the path to select another checkout.

```powershell
python .\action_make_all.py --board-repo C:\gh\oomp_electronic_breakout_version_5
```

The holder build reads the board dimensions, centred screw positions and variant declarations. Each holder record links here, and the build writes the corresponding holder link into a separate managed section on each board README. Records awaiting usable mounting data still have a holder status page. [Holder build instructions](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/blob/main/BUILD_HOLDERS.md)

For direct use of the parametric primitive, call `oobb.oe(shape="oobb_holder_electronic_breakout", board_size=[width, height], mounting_holes=holes)`. Each drill carries centred, top-view `x_mm`, `y_mm` and `diameter_mm`. [Shared OOBB library](https://github.com/oomlout/oomlout_oobb_version_5)

## Electronic project links

```shell
python tools/match_project_sources.py
python action_documentation.py
```

The optional network step requires Requests. It checks the recorded upstream repository and file path, compares the archived Eagle XML allowing CRLF/LF differences, and checks the linked assets exist. Ordinary builds read the saved match list offline. The [rollout proposal](BOARD_WORKFLOW.md) describes the next stages.
