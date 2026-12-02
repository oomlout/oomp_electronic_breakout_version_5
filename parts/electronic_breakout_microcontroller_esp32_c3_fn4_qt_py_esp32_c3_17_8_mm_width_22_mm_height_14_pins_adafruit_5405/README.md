<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8 Mm Width 22 Mm Height 14 Pins Adafruit 5405

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8 Mm Width 22 Mm Height 14 Pins Adafruit 5405. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405 |
| md5_6 | 5ede63 |
| md5_6_alpha | 3p9b7 |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_c3_fn4 |
| taxonomy_5 | qt_py_esp32_c3 |
| taxonomy_6 | 17_8_mm_width_22_mm_height_14_pins |
| taxonomy_14 | adafruit |
| taxonomy_15 | 5405 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: without_headers
bip_39_2_word_array:
- gain
- vessel
bip_39_2_word_no_space: gainvessel
bip_39_2_word_space: gain vessel
bip_39_2_word_underscore: gain_vessel
bip_39_3_word_array:
- gain
- vessel
- stairs
bip_39_3_word_no_space: gainvesselstairs
bip_39_3_word_space: gain vessel stairs
bip_39_3_word_underscore: gain_vessel_stairs
bip_39_full_array:
- gain
- vessel
- stairs
- damage
- foster
- because
- swallow
- speed
- since
- security
- element
- glass
bip_39_full_no_space: gainvesselstairsdamagefosterbecauseswallowspeedsincesecurityelementglass
bip_39_full_space: gain vessel stairs damage foster because swallow speed since security
  element glass
bip_39_full_underscore: gain_vessel_stairs_damage_foster_because_swallow_speed_since_security_element_glass
breakout_description: 17_8_mm_width_22_mm_height_14_pins
breakout_pcb_height: 20.701
breakout_pcb_width: 17.78
chip:
  family: esp32_c3
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_c3_fn4
  silicon_revision: null
chip_resources:
  clock_max_mhz: 160
  cpu_core_count: 1
  general_purpose_spi_controllers: 1
  hardware_i2c_controllers: 1
  hardware_uart_controllers: 2
  pio_state_machines: 0
  pwm_channels: 6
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
      - JP1_6
      - JP1_6C
      - CONN1_4
      sda:
      - JP1_5
      - JP1_5C
      - CONN1_3
    protocol: i2c
    scl_gpio: 6
    sda_gpio: 5
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: adafruit_qtpy_esp32c3
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 8
    mosi_gpio: 7
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - JP3_3
      - JP3_3C
      mosi:
      - JP3_4
      - JP3_4C
      sck:
      - JP3_2
      - JP3_2C
      ss:
      - JP1_6
      - JP1_6C
      - CONN1_4
    protocol: spi
    sck_gpio: 10
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 6
    status: documented
    variant: adafruit_qtpy_esp32c3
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
      - JP3_1
      - JP3_1C
      tx:
      - JP1_7
      - JP1_7C
    protocol: uart
    rx_gpio: 20
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 21
    variant: adafruit_qtpy_esp32c3
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 20.701
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  status: manufacturer_cad
  width: 17.78
directory: parts/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: usb_c
form_factor: qt_py_esp32_c3
gpio_summary:
  analog_candidates:
  - 0
  - 1
  - 3
  - 4
  automatic_firmware_enable: false
  exposed:
  - 0
  - 1
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 10
  - 20
  - 21
  general_io_candidates:
  - 0
  - 1
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 10
  - 20
  - 21
id: electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
id_no_class: electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
id_no_size: electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
id_no_type: electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
manufacturer: adafruit
md5: 5ede63511b85c027b6c688c938591eb1
md5_10: 5ede63511b
md5_10_upper: 5EDE63511B
md5_5: 5ede6
md5_5_upper: 5EDE6
md5_6: 5ede63
md5_6_alpha: 3p9b7
md5_6_alpha_upper: 3P9B7
md5_6_upper: 5EDE63
memory:
  external_flash_bytes: 4194304
  psram_bytes: null
mounting_coordinate_system:
  origin: pcb_bounding_box_centre
  units: mm
  view: top
  x_positive: right
  y_positive: up
