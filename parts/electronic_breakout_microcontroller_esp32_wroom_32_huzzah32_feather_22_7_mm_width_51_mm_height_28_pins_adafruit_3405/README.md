<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather 22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather 22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather 22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405 |
| md5_6 | 0de590 |
| md5_6_alpha | jiq8 |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_wroom_32 |
| taxonomy_5 | huzzah32_feather |
| taxonomy_6 | 22_7_mm_width_51_mm_height_28_pins |
| taxonomy_14 | adafruit |
| taxonomy_15 | 3405 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: without_headers
bip_39_2_word_array:
- assume
- clutch
bip_39_2_word_no_space: assumeclutch
bip_39_2_word_space: assume clutch
bip_39_2_word_underscore: assume_clutch
bip_39_3_word_array:
- assume
- clutch
- debate
bip_39_3_word_no_space: assumeclutchdebate
bip_39_3_word_space: assume clutch debate
bip_39_3_word_underscore: assume_clutch_debate
bip_39_full_array:
- assume
- clutch
- debate
- impact
- minimum
- chimney
- glimpse
- situate
- when
- pencil
- lawsuit
- tourist
bip_39_full_no_space: assumeclutchdebateimpactminimumchimneyglimpsesituatewhenpencillawsuittourist
bip_39_full_space: assume clutch debate impact minimum chimney glimpse situate when
  pencil lawsuit tourist
bip_39_full_underscore: assume_clutch_debate_impact_minimum_chimney_glimpse_situate_when_pencil_lawsuit_tourist
breakout_description: 22_7_mm_width_51_mm_height_28_pins
breakout_pcb_height: 50.8
breakout_pcb_width: 22.86
chip:
  family: esp32
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_wroom_32
  silicon_revision: null
chip_resources:
  clock_max_mhz: 240
  cpu_core_count: 2
  general_purpose_spi_controllers: null
  hardware_i2c_controllers: 2
  hardware_uart_controllers: 3
  pio_state_machines: 0
  pwm_channels: 16
  scope: silicon resources; board routing and firmware may reduce availability
  source_id: chip_datasheet
connectors: {}
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- Chip package/module pad numbers are not fully transcribed; null chip_pin_number
  values must not be replaced with carrier-header numbers.
default_interfaces:
  i2c:
    api: Wire
    basis: framework_defaults
    framework: arduino-esp32
    notes: []
    peripheral: null
    pin_keys:
      scl:
      - JP3_11
      sda:
      - JP3_12
    protocol: i2c
    scl_gpio: 22
    sda_gpio: 23
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: feather_esp32
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 19
    mosi_gpio: 18
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - JP1_4
      mosi:
      - JP1_5
      sck:
      - JP1_6
      ss:
      - JP3_7
    protocol: spi
    sck_gpio: 5
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 33
    status: documented
    variant: feather_esp32
    variant_scope: board_variant
  uart:
    api: null
    basis: framework_pin_aliases
    framework: arduino-esp32
    notes:
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    - TX/RX are board variant aliases. Pass the GPIOs explicitly to the selected HardwareSerial
      instance; no-argument pin selection can use SoC UART defaults instead.
    peripheral: null
    pin_keys:
      rx:
      - JP1_3
      tx:
      - JP1_2
    protocol: uart
    rx_gpio: 16
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 17
    variant: feather_esp32
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 50.8
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  status: manufacturer_cad
  width: 22.86
directory: parts/electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: micro_usb_b
form_factor: huzzah32_feather
gpio_summary:
  analog_candidates:
  - 4
  - 12
  - 13
  - 14
  - 15
  - 25
  - 26
  - 27
  - 32
  - 33
  - 36
  - 39
  automatic_firmware_enable: false
  exposed:
  - 4
  - 5
  - 12
  - 13
  - 14
  - 15
  - 16
  - 17
  - 18
  - 19
  - 21
  - 22
  - 23
  - 25
  - 26
  - 27
  - 32
  - 33
  - 36
  - 39
  general_io_candidates:
  - 4
  - 5
  - 12
  - 13
  - 14
  - 15
  - 16
  - 17
  - 18
  - 19
  - 21
  - 22
  - 23
  - 25
  - 26
  - 27
  - 32
  - 33
  - 36
  - 39
