<!-- oomp-documentation:start -->
# Adafruit ADXL345, STEMMA QT

A classic three-axis digital accelerometer, selectable +/-2/4/8/16 g, with I2C and SPI. The current carrier has regulation and level shifting; its 2022 QT revision changed the shape and pinout.

![Adafruit ADXL345, STEMMA QT](board/board.webp)

Bare PCB · Blender render of the archived board outline, drills, front copper and silkscreen. Colours are illustrative.

| Board detail | Value |
| --- | --- |
| Manufacturer | adafruit |
| Order code | 1231 |
| PCB envelope | 25.4 × 17.78 mm |
| Mounting evidence | verified |

## Hardware sources

[Open the native KiCad PCB](board/board.kicad_pcb) · [Source checksum and import record](board/source.json)

The import record lists the layer repairs applied to this layout.

| Source | Files |
| --- | --- |
| PCB layout · adxl345_stemma_qt.brd | [Upstream](https://raw.githubusercontent.com/adafruit/Adafruit_ADXL345_PCB/1e0b3eb6c53d8b8ff424b9be11058d701cb31156/ADXL345%20STEMMA%20QT.brd) · [Archived file](source/reference/adxl345_stemma_qt.brd) |
| Hardware repository at the recorded revision | [Upstream](https://github.com/adafruit/Adafruit_ADXL345_PCB/tree/1e0b3eb6c53d8b8ff424b9be11058d701cb31156) |
| Product | [Upstream](https://www.adafruit.com/product/1231) |

[Revision evidence and research notes](source/mounting.yaml)

### Electronic project archive

The saved Eagle layout matches this board after line-ending normalization.

[Project files](https://github.com/oomlout/oomp_electronic_project_version_5/tree/44ee412ee5f3708f166e2a58b3380410dedfe43d/parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current) · [KiCad schematic](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/data/kicad_file.kicad_sch) · [OOMP library conversion](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/data/oomp_design/conversion_report.json) · [Validation report](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/data/oomp_design/validation.json) · [Interactive board explorer](https://oomlout.github.io/oomp_electronic_project_version_5/parts/oomp_project_github_adafruit_adafruit_adxl345_pcb_adxl345_stemma_qt_current/board_explorer.html)

## Local asset files

<details><summary>62 files in this part</summary>

- [board/](board/) · 3 files · Editable PCB, import receipt and selected board views
- [legacy_navigation/](legacy_navigation/) · 1 files · Distinct files preserved from the former navigation copies
- [presentation/](presentation/) · 7 files · Images and descriptions of this part
- [source/](source/) · 31 files · Archived manufacturer files, measurements and research

Files at the top of this part folder

[3dpr.png](3dpr.png) · [3dpr.scad](3dpr.scad) · [3dpr_long_side.scad](3dpr_long_side.scad) · [3dpr_long_side.yaml](3dpr_long_side.yaml) · [3dpr_long_side_presentation.png](3dpr_long_side_presentation.png) · [3dpr_long_side_thing.yaml](3dpr_long_side_thing.yaml) · [3dpr_presentation.png](3dpr_presentation.png) · [3dpr_short_sides.scad](3dpr_short_sides.scad) · [3dpr_short_sides.yaml](3dpr_short_sides.yaml) · [3dpr_short_sides_presentation.png](3dpr_short_sides_presentation.png) · [3dpr_short_sides_thing.yaml](3dpr_short_sides_thing.yaml) · [label_oomp.svg](label_oomp.svg) · [mounting.csv](mounting.csv) · [mounting.png](mounting.png) · [mounting.svg](mounting.svg) · [mounting_variants.json](mounting_variants.json) · [thing.yaml](thing.yaml) · [working.yaml](working.yaml) · [working_coordinate_diagram.pdf](working_coordinate_diagram.pdf) · [working_coordinate_diagram.svg](working_coordinate_diagram.svg)

</details>

[Board catalogue](../../README.md) · [Part record](working.yaml) · [Hardware archive](source/)
<!-- oomp-documentation:end -->

<details>
<summary>Existing technical notes</summary>



<!-- mounting-review:start -->
## Mounting pattern

25.4 × 17.78 mm PCB bounding box. Coordinates are millimetres, top view, with the origin at the PCB centre, +X right and +Y up.

![Mounting coordinates](mounting.png)

| Mount | X mm | Y mm | PCB drill mm | Holder screw |
| --- | ---: | ---: | ---: | --- |
| `U$1:pad:P$1` | -10.16 | 6.35 | 2.5 | M2 |
| `U$17:pad:P$1` | 10.16 | 6.35 | 2.5 | M2 |
| `U$19:pad:P$1` | -10.16 | -6.35 | 2.5 | M2 |
| `U$21:pad:P$1` | 10.16 | -6.35 | 2.5 | M2 |

The generic holder has a 3 mm plate and 3 mm board lift. Screw sizes are the holder's design choice, not a manufacturer hardware recommendation.

[Vector drawing](mounting.svg) · [Coordinate CSV](mounting.csv) · [Evidence and revision](../../parts/electronic_breakout_sensor_motion_accelerometer_adxl345_stemma_qt_adafruit_1231/source/mounting.yaml) · [Build checks](../../parts/electronic_breakout_sensor_motion_accelerometer_adxl345_stemma_qt_adafruit_1231/source/mounting_build.json)
<!-- mounting-review:end -->

</details>

<!-- oobb-breakout-holder:start -->
## OOBB holder

[OOBB holder layouts and CAD](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_sensor_motion_accelerometer_adxl345_stemma_qt_adafruit_1231) · 3 holder styles
<!-- oobb-breakout-holder:end -->