mounting_geometry_ready: false
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_radius_name: m2
mounting_hole_radius_names: []
mounting_hole_status: no_holes
mounting_holes: []
mounting_lift: 3
mounting_research:
  board_revision: Adafruit QT Py ESP32-C3 product 5405; carrier geometry represented
    by the Adafruit-QT-Py-ESP32-C3-PCB board file at its only file commit 54bfbfa0a782edada3492682e2610269f18b1a11
    (2022-03-14). Adafruit notes regulator substitutions from 2022-07-07; no alternate
    carrier geometry is identified by the product source.
  board_size:
  - 17.78
  - 20.701
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'The exact EAGLE XML board uses mm. Parsed the complete layer-20 outline:
    native bounds give 17.780 x 20.701 mm; native bounding-box centre is (8.890, 10.3505)
    mm. Retain quarter-turn 0: centred top-view coordinates are x = X_native - 8.890,
    y = Y_native - 10.3505, with +x right and +y toward the USB edge. Inspected all
    34 drilled candidates with package and feature identity. X6:hole:1/2 (0.65 mm)
    and X6:pad:M1-M4 (0.60 mm plated) are USB-C receptacle mechanical anchors; JP1/JP3
    pad 1-7 and 1C-7C (1.00 mm plated) are castellated electrical contacts. None are
    PCB mounting holes. No other drilled candidates exist in the complete board file,
    so the mounting pattern is empty.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: Adafruit product page identifies product ID 5405 as QT Py ESP32-C3
    WiFi Dev Board with STEMMA QT. The manufacturer-linked Eagle repository README
    identifies its board CAD as the PCB files for that same product and links product
    5405. The exact board file has one commit, 54bfbfa0a782edada3492682e2610269f18b1a11,
    and archived file bytes match the commit-pinned raw URL SHA-256.
  mounting_holes: []
  record_sha256: b2b1eafb4d3c18b5979b787bda7692fae0fc55aa730b5a4255cca0ac1467d23c
  research_file: source_file/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 652776
    id: cad
    kind: manufacturer_cad
    local_file: reference/Adafruit QT Py ESP32-C3.brd
    locator: Adafruit manufacturer repository; only CAD file commit 54bfbfa0a782edada3492682e2610269f18b1a11,
      exact filename Adafruit QT Py ESP32-C3.brd; full board outline and all EAGLE
      drill candidates, XML EAGLE. Archived bytes SHA-256 verified equal to pinned
      raw URL.
    registered_at: '2026-11-06T17:40:35+00:00'
    sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
    url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/54bfbfa0a782edada3492682e2610269f18b1a11/Adafruit%20QT%20Py%20ESP32-C3.brd
  - bytes: 100820
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/adafruit_product_5405.html
    locator: Product ID 5405, QT Py ESP32-C3 WiFi Dev Board with STEMMA QT, product
      dimensions 22.0 Ãƒâ€” 17.8 mm and revision history. Retrieved 2026-11-06; supports
      product/CAD identity.
    registered_at: '2026-11-06T17:40:36+00:00'
    sha256: 0a93a53d86111d1eee2ec34f869d5f8785dfe4c8cbd2518b3004cd3e010f0822
    url: https://www.adafruit.com/product/5405
  status: no_holes
name: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8 Mm Width
  22 Mm Height 14 Pins Adafruit 5405
name_no_class: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17
  8 Mm Width 22 Mm Height 14 Pins Adafruit 5405
name_no_size: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8
  Mm Width 22 Mm Height 14 Pins Adafruit 5405
name_no_type: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8
  Mm Width 22 Mm Height 14 Pins Adafruit 5405
name_proper: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3 17 8
  Mm Width 22 Mm Height 14 Pins Adafruit 5405
name_readable: Adafruit QT Py ESP32-C3 (5405)
name_space: electronic breakout microcontroller esp32 c3 fn4 qt py esp32 c3 17 8 mm
  width 22 mm height 14 pins adafruit 5405
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 FN4 QT PY ESP32 C3 17 8 MM
  WIDTH 22 MM HEIGHT 14 PINS ADAFRUIT 5405
notes: []
onboard_gpio_connections:
- function: neopix
  gpio: 2
  source_id: cad_schematic
- function: boot
  gpio: 9
  source_id: cad_schematic