id: electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
id_no_class: electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
id_no_size: electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
id_no_type: electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
manufacturer: adafruit
md5: 0de590e138e8d05018ce4dfa3455f8f2
md5_10: 0de590e138
md5_10_upper: 0DE590E138
md5_5: 0de59
md5_5_upper: 0DE59
md5_6: 0de590
md5_6_alpha: jiq8
md5_6_alpha_upper: JIQ8
md5_6_upper: 0DE590
memory:
  external_flash_bytes: 4194304
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details:
- diameter_mm: 2.2
  source_id: cad
  x_mm: -9.5885
  y_mm: -22.86
- diameter_mm: 2.2
  source_id: cad
  x_mm: 9.525
  y_mm: -22.86
- diameter_mm: 2.5
  source_id: cad
  x_mm: 8.89
  y_mm: 22.86
- diameter_mm: 2.5
  source_id: cad
  x_mm: -8.89
  y_mm: 22.86
mounting_hole_radius_name: m2
mounting_hole_status: manufacturer_cad
mounting_holes:
- - -9.5885
  - -22.86
- - 9.525
  - -22.86
- - 8.89
  - 22.86
- - -8.89
  - 22.86
name: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather 22 7 Mm
  Width 51 Mm Height 28 Pins Adafruit 3405
name_no_class: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather
  22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405
name_no_size: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather
  22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405
name_no_type: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather
  22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405
name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather 22
  7 Mm Width 51 Mm Height 28 Pins Adafruit 3405
name_readable: Adafruit HUZZAH32 ESP32 Feather (3405)
name_space: electronic breakout microcontroller esp32 wroom 32 huzzah32 feather 22
  7 mm width 51 mm height 28 pins adafruit 3405
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 HUZZAH32 FEATHER 22
  7 MM WIDTH 51 MM HEIGHT 28 PINS ADAFRUIT 3405
