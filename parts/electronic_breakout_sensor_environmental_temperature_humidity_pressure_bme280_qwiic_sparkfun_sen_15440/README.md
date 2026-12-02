<!-- oomp-documentation:start -->
# SparkFun BME280 Atmospheric Sensor, Qwiic

A useful combined weather and environmental sensor. The board supports I2C and SPI.

![SparkFun BME280 Atmospheric Sensor, Qwiic](board/board.webp)

Bare PCB · Blender render of the archived board outline, drills, front copper and silkscreen. Colours are illustrative.

| Board detail | Value |
| --- | --- |
| Manufacturer | sparkfun |
| Order code | SEN-15440 |
| PCB envelope | 25.4 × 25.4 mm |
| Mounting evidence | verified |

## Hardware sources

[Open the native KiCad PCB](board/board.kicad_pcb) · [Source checksum and import record](board/source.json)

The import record lists the layer repairs applied to this layout.

| Source | Files |
| --- | --- |
| PCB layout · qwiic_bme280.brd | [Upstream](https://raw.githubusercontent.com/sparkfun/Qwiic_Atmospheric_Sensor_Breakout_BME280/69d2067e2999ea92fe713dfb745f2955c7e2953a/Hardware/Qwiic_Atmospheric_Sensor.brd) · [Archived file](source/reference/qwiic_bme280.brd) |
| Hardware repository at the recorded revision | [Upstream](https://github.com/sparkfun/Qwiic_Atmospheric_Sensor_Breakout_BME280/tree/69d2067e2999ea92fe713dfb745f2955c7e2953a) |
| Product | [Upstream](https://www.sparkfun.com/sparkfun-atmospheric-sensor-breakout-bme280-qwiic.html) |
| Repo | [Upstream](https://github.com/sparkfun/Qwiic_Atmospheric_Sensor_Breakout_BME280) · [Archived file](source/reference/hardware_repository.html) |

[Revision evidence and research notes](source/mounting.yaml)

## Local asset files

<details><summary>57 files in this part</summary>

- [board/](board/) · 3 files · Editable PCB, import receipt and selected board views
- [legacy_navigation/](legacy_navigation/) · 1 files · Distinct files preserved from the former navigation copies
- [presentation/](presentation/) · 7 files · Images and descriptions of this part
- [source/](source/) · 26 files · Archived manufacturer files, measurements and research

Files at the top of this part folder

[3dpr.png](3dpr.png) · [3dpr.scad](3dpr.scad) · [3dpr_long_side.scad](3dpr_long_side.scad) · [3dpr_long_side.yaml](3dpr_long_side.yaml) · [3dpr_long_side_presentation.png](3dpr_long_side_presentation.png) · [3dpr_long_side_thing.yaml](3dpr_long_side_thing.yaml) · [3dpr_presentation.png](3dpr_presentation.png) · [3dpr_short_sides.scad](3dpr_short_sides.scad) · [3dpr_short_sides.yaml](3dpr_short_sides.yaml) · [3dpr_short_sides_presentation.png](3dpr_short_sides_presentation.png) · [3dpr_short_sides_thing.yaml](3dpr_short_sides_thing.yaml) · [label_oomp.svg](label_oomp.svg) · [mounting.csv](mounting.csv) · [mounting.png](mounting.png) · [mounting.svg](mounting.svg) · [mounting_variants.json](mounting_variants.json) · [thing.yaml](thing.yaml) · [working.yaml](working.yaml) · [working_coordinate_diagram.pdf](working_coordinate_diagram.pdf) · [working_coordinate_diagram.svg](working_coordinate_diagram.svg)

</details>

[Board catalogue](../../README.md) · [Part record](working.yaml) · [Hardware archive](source/)
<!-- oomp-documentation:end -->

<details>
<summary>Existing technical notes</summary>



<!-- mounting-review:start -->
## Mounting pattern

25.4 × 25.4 mm PCB bounding box. Coordinates are millimetres, top view, with the origin at the PCB centre, +X right and +Y up.

![Mounting coordinates](mounting.png)

| Mount | X mm | Y mm | PCB drill mm | Holder screw |
| --- | ---: | ---: | ---: | --- |
| `H4:hole:1` | 10.16 | 10.16 | 3.302 | M3 |
| `H2:hole:1` | -10.16 | 10.16 | 3.302 | M3 |
| `H1:hole:1` | 10.16 | -10.16 | 3.302 | M3 |

The generic holder has a 3 mm plate and 3 mm board lift. Screw sizes are the holder's design choice, not a manufacturer hardware recommendation.

[Vector drawing](mounting.svg) · [Coordinate CSV](mounting.csv) · [Evidence and revision](../../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_qwiic_sparkfun_sen_15440/source/mounting.yaml) · [Build checks](../../parts/electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_qwiic_sparkfun_sen_15440/source/mounting_build.json)
<!-- mounting-review:end -->

</details>

<!-- oobb-breakout-holder:start -->
## OOBB holder

[OOBB holder layouts and CAD](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/tree/main/parts/oobb_part_holder_electronic_breakout_sensor_environmental_temperature_humidity_pressure_bme280_qwiic_sparkfun_sen_15440) · 3 holder styles
<!-- oobb-breakout-holder:end -->