oobb_details: []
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
      breakout_description: 17_8_mm_width_22_mm_height_14_pins
      breakout_pcb_height: 20.701
      breakout_pcb_width: 17.78
      chip:
        family: esp32_c3
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_c3_fn4
        silicon_revision: null
      chip_resources:
        clock_max_mhz: 160
        cpu_core_count: 1
        general_purpose_spi_controllers: 1
        hardware_i2c_controllers: 1
        hardware_uart_controllers: 2
        pio_state_machines: 0
        pwm_channels: 6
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
            - JP1_6
            - JP1_6C
            - CONN1_4
            sda:
            - JP1_5
            - JP1_5C
            - CONN1_3
          protocol: i2c
          scl_gpio: 6
          sda_gpio: 5
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: adafruit_qtpy_esp32c3
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 8
          mosi_gpio: 7
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - JP3_3
            - JP3_3C
            mosi:
            - JP3_4
            - JP3_4C
            sck:
            - JP3_2
            - JP3_2C
            ss:
            - JP1_6
            - JP1_6C
            - CONN1_4
          protocol: spi
          sck_gpio: 10
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 6
          status: documented
          variant: adafruit_qtpy_esp32c3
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
            - JP3_1
            - JP3_1C
            tx:
            - JP1_7
            - JP1_7C
          protocol: uart
          rx_gpio: 20
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 21
          variant: adafruit_qtpy_esp32c3
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 20.701
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        status: manufacturer_cad
        width: 17.78
      directory: parts\electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: usb_c
      form_factor: qt_py_esp32_c3
      gpio_summary:
        analog_candidates:
        - 0
        - 1
        - 3
        - 4
        automatic_firmware_enable: false
        exposed:
        - 0
        - 1
        - 3
        - 4
        - 5
        - 6
        - 7
        - 8
        - 10
        - 20
        - 21
        general_io_candidates:
        - 0
        - 1
        - 3
        - 4
        - 5
        - 6
        - 7
        - 8
        - 10
        - 20
        - 21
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
      mounting_coordinate_system:
        origin: pcb_bounding_box_centre
        units: mm
        view: top
        x_positive: right
        y_positive: up
      mounting_geometry_ready: false
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_radius_name: m2
      mounting_hole_radius_names: []
      mounting_hole_status: no_holes
      mounting_holes: []
      mounting_lift: 3
      mounting_research:
        board_revision: Adafruit QT Py ESP32-C3 product 5405; carrier geometry represented
          by the Adafruit-QT-Py-ESP32-C3-PCB board file at its only file commit 54bfbfa0a782edada3492682e2610269f18b1a11
          (2022-03-14). Adafruit notes regulator substitutions from 2022-07-07; no
          alternate carrier geometry is identified by the product source.
        board_size:
        - 17.78
        - 20.701
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'The exact EAGLE XML board uses mm. Parsed the complete layer-20
          outline: native bounds give 17.780 x 20.701 mm; native bounding-box centre
          is (8.890, 10.3505) mm. Retain quarter-turn 0: centred top-view coordinates
          are x = X_native - 8.890, y = Y_native - 10.3505, with +x right and +y toward
          the USB edge. Inspected all 34 drilled candidates with package and feature
          identity. X6:hole:1/2 (0.65 mm) and X6:pad:M1-M4 (0.60 mm plated) are USB-C
          receptacle mechanical anchors; JP1/JP3 pad 1-7 and 1C-7C (1.00 mm plated)
          are castellated electrical contacts. None are PCB mounting holes. No other
          drilled candidates exist in the complete board file, so the mounting pattern
          is empty.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: Adafruit product page identifies product ID 5405 as QT
          Py ESP32-C3 WiFi Dev Board with STEMMA QT. The manufacturer-linked Eagle
          repository README identifies its board CAD as the PCB files for that same
          product and links product 5405. The exact board file has one commit, 54bfbfa0a782edada3492682e2610269f18b1a11,
          and archived file bytes match the commit-pinned raw URL SHA-256.
        mounting_holes: []
        record_sha256: b2b1eafb4d3c18b5979b787bda7692fae0fc55aa730b5a4255cca0ac1467d23c
        research_file: source_file/electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 652776
          id: cad
          kind: manufacturer_cad
          local_file: reference/Adafruit QT Py ESP32-C3.brd
          locator: Adafruit manufacturer repository; only CAD file commit 54bfbfa0a782edada3492682e2610269f18b1a11,
            exact filename Adafruit QT Py ESP32-C3.brd; full board outline and all
            EAGLE drill candidates, XML EAGLE. Archived bytes SHA-256 verified equal
            to pinned raw URL.
          registered_at: '2026-11-06T17:40:35+00:00'
          sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
          url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/54bfbfa0a782edada3492682e2610269f18b1a11/Adafruit%20QT%20Py%20ESP32-C3.brd
        - bytes: 100820
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/adafruit_product_5405.html
          locator: Product ID 5405, QT Py ESP32-C3 WiFi Dev Board with STEMMA QT,
            product dimensions 22.0 Ãƒâ€” 17.8 mm and revision history. Retrieved
            2026-11-06; supports product/CAD identity.
          registered_at: '2026-11-06T17:40:36+00:00'
          sha256: 0a93a53d86111d1eee2ec34f869d5f8785dfe4c8cbd2518b3004cd3e010f0822
          url: https://www.adafruit.com/product/5405
        status: no_holes
      name: electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
      name_proper: Electronic Breakout Microcontroller Esp32 C3 Fn4 Qt Py Esp32 C3
        17 8 Mm Width 22 Mm Height 14 Pins Adafruit 5405
      name_readable: Adafruit QT Py ESP32-C3 (5405)
      name_space: electronic breakout microcontroller esp32 c3 fn4 qt py esp32 c3
        17 8 mm width 22 mm height 14 pins adafruit 5405
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 FN4 QT PY ESP32 C3
        17 8 MM WIDTH 22 MM HEIGHT 14 PINS ADAFRUIT 5405
      notes: []
      onboard_gpio_connections:
      - function: neopix
        gpio: 2
        source_id: cad_schematic
      - function: boot
        gpio: 9
        source_id: cad_schematic
      oobb_details: []
      part_number: '5405'
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        CONN1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CONN1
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
          x_mm: 0.6844
          y_mm: -5.2584
        CONN1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CONN1
          default_interface_roles: []
          direction: not_applicable
          drill_mm: null
          functions:
          - 3.3V
          - 3.3V
          gpio: null
          name: 3.3V
          number: '2'
          pad_kind: surface_pad
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 1.6844
          y_mm: -5.2584
        CONN1_3:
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
          connector: CONN1
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          drill_mm: null
          functions:
          - SDA
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          number: '3'
          pad_kind: surface_pad
          restrictions:
          - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude
            from lab analog controls.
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
          x_mm: 2.6844
          y_mm: -5.2584
        CONN1_4:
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
          connector: CONN1
          default_interface_roles:
          - interface: i2c
            signal: scl
          - interface: spi
            signal: ss
          direction: bidirectional
          drill_mm: null
          functions:
          - SCL
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          number: '4'
          pad_kind: surface_pad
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
          x_mm: 3.6844
          y_mm: -5.2584
        JP1_1:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A0
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A0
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
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -7.62
          y_mm: 7.62
        JP1_1C:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A0
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A0
          number: 1C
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
          x_mm: -8.89
          y_mm: 7.62
        JP1_2:
          adc_channel: 3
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A1
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A1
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
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -7.62
          y_mm: 5.08
        JP1_2C:
          adc_channel: 3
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A1
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A1
          number: 2C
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
          x_mm: -8.89
          y_mm: 5.08
        JP1_3:
          adc_channel: 1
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A2
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A2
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
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -7.62
          y_mm: 2.54
        JP1_3C:
          adc_channel: 1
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A2
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A2
          number: 3C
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
          x_mm: -8.89
          y_mm: 2.54
        JP1_4:
          adc_channel: 0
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A3
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3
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
          - analog
          source_id: cad
          surface: top
          type: gpio
          x_mm: -7.62
          y_mm: 0.0
        JP1_4C:
          adc_channel: 0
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - A3
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3
          number: 4C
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
          x_mm: -8.89
          y_mm: 0.0
        JP1_5:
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
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SDA
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          number: '5'
          pad_kind: through_hole
          restrictions:
          - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude
            from lab analog controls.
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
          x_mm: -7.62
          y_mm: -2.54
        JP1_5C:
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
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SDA
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          number: 5C
          pad_kind: through_hole
          restrictions:
          - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude
            from lab analog controls.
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
          x_mm: -8.89
          y_mm: -2.54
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
          - interface: i2c
            signal: scl
          - interface: spi
            signal: ss
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SCL
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          number: '6'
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
          x_mm: -7.62
          y_mm: -5.08
        JP1_6C:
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
          - interface: i2c
            signal: scl
          - interface: spi
            signal: ss
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SCL
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          number: 6C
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
          x_mm: -8.89
          y_mm: -5.08
        JP1_7:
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
          drill_mm: 1.0
          functions:
          - TX
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: TX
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
          source_id: cad
          surface: top
          type: gpio
          x_mm: -7.62
          y_mm: -7.62
        JP1_7C:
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
          drill_mm: 1.0
          functions:
          - TX
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: TX
          number: 7C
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
          x_mm: -8.89
          y_mm: -7.62
        JP3_1:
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
          - interface: uart
            signal: rx
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - RX
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: RX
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
          x_mm: 7.62
          y_mm: -7.62
        JP3_1C:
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
          - interface: uart
            signal: rx
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - RX
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: RX
          number: 1C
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
          x_mm: 8.89
          y_mm: -7.62
        JP3_2:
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
          - interface: spi
            signal: sck
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SCK
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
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
          x_mm: 7.62
          y_mm: -5.08
        JP3_2C:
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
          - interface: spi
            signal: sck
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - SCK
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
          number: 2C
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
          x_mm: 8.89
          y_mm: -5.08
        JP3_3:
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
          - interface: spi
            signal: miso
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - MISO
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          number: '3'
          pad_kind: through_hole
          restrictions:
          - Boot strapping pin; verify external levels at reset.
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
          x_mm: 7.62
          y_mm: -2.54
        JP3_3C:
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
          - interface: spi
            signal: miso
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - MISO
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          number: 3C
          pad_kind: through_hole
          restrictions:
          - Boot strapping pin; verify external levels at reset.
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
          x_mm: 8.89
          y_mm: -2.54
        JP3_4:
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
          - interface: spi
            signal: mosi
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - MOSI
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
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
          x_mm: 7.62
          y_mm: 0.0
        JP3_4C:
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
          - interface: spi
            signal: mosi
          direction: bidirectional
          drill_mm: 1.0
          functions:
          - MOSI
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
          number: 4C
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
          x_mm: 8.89
          y_mm: 0.0
        JP3_5:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - 3.3V
          - 3.3V
          gpio: null
          name: 3.3V
          number: '5'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 7.62
          y_mm: 2.54
        JP3_5C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - 3.3V
          - 3.3V
          gpio: null
          name: 3.3V
          number: 5C
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 8.89
          y_mm: 2.54
        JP3_6:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - GND
          - GND
          gpio: null
          name: GND
          number: '6'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: ground
          x_mm: 7.62
          y_mm: 5.08
        JP3_6C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - GND
          - GND
          gpio: null
          name: GND
          number: 6C
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: ground
          x_mm: 8.89
          y_mm: 5.08
        JP3_7:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - +5V
          - +5V
          gpio: null
          name: +5V
          number: '7'
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 7.62
          y_mm: 7.62
        JP3_7C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          drill_mm: 1.0
          functions:
          - +5V
          - +5V
          gpio: null
          name: +5V
          number: 7C
          pad_kind: through_hole
          restrictions: []
          signal_types: []
          source_id: cad
          surface: top
          type: power
          x_mm: 8.89
          y_mm: 7.62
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: qtpy_c3 manufacturer guide
        url: https://learn.adafruit.com/adafruit-qt-py-esp32-c3-wifi-dev-board/downloads
      - accessed: '2026-10-22'
        id: cad
        local_file: reference/Adafruit QT Py ESP32-C3.brd
        scope: Manufacturer CAD; see revision and product applicability notes
        sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
        title: cad
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/main/Adafruit%20QT%20Py%20ESP32-C3.brd
      - accessed: '2026-10-22'
        id: cad_schematic
        local_file: reference/Adafruit QT Py ESP32-C3.sch
        scope: Manufacturer CAD; see revision and product applicability notes
        sha256: af6d9edfde7492297091703b7d3273f6009b588ddf6af33ef4b78945db86df3d
        title: cad_schematic
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/main/Adafruit%20QT%20Py%20ESP32-C3.sch
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_adafruit_qtpy_esp32c3.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 3011ff25f1c4a1648c9322e43ba2db297c30d438c7d1034993b560347581b441
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/adafruit_qtpy_esp32c3/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: a8425cc2fd7ec019cce0b4ae2c15d119c008733aac20b4034d977126389a4966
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
      - bytes: 652776
        id: mounting_cad
        kind: manufacturer_cad
        local_file: reference/Adafruit QT Py ESP32-C3.brd
        locator: Adafruit manufacturer repository; only CAD file commit 54bfbfa0a782edada3492682e2610269f18b1a11,
          exact filename Adafruit QT Py ESP32-C3.brd; full board outline and all EAGLE
          drill candidates, XML EAGLE. Archived bytes SHA-256 verified equal to pinned
          raw URL.
        registered_at: '2026-11-06T17:40:35+00:00'
        sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/54bfbfa0a782edada3492682e2610269f18b1a11/Adafruit%20QT%20Py%20ESP32-C3.brd
      - bytes: 100820
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/adafruit_product_5405.html
        locator: Product ID 5405, QT Py ESP32-C3 WiFi Dev Board with STEMMA QT, product
          dimensions 22.0 Ãƒâ€” 17.8 mm and revision history. Retrieved 2026-11-06;
          supports product/CAD identity.
        registered_at: '2026-11-06T17:40:36+00:00'
        sha256: 0a93a53d86111d1eee2ec34f869d5f8785dfe4c8cbd2518b3004cd3e010f0822
        url: https://www.adafruit.com/product/5405
      svg_details:
        height: 20.701
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.78
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: adafruit
      taxonomy_15: '5405'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_c3_fn4
      taxonomy_5: qt_py_esp32_c3
      taxonomy_6: 17_8_mm_width_22_mm_height_14_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_c3_fn4
      type_3: qt_py_esp32_c3
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_c3_fn4_qt_py_esp32_c3_17_8_mm_width_22_mm_height_14_pins_adafruit_5405
part_number: '5405'
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  CONN1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CONN1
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
    x_mm: 0.6844
    y_mm: -5.2584
  CONN1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CONN1
    default_interface_roles: []
    direction: not_applicable
    drill_mm: null
    functions:
    - 3.3V
    - 3.3V
    gpio: null
    name: 3.3V
    number: '2'
    pad_kind: surface_pad
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 1.6844
    y_mm: -5.2584
  CONN1_3:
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
    connector: CONN1
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    drill_mm: null
    functions:
    - SDA
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    number: '3'
    pad_kind: surface_pad
    restrictions:
    - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude from
      lab analog controls.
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
    x_mm: 2.6844
    y_mm: -5.2584
  CONN1_4:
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
    connector: CONN1
    default_interface_roles:
    - interface: i2c
      signal: scl
    - interface: spi
      signal: ss
    direction: bidirectional
    drill_mm: null
    functions:
    - SCL
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    number: '4'
    pad_kind: surface_pad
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
    x_mm: 3.6844
    y_mm: -5.2584
  JP1_1:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A0
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A0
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
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -7.62
    y_mm: 7.62
  JP1_1C:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A0
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A0
    number: 1C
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
    x_mm: -8.89
    y_mm: 7.62
  JP1_2:
    adc_channel: 3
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A1
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A1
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
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -7.62
    y_mm: 5.08
  JP1_2C:
    adc_channel: 3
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A1
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A1
    number: 2C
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
    x_mm: -8.89
    y_mm: 5.08
  JP1_3:
    adc_channel: 1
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A2
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A2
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
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -7.62
    y_mm: 2.54
  JP1_3C:
    adc_channel: 1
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A2
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A2
    number: 3C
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
    x_mm: -8.89
    y_mm: 2.54
  JP1_4:
    adc_channel: 0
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A3
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3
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
    - analog
    source_id: cad
    surface: top
    type: gpio
    x_mm: -7.62
    y_mm: 0.0
  JP1_4C:
    adc_channel: 0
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - A3
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3
    number: 4C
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
    x_mm: -8.89
    y_mm: 0.0
  JP1_5:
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
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SDA
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    number: '5'
    pad_kind: through_hole
    restrictions:
    - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude from
      lab analog controls.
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
    x_mm: -7.62
    y_mm: -2.54
  JP1_5C:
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
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SDA
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    number: 5C
    pad_kind: through_hole
    restrictions:
    - ADC2 is not supported by ESP-IDF oneshot/continuous drivers on C3; exclude from
      lab analog controls.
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
    x_mm: -8.89
    y_mm: -2.54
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
    - interface: i2c
      signal: scl
    - interface: spi
      signal: ss
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SCL
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    number: '6'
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
    x_mm: -7.62
    y_mm: -5.08
  JP1_6C:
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
    - interface: i2c
      signal: scl
    - interface: spi
      signal: ss
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SCL
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    number: 6C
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
    x_mm: -8.89
    y_mm: -5.08
  JP1_7:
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
    drill_mm: 1.0
    functions:
    - TX
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: TX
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
    source_id: cad
    surface: top
    type: gpio
    x_mm: -7.62
    y_mm: -7.62
  JP1_7C:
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
    drill_mm: 1.0
    functions:
    - TX
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: TX
    number: 7C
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
    x_mm: -8.89
    y_mm: -7.62
  JP3_1:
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
    - interface: uart
      signal: rx
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - RX
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: RX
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
    x_mm: 7.62
    y_mm: -7.62
  JP3_1C:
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
    - interface: uart
      signal: rx
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - RX
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: RX
    number: 1C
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
    x_mm: 8.89
    y_mm: -7.62
  JP3_2:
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
    - interface: spi
      signal: sck
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SCK
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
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
    x_mm: 7.62
    y_mm: -5.08
  JP3_2C:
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
    - interface: spi
      signal: sck
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - SCK
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
    number: 2C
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
    x_mm: 8.89
    y_mm: -5.08
  JP3_3:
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
    - interface: spi
      signal: miso
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - MISO
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    number: '3'
    pad_kind: through_hole
    restrictions:
    - Boot strapping pin; verify external levels at reset.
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
    x_mm: 7.62
    y_mm: -2.54
  JP3_3C:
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
    - interface: spi
      signal: miso
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - MISO
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    number: 3C
    pad_kind: through_hole
    restrictions:
    - Boot strapping pin; verify external levels at reset.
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
    x_mm: 8.89
    y_mm: -2.54
  JP3_4:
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
    - interface: spi
      signal: mosi
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - MOSI
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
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
    x_mm: 7.62
    y_mm: 0.0
  JP3_4C:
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
    - interface: spi
      signal: mosi
    direction: bidirectional
    drill_mm: 1.0
    functions:
    - MOSI
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
    number: 4C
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
    x_mm: 8.89
    y_mm: 0.0
  JP3_5:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - 3.3V
    - 3.3V
    gpio: null
    name: 3.3V
    number: '5'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 7.62
    y_mm: 2.54
  JP3_5C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - 3.3V
    - 3.3V
    gpio: null
    name: 3.3V
    number: 5C
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 8.89
    y_mm: 2.54
  JP3_6:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - GND
    - GND
    gpio: null
    name: GND
    number: '6'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: ground
    x_mm: 7.62
    y_mm: 5.08
  JP3_6C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - GND
    - GND
    gpio: null
    name: GND
    number: 6C
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: ground
    x_mm: 8.89
    y_mm: 5.08
  JP3_7:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - +5V
    - +5V
    gpio: null
    name: +5V
    number: '7'
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 7.62
    y_mm: 7.62
  JP3_7C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    drill_mm: 1.0
    functions:
    - +5V
    - +5V
    gpio: null
    name: +5V
    number: 7C
    pad_kind: through_hole
    restrictions: []
    signal_types: []
    source_id: cad
    surface: top
    type: power
    x_mm: 8.89
    y_mm: 7.62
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32-c3_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: qtpy_c3 manufacturer guide
  url: https://learn.adafruit.com/adafruit-qt-py-esp32-c3-wifi-dev-board/downloads