notes: []
onboard_gpio_connections: []
oobb_details:
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: full_wrap
  oobb_name: mounting_plate_default
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: short_sides
  oobb_name: mounting_plate_default
  scad_output: 3dpr_short_sides
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: long_side
  oobb_name: mounting_plate_default
  scad_output: 3dpr_long_side
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: full_wrap
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: short_sides
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb_short_sides
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.2
    source_id: cad
    x_mm: -9.5885
    y_mm: -22.86
  - diameter_mm: 2.2
    source_id: cad
    x_mm: 9.525
    y_mm: -22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -9.5885
    - -22.86
  - - 9.525
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: long_side
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb_long_side
oomlout_ai_roboclick_1:
  action_name: step_0_jinja_template_label_oomp.svg
  actions:
  - command: text_jinja_template
    convert_to_pdf: false
    convert_to_png: false
    dict_data:
      assembly:
        header_pitch_mm: 2.54
        headers: without_headers
      breakout_description: 22_7_mm_width_51_mm_height_28_pins
      breakout_pcb_height: 50.8
      breakout_pcb_width: 22.86
      chip:
        family: esp32
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_wroom_32
        silicon_revision: null
      chip_resources:
        clock_max_mhz: 240
        cpu_core_count: 2
        general_purpose_spi_controllers: null
        hardware_i2c_controllers: 2
        hardware_uart_controllers: 3
        pio_state_machines: 0
        pwm_channels: 16
        scope: silicon resources; board routing and firmware may reduce availability
        source_id: chip_datasheet
      connectors: {}
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_with_usb_at_positive_y
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled component keepouts and USB insertion/cable envelopes have not been
        captured.
      - Chip package/module pad numbers are not fully transcribed; null chip_pin_number
        values must not be replaced with carrier-header numbers.
      default_interfaces:
        i2c:
          api: Wire
          basis: framework_defaults
          framework: arduino-esp32
          notes: []
          peripheral: null
          pin_keys:
            scl:
            - JP3_11
            sda:
            - JP3_12
          protocol: i2c
          scl_gpio: 22
          sda_gpio: 23
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: feather_esp32
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 19
          mosi_gpio: 18
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - JP1_4
            mosi:
            - JP1_5
            sck:
            - JP1_6
            ss:
            - JP3_7
          protocol: spi
          sck_gpio: 5
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 33
          status: documented
          variant: feather_esp32
          variant_scope: board_variant
        uart:
          api: null
          basis: framework_pin_aliases
          framework: arduino-esp32
          notes:
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          - TX/RX are board variant aliases. Pass the GPIOs explicitly to the selected
            HardwareSerial instance; no-argument pin selection can use SoC UART defaults
            instead.
          peripheral: null
          pin_keys:
            rx:
            - JP1_3
            tx:
            - JP1_2
          protocol: uart
          rx_gpio: 16
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 17
          variant: feather_esp32
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 50.8
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        status: manufacturer_cad
        width: 22.86
      directory: parts\electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: micro_usb_b
      form_factor: huzzah32_feather
      gpio_summary:
        analog_candidates:
        - 4
        - 12
        - 13
        - 14
        - 15
        - 25
        - 26
        - 27
        - 32
        - 33
        - 36
        - 39
        automatic_firmware_enable: false
        exposed:
        - 4
        - 5
        - 12
        - 13
        - 14
        - 15
        - 16
        - 17
        - 18
        - 19
        - 21
        - 22
        - 23
        - 25
        - 26
        - 27
        - 32
        - 33
        - 36
        - 39
        general_io_candidates:
        - 4
        - 5
        - 12
        - 13
        - 14
        - 15
        - 16
        - 17
        - 18
        - 19
        - 21
        - 22
        - 23
        - 25
        - 26
        - 27
        - 32
        - 33
        - 36
        - 39
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: adafruit
      memory:
        external_flash_bytes: 4194304
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details:
      - diameter_mm: 2.2
        source_id: cad
        x_mm: -9.5885
        y_mm: -22.86
      - diameter_mm: 2.2
        source_id: cad
        x_mm: 9.525
        y_mm: -22.86
      - diameter_mm: 2.5
        source_id: cad
        x_mm: 8.89
        y_mm: 22.86
      - diameter_mm: 2.5
        source_id: cad
        x_mm: -8.89
        y_mm: 22.86
      mounting_hole_radius_name: m2
      mounting_hole_status: manufacturer_cad
      mounting_holes:
      - - -9.5885
        - -22.86
      - - 9.525
        - -22.86
      - - 8.89
        - 22.86
      - - -8.89
        - 22.86
      name: electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
      name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 Huzzah32 Feather
        22 7 Mm Width 51 Mm Height 28 Pins Adafruit 3405
      name_readable: Adafruit HUZZAH32 ESP32 Feather (3405)
      name_space: electronic breakout microcontroller esp32 wroom 32 huzzah32 feather
        22 7 mm width 51 mm height 28 pins adafruit 3405
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 HUZZAH32 FEATHER
        22 7 MM WIDTH 51 MM HEIGHT 28 PINS ADAFRUIT 3405
      notes: []
      onboard_gpio_connections: []
      oobb_details:
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: full_wrap
        oobb_name: mounting_plate_default
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: short_sides
        oobb_name: mounting_plate_default
        scad_output: 3dpr_short_sides
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: long_side
        oobb_name: mounting_plate_default
        scad_output: 3dpr_long_side
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: full_wrap
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: short_sides
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_short_sides
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.2
          source_id: cad
          x_mm: -9.5885
          y_mm: -22.86
        - diameter_mm: 2.2
          source_id: cad
          x_mm: 9.525
          y_mm: -22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -9.5885
          - -22.86
        - - 9.525
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: long_side
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_long_side
      part_number: '3405'
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        JP1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO21
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO21
          number: '1'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -19.05
        JP1_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - A2_I34
          - A2_I34
          gpio: null
          name: A2_I34
          number: '10'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: control
          x_mm: -10.16
          y_mm: 3.81
        JP1_11:
          adc_channel: 8
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_output
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - A1_DAC1
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A1_DAC1
          number: '11'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: 6.35
        JP1_12:
          adc_channel: 9
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_output
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - A0_DAC2
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A0_DAC2
          number: '12'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: 8.89
        JP1_13:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - GND
          - GND
          gpio: null
          name: GND
          number: '13'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: ground
          x_mm: -10.16
          y_mm: 11.43
        JP1_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - NC
          - NC
          gpio: null
          name: NC
          number: '14'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: not_connected
          x_mm: -10.16
          y_mm: 13.97
        JP1_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - 3.3V
          - 3.3V
          gpio: null
          name: 3.3V
          number: '15'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: -10.16
          y_mm: 16.51
        JP1_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - RESET
          - RESET
          gpio: null
          name: RESET
          number: '16'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: control
          x_mm: -10.16
          y_mm: 19.05
        JP1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO17
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO17
          number: '2'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -16.51
        JP1_3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO16
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO16
          number: '3'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -13.97
        JP1_4:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - MISO
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          number: '4'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -11.43
        JP1_5:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - MOSI
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
          number: '5'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -8.89
        JP1_6:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - SCK
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
          number: '6'
          pad_kind: through_hole
          restrictions:
          - Boot strapping pin; external levels affect startup.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -6.35
        JP1_7:
          adc_channel: 0
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - A5_IO4
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A5_IO4
          number: '7'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -3.81
        JP1_8:
          adc_channel: 0
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: input
          drill_mm: 0.9
          functions:
          - A4_IO36
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A4_IO36
          number: '8'
          pad_kind: through_hole
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: -1.27
        JP1_9:
          adc_channel: 3
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: input
          drill_mm: 0.9
          functions:
          - A3_I39
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3_I39
          number: '9'
          pad_kind: through_hole
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -10.16
          y_mm: 1.27
        JP3_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - VBAT
          - VBAT
          gpio: null
          name: VBAT
          number: '1'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 10.16
          y_mm: 8.89
        JP3_10:
          adc_channel: 6
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO14_A6
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO14_A6
          number: '10'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -13.97
        JP3_11:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - SCL
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          number: '11'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -16.51
        JP3_12:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - SDA
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          number: '12'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -19.05
        JP3_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - EN
          - EN
          gpio: null
          name: EN
          number: '2'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: control
          x_mm: 10.16
          y_mm: 6.35
        JP3_3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 0.9
          functions:
          - VBUS
          - VBUS
          gpio: null
          name: VBUS
          number: '3'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 10.16
          y_mm: 3.81
        JP3_4:
          adc_channel: 4
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO13_A12
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO13_A12
          number: '4'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: 1.27
        JP3_5:
          adc_channel: 5
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO12_A11
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO12_A11
          number: '5'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -1.27
        JP3_6:
          adc_channel: 7
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO27_A10
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO27_A10
          number: '6'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -3.81
        JP3_7:
          adc_channel: 5
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO33_A9
          gpio: 33
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO33_A9
          number: '7'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -6.35
        JP3_8:
          adc_channel: 3
          adc_unit: 2
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO15_A8
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO15_A8
          number: '8'
          pad_kind: through_hole
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -8.89
        JP3_9:
          adc_channel: 4
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 0.9
          functions:
          - IO32_A7
          gpio: 32
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO32_A7
          number: '9'
          pad_kind: through_hole
          restrictions: []
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: 10.16
          y_mm: -11.43
        X1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: X1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: null
          functions:
          - GND
          - GND
          gpio: null
          name: GND
          number: '1'
          pad_kind: surface_pad
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: ground
          x_mm: 4.174
          y_mm: 15.605
        X1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: X1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: null
          functions:
          - VBAT
          - VBAT
          gpio: null
          name: VBAT
          number: '2'
          pad_kind: surface_pad
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 4.174
          y_mm: 13.605
      schema_version: 1
      sources:
      - accessed: '2026-10-22'
        id: original_catalogue
        local_file: null
        scope: Nominal dimensions and identity; not manufacturer verification
        title: Original populate entries in this repository
        url: null
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO capabilities, electrical limits and strapping; not carrier geometry
        title: chip_datasheet
        url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: huzzah32 manufacturer guide
        url: https://learn.adafruit.com/adafruit-huzzah32-esp32-feather/downloads
      - accessed: '2026-10-22'
        id: cad
        local_file: reference/Adafruit HUZZAH32 ESP32 Feather.brd
        scope: Manufacturer CAD; see revision and product applicability notes
        sha256: 992bffd6f20cd5fb8087a5008e6154a038db17f7a3e3fe9dad4bcff48adc0200
        title: cad
        url: https://raw.githubusercontent.com/adafruit/Adafruit-HUZZAH32-ESP32-Feather-PCB/master/Adafruit%20HUZZAH32%20ESP32%20Feather.brd
      - accessed: '2026-10-22'
        id: cad_schematic
        local_file: reference/Adafruit HUZZAH32 ESP32 Feather.sch
        scope: Manufacturer CAD; see revision and product applicability notes
        sha256: c94cbaf666b6cde286453c09c5263a185b167b1a747a9e404b9103fc0cacc414
        title: cad_schematic
        url: https://raw.githubusercontent.com/adafruit/Adafruit-HUZZAH32-ESP32-Feather-PCB/master/Adafruit%20HUZZAH32%20ESP32%20Feather.sch
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_feather_esp32.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 5576c06dd1db487975397f04f55a46934721895560d6746e56293d8e25b8ac38
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/feather_esp32/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 83c157be1da3e0387959418decc61ef7084ed88c15c43a75ba7b9a44e71c5f75
        source_document_sha256: 11b90d1f4795ec365418635749b685a2f3d8320d0e163d886aa2099e81277b07
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/boards.txt
      - id: interface_runtime_uart
        local_file: reference/interface_defaults/esp32_HardwareSerial.cpp
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: a555861fb4f28a2a4c1d903a8152d714902fee2510c9eaf3ad5311dbcd779035
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/cores/esp32/HardwareSerial.cpp
      - id: interface_runtime_i2c
        local_file: reference/interface_defaults/esp32_Wire.cpp
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: 0454e5becf7acaa6f7cb466397682d762461f678cbb88644f31f313e653b71bc
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/libraries/Wire/src/Wire.cpp
      - id: interface_runtime_spi
        local_file: reference/interface_defaults/esp32_SPI.cpp
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: 4caea80d21fa230a528322d9eb900880a0acd9c91cb355bc5cec514ea02ecaed
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/libraries/SPI/src/SPI.cpp
      svg_details:
        height: 50.8
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 22.86
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: adafruit
      taxonomy_15: '3405'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_wroom_32
      taxonomy_5: huzzah32_feather
      taxonomy_6: 22_7_mm_width_51_mm_height_28_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_wroom_32
      type_3: huzzah32_feather
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_wroom_32_huzzah32_feather_22_7_mm_width_51_mm_height_28_pins_adafruit_3405
part_number: '3405'
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  JP1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO21
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO21
    number: '1'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -19.05
  JP1_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - A2_I34
    - A2_I34
    gpio: null
    name: A2_I34
    number: '10'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: control
    x_mm: -10.16
    y_mm: 3.81
  JP1_11:
    adc_channel: 8
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_output
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - A1_DAC1
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A1_DAC1
    number: '11'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: 6.35
  JP1_12:
    adc_channel: 9
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_output
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - A0_DAC2
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A0_DAC2
    number: '12'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: 8.89
  JP1_13:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - GND
    - GND
    gpio: null
    name: GND
    number: '13'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: ground
    x_mm: -10.16
    y_mm: 11.43
  JP1_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - NC
    - NC
    gpio: null
    name: NC
    number: '14'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: not_connected
    x_mm: -10.16
    y_mm: 13.97
  JP1_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - 3.3V
    - 3.3V
    gpio: null
    name: 3.3V
    number: '15'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: -10.16
    y_mm: 16.51
  JP1_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - RESET
    - RESET
    gpio: null
    name: RESET
    number: '16'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: control
    x_mm: -10.16
    y_mm: 19.05
  JP1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO17
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO17
    number: '2'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -16.51
  JP1_3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO16
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO16
    number: '3'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -13.97
  JP1_4:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - MISO
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    number: '4'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -11.43
  JP1_5:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - MOSI
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
    number: '5'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -8.89
  JP1_6:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - SCK
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
    number: '6'
    pad_kind: through_hole
    restrictions:
    - Boot strapping pin; external levels affect startup.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -6.35
  JP1_7:
    adc_channel: 0
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - A5_IO4
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A5_IO4
    number: '7'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -3.81
  JP1_8:
    adc_channel: 0
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: input
    drill_mm: 0.9
    functions:
    - A4_IO36
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A4_IO36
    number: '8'
    pad_kind: through_hole
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: -1.27
  JP1_9:
    adc_channel: 3
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: input
    drill_mm: 0.9
    functions:
    - A3_I39
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3_I39
    number: '9'
    pad_kind: through_hole
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -10.16
    y_mm: 1.27
  JP3_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - VBAT
    - VBAT
    gpio: null
    name: VBAT
    number: '1'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 10.16
    y_mm: 8.89
  JP3_10:
    adc_channel: 6
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO14_A6
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO14_A6
    number: '10'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -13.97
  JP3_11:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - SCL
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    number: '11'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -16.51
  JP3_12:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - SDA
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    number: '12'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -19.05
  JP3_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - EN
    - EN
    gpio: null
    name: EN
    number: '2'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: control
    x_mm: 10.16
    y_mm: 6.35
  JP3_3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 0.9
    functions:
    - VBUS
    - VBUS
    gpio: null
    name: VBUS
    number: '3'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 10.16
    y_mm: 3.81
  JP3_4:
    adc_channel: 4
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO13_A12
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO13_A12
    number: '4'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: 1.27
  JP3_5:
    adc_channel: 5
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO12_A11
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO12_A11
    number: '5'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -1.27
  JP3_6:
    adc_channel: 7
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO27_A10
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO27_A10
    number: '6'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -3.81
  JP3_7:
    adc_channel: 5
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO33_A9
    gpio: 33
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO33_A9
    number: '7'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -6.35
  JP3_8:
    adc_channel: 3
    adc_unit: 2
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO15_A8
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO15_A8
    number: '8'
    pad_kind: through_hole
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -8.89
  JP3_9:
    adc_channel: 4
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 0.9
    functions:
    - IO32_A7
    gpio: 32
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO32_A7
    number: '9'
    pad_kind: through_hole
    restrictions: []
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: 10.16
    y_mm: -11.43
  X1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: X1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: null
    functions:
    - GND
    - GND
    gpio: null
    name: GND
    number: '1'
    pad_kind: surface_pad
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: ground
    x_mm: 4.174
    y_mm: 15.605
  X1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: X1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: null
    functions:
    - VBAT
    - VBAT
    gpio: null
    name: VBAT
    number: '2'
    pad_kind: surface_pad
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 4.174
    y_mm: 13.605