- accessed: '2026-10-22'
  id: cad
  local_file: reference/Adafruit QT Py ESP32-C3.brd
  scope: Manufacturer CAD; see revision and product applicability notes
  sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
  title: cad
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/main/Adafruit%20QT%20Py%20ESP32-C3.brd
- accessed: '2026-10-22'
  id: cad_schematic
  local_file: reference/Adafruit QT Py ESP32-C3.sch
  scope: Manufacturer CAD; see revision and product applicability notes
  sha256: af6d9edfde7492297091703b7d3273f6009b588ddf6af33ef4b78945db86df3d
  title: cad_schematic
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/main/Adafruit%20QT%20Py%20ESP32-C3.sch
- id: interface_variant
  local_file: reference/interface_defaults/esp32_adafruit_qtpy_esp32c3.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 3011ff25f1c4a1648c9322e43ba2db297c30d438c7d1034993b560347581b441
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/adafruit_qtpy_esp32c3/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: a8425cc2fd7ec019cce0b4ae2c15d119c008733aac20b4034d977126389a4966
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
- bytes: 652776
  id: mounting_cad
  kind: manufacturer_cad
  local_file: reference/Adafruit QT Py ESP32-C3.brd
  locator: Adafruit manufacturer repository; only CAD file commit 54bfbfa0a782edada3492682e2610269f18b1a11,
    exact filename Adafruit QT Py ESP32-C3.brd; full board outline and all EAGLE drill
    candidates, XML EAGLE. Archived bytes SHA-256 verified equal to pinned raw URL.
  registered_at: '2026-11-06T17:40:35+00:00'
  sha256: 629effaf43d2b46e0b0d41e3e65eecc33b8e5d75da1336589cde89e68426bbe9
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-ESP32-C3-PCB/54bfbfa0a782edada3492682e2610269f18b1a11/Adafruit%20QT%20Py%20ESP32-C3.brd
- bytes: 100820
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/adafruit_product_5405.html
  locator: Product ID 5405, QT Py ESP32-C3 WiFi Dev Board with STEMMA QT, product
    dimensions 22.0 Ãƒâ€” 17.8 mm and revision history. Retrieved 2026-11-06; supports
    product/CAD identity.
  registered_at: '2026-11-06T17:40:36+00:00'
  sha256: 0a93a53d86111d1eee2ec34f869d5f8785dfe4c8cbd2518b3004cd3e010f0822
  url: https://www.adafruit.com/product/5405