schema_version: 1
sources:
- accessed: '2026-10-22'
  id: original_catalogue
  local_file: null
  scope: Nominal dimensions and identity; not manufacturer verification
  title: Original populate entries in this repository
  url: null
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO capabilities, electrical limits and strapping; not carrier geometry
  title: chip_datasheet
  url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: huzzah32 manufacturer guide
  url: https://learn.adafruit.com/adafruit-huzzah32-esp32-feather/downloads
- accessed: '2026-10-22'
  id: cad
  local_file: reference/Adafruit HUZZAH32 ESP32 Feather.brd
  scope: Manufacturer CAD; see revision and product applicability notes
  sha256: 992bffd6f20cd5fb8087a5008e6154a038db17f7a3e3fe9dad4bcff48adc0200
  title: cad
  url: https://raw.githubusercontent.com/adafruit/Adafruit-HUZZAH32-ESP32-Feather-PCB/master/Adafruit%20HUZZAH32%20ESP32%20Feather.brd
- accessed: '2026-10-22'
  id: cad_schematic
  local_file: reference/Adafruit HUZZAH32 ESP32 Feather.sch
  scope: Manufacturer CAD; see revision and product applicability notes
  sha256: c94cbaf666b6cde286453c09c5263a185b167b1a747a9e404b9103fc0cacc414
  title: cad_schematic
  url: https://raw.githubusercontent.com/adafruit/Adafruit-HUZZAH32-ESP32-Feather-PCB/master/Adafruit%20HUZZAH32%20ESP32%20Feather.sch