svg_details:
  height: 20.701
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 17.78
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
taxonomy_15: '5405'
taxonomy_15_capital: '5405'
taxonomy_15_first_letter: '5'
taxonomy_15_first_letter_upper: '5'
taxonomy_15_length_1: '5'
taxonomy_15_length_2: '54'
taxonomy_15_length_3: '540'
taxonomy_15_length_4: '5405'
taxonomy_15_length_5: '5405'
taxonomy_15_upper: '5405'
taxonomy_15_upper_length_1: '5'
taxonomy_15_upper_length_2: '54'
taxonomy_15_upper_length_3: '540'
taxonomy_15_upper_length_4: '5405'
taxonomy_15_upper_length_5: '5405'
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
taxonomy_4: esp32_c3_fn4
taxonomy_4_capital: Esp32 C3 Fn4
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_C3_FN4
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: qt_py_esp32_c3
taxonomy_5_capital: Qt Py Esp32 C3
taxonomy_5_first_letter: q
taxonomy_5_first_letter_upper: Q
taxonomy_5_length_1: q
taxonomy_5_length_2: qt
taxonomy_5_length_3: qt_
taxonomy_5_length_4: qt_p
taxonomy_5_length_5: qt_py
taxonomy_5_upper: QT_PY_ESP32_C3
taxonomy_5_upper_length_1: Q
taxonomy_5_upper_length_2: QT
taxonomy_5_upper_length_3: QT_
taxonomy_5_upper_length_4: QT_P
taxonomy_5_upper_length_5: QT_PY
taxonomy_6: 17_8_mm_width_22_mm_height_14_pins
taxonomy_6_capital: 17.8 mm Width 22 mm Height 14 Pins
taxonomy_6_first_letter: '1'
taxonomy_6_first_letter_upper: '1'
taxonomy_6_length_1: '1'
taxonomy_6_length_2: '17'
taxonomy_6_length_3: '17_'
taxonomy_6_length_4: '17_8'
taxonomy_6_length_5: '17_8_'
taxonomy_6_upper: 17_8_MM_WIDTH_22_MM_HEIGHT_14_PINS
taxonomy_6_upper_length_1: '1'
taxonomy_6_upper_length_2: '17'
taxonomy_6_upper_length_3: '17_'
taxonomy_6_upper_length_4: '17_8'
taxonomy_6_upper_length_5: '17_8_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_c3_fn4
type_3: qt_py_esp32_c3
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
# Adafruit ESP32 c3 fn4 QT Py ESP32 c3

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Adafruit ESP32 c3 fn4 QT Py ESP32 c3 mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 58.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 29 × 58.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 44 × 28.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 58.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 44 × 58.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 44 × 43.98 × 3 mm | 1 | — |
| [Adafruit ESP32 c3 fn4 QT Py ESP32 c3](working.yaml) | Hardware | 17.8 × 22 mm | 1 | [3p9b7](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