- id: interface_variant
  local_file: reference/interface_defaults/esp32_feather_esp32.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 5576c06dd1db487975397f04f55a46934721895560d6746e56293d8e25b8ac38
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/feather_esp32/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 83c157be1da3e0387959418decc61ef7084ed88c15c43a75ba7b9a44e71c5f75
  source_document_sha256: 11b90d1f4795ec365418635749b685a2f3d8320d0e163d886aa2099e81277b07
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/boards.txt
- id: interface_runtime_uart
  local_file: reference/interface_defaults/esp32_HardwareSerial.cpp
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: a555861fb4f28a2a4c1d903a8152d714902fee2510c9eaf3ad5311dbcd779035
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/cores/esp32/HardwareSerial.cpp
- id: interface_runtime_i2c
  local_file: reference/interface_defaults/esp32_Wire.cpp
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: 0454e5becf7acaa6f7cb466397682d762461f678cbb88644f31f313e653b71bc
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/libraries/Wire/src/Wire.cpp
- id: interface_runtime_spi
  local_file: reference/interface_defaults/esp32_SPI.cpp
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: 4caea80d21fa230a528322d9eb900880a0acd9c91cb355bc5cec514ea02ecaed
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/libraries/SPI/src/SPI.cpp
svg_details:
  height: 50.8
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 22.86
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: adafruit
taxonomy_14_capital: Adafruit
taxonomy_14_first_letter: a
taxonomy_14_first_letter_upper: A
taxonomy_14_length_1: a
taxonomy_14_length_2: ad
taxonomy_14_length_3: ada
taxonomy_14_length_4: adaf
taxonomy_14_length_5: adafr
taxonomy_14_upper: ADAFRUIT
taxonomy_14_upper_length_1: A
taxonomy_14_upper_length_2: AD
taxonomy_14_upper_length_3: ADA
taxonomy_14_upper_length_4: ADAF
taxonomy_14_upper_length_5: ADAFR
taxonomy_15: '3405'
taxonomy_15_capital: '3405'
taxonomy_15_first_letter: '3'
taxonomy_15_first_letter_upper: '3'
taxonomy_15_length_1: '3'
taxonomy_15_length_2: '34'
taxonomy_15_length_3: '340'
taxonomy_15_length_4: '3405'
taxonomy_15_length_5: '3405'
taxonomy_15_upper: '3405'
taxonomy_15_upper_length_1: '3'
taxonomy_15_upper_length_2: '34'
taxonomy_15_upper_length_3: '340'
taxonomy_15_upper_length_4: '3405'
taxonomy_15_upper_length_5: '3405'
taxonomy_1_capital: Electronic
taxonomy_1_first_letter: e
taxonomy_1_first_letter_upper: E
taxonomy_1_length_1: e
taxonomy_1_length_2: el
taxonomy_1_length_3: ele
taxonomy_1_length_4: elec
taxonomy_1_length_5: elect
taxonomy_1_upper: ELECTRONIC
taxonomy_1_upper_length_1: E
taxonomy_1_upper_length_2: EL
taxonomy_1_upper_length_3: ELE
taxonomy_1_upper_length_4: ELEC
taxonomy_1_upper_length_5: ELECT
taxonomy_2: breakout
taxonomy_2_capital: Breakout
taxonomy_2_first_letter: b
taxonomy_2_first_letter_upper: B
taxonomy_2_length_1: b
taxonomy_2_length_2: br
taxonomy_2_length_3: bre
taxonomy_2_length_4: brea
taxonomy_2_length_5: break
taxonomy_2_upper: BREAKOUT
taxonomy_2_upper_length_1: B
taxonomy_2_upper_length_2: BR
taxonomy_2_upper_length_3: BRE
taxonomy_2_upper_length_4: BREA
taxonomy_2_upper_length_5: BREAK
taxonomy_3: microcontroller
taxonomy_3_capital: Microcontroller
taxonomy_3_first_letter: m
taxonomy_3_first_letter_upper: M
taxonomy_3_length_1: m
taxonomy_3_length_2: mi
taxonomy_3_length_3: mic
taxonomy_3_length_4: micr
taxonomy_3_length_5: micro
taxonomy_3_upper: MICROCONTROLLER
taxonomy_3_upper_length_1: M
taxonomy_3_upper_length_2: MI
taxonomy_3_upper_length_3: MIC
taxonomy_3_upper_length_4: MICR
taxonomy_3_upper_length_5: MICRO
taxonomy_4: esp32_wroom_32
taxonomy_4_capital: Esp32 Wroom 32
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_WROOM_32
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: huzzah32_feather
taxonomy_5_capital: Huzzah32 Feather
taxonomy_5_first_letter: h
taxonomy_5_first_letter_upper: H
taxonomy_5_length_1: h
taxonomy_5_length_2: hu
taxonomy_5_length_3: huz
taxonomy_5_length_4: huzz
taxonomy_5_length_5: huzza
taxonomy_5_upper: HUZZAH32_FEATHER
taxonomy_5_upper_length_1: H
taxonomy_5_upper_length_2: HU
taxonomy_5_upper_length_3: HUZ
taxonomy_5_upper_length_4: HUZZ
taxonomy_5_upper_length_5: HUZZA
taxonomy_6: 22_7_mm_width_51_mm_height_28_pins
taxonomy_6_capital: 22.7 mm Width 51 mm Height 28 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '22'
taxonomy_6_length_3: '22_'
taxonomy_6_length_4: '22_7'
taxonomy_6_length_5: '22_7_'
taxonomy_6_upper: 22_7_MM_WIDTH_51_MM_HEIGHT_28_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '22'
taxonomy_6_upper_length_3: '22_'
taxonomy_6_upper_length_4: '22_7'
taxonomy_6_upper_length_5: '22_7_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_wroom_32
type_3: huzzah32_feather
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->

<details>
<summary>Existing technical notes</summary>

<!-- oobb-presentation:start -->
# Adafruit ESP32 wroom 32 huzzah32 Feather

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Adafruit ESP32 wroom 32 huzzah32 Feather mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 29 × 88.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 44 × 58.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 44 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 44 × 88.98 × 3 mm | 1 | — |
| [Adafruit ESP32 wroom 32 huzzah32 Feather](working.yaml) | Hardware | 22.7 × 51 mm | 1 | [jiq8](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
