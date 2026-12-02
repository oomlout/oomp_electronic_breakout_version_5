<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30 Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30 Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4 |
| md5_6 | b56448 |
| md5_6_alpha | 72slk |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_c6_mini_1_n4 |
| taxonomy_5 | devkitm_1_30_pin |
| taxonomy_6 | 25_4_mm_width_53_65_mm_height_30_pins |
| taxonomy_14 | espressif |
| taxonomy_15 | esp32_c6_devkitm_1_n4 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: with_headers
bip_39_2_word_array:
- rely
- car
bip_39_2_word_no_space: relycar
bip_39_2_word_space: rely car
bip_39_2_word_underscore: rely_car
bip_39_3_word_array:
- rely
- car
- amazing
bip_39_3_word_no_space: relycaramazing
bip_39_3_word_space: rely car amazing
bip_39_3_word_underscore: rely_car_amazing
bip_39_full_array:
- rely
- car
- amazing
- skirt
- because
- link
- shallow
- snack
- battle
- shell
- crew
- chase
bip_39_full_no_space: relycaramazingskirtbecauselinkshallowsnackbattleshellcrewchase
bip_39_full_space: rely car amazing skirt because link shallow snack battle shell
  crew chase
bip_39_full_underscore: rely_car_amazing_skirt_because_link_shallow_snack_battle_shell_crew_chase
breakout_description: 25_4_mm_width_53_65_mm_height_30_pins
breakout_pcb_height: 48.26
breakout_pcb_width: 25.4
chip:
  family: esp32_c6
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_c6_mini_1_n4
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
connectors:
  J1:
    contact_count: 15
    pitch_mm: 2.54
    row_spacing_mm: 22.86
    source_id: board_guide
  J3:
    contact_count: 15
    pitch_mm: 2.54
    row_spacing_mm: 22.86
    source_id: board_guide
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
    notes:
    - Defaults apply when selecting this generic Arduino target; they do not establish
      a carrier-specific hardware convention.
    peripheral: null
    pin_keys:
      scl:
      - J3_5
      sda:
      - J3_4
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
    variant: esp32c6
    variant_scope: generic_target_selection
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 20
    mosi_gpio: 19
    notes:
    - Defaults apply when selecting this generic Arduino target; they do not establish
      a carrier-specific hardware convention.
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - J3_7
      mosi:
      - J3_8
      sck:
      - J3_6
      ss:
      - J3_9
    protocol: spi
    sck_gpio: 21
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 18
    status: documented
    variant: esp32c6
    variant_scope: generic_target_selection
  uart:
    api: null
    basis: framework_pin_aliases
    framework: arduino-esp32
    notes:
    - Defaults apply when selecting this generic Arduino target; they do not establish
      a carrier-specific hardware convention.
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    - TX/RX are board variant aliases. Pass the GPIOs explicitly to the selected HardwareSerial
      instance; no-argument pin selection can use SoC UART defaults instead.
    peripheral: null
    pin_keys:
      rx:
      - J3_3
      tx:
      - J3_2
    protocol: uart
    rx_gpio: 17
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 16
    variant: esp32c6
    variant_scope: generic_target_selection
dimensions_mm:
  assembled_height: null
  height: 48.26
  module_antenna_overhang_positive_y: 5.37
  pcb_thickness: null
  scope: carrier_pcb_excludes_module_antenna_and_usb_overhang
  source_id: mechanical
  status: manufacturer_drawing
  width: 25.4
directory: parts/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: dual_usb_c
form_factor: devkitm_1_30_pin
gpio_summary:
  analog_candidates:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  automatic_firmware_enable: false
  exposed:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
  - 12
  - 13
  - 14
  - 15
  - 16
  - 17
  - 18
  - 19
  - 20
  - 21
  - 22
  - 23
  general_io_candidates:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 5
  - 6
  - 7
  - 8
  - 9
  - 12
  - 13
  - 14
  - 15
  - 16
  - 17
  - 18
  - 19
  - 20
  - 21
  - 22
  - 23
id: electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
id_no_class: electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
id_no_size: electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
id_no_type: electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
manufacturer: espressif
md5: b564481f65513d043146681358accd13
md5_10: b564481f65
md5_10_upper: B564481F65
md5_5: b5644
md5_5_upper: B5644
md5_6: b56448
md5_6_alpha: 72slk
md5_6_alpha_upper: 72SLK
md5_6_upper: B56448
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
  board_revision: Espressif ESP32-C6-DevKitM-1 Rev 1.0 carrier; ordering variant ESP32-C6-DevKitM-1-N4
    with ESP32-C6-MINI-1, 4 MB flash. PCB layout title block
  board_size:
  - 25.4
  - 48.26
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'Use the manufacturer dimension drawing directly: 25.400 mm wide x 48.260
    mm high (Unit:mm), PCB outline excluding module antenna overhang and connector
    protrusion. The drawing is a top view with USB connectors at the bottom. Canonical
    coordinates are centred on the PCB bounding box: x = X_drawing - 12.700 mm; y
    = 24.130 mm - Y_drawing, so +x points right and +y points up/away from USB. Reviewed
    the complete five-page Rev 1.0 PCB Layout drawing across copper, silkscreen/assembly
    and composite sheets. Candidate drills are J1/J3 electrical header holes, J5 current-measurement
    header pads, and the USB/UART connector retention anchors identified by their
    locations and silkscreen; none is a PCB mounting hole. The carrier drawings show
    no dedicated board-mount pattern, so mounting_holes is explicitly empty.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: Espressif's ESP32-C6-DevKitM-1 user guide identifies the exact
    N4 orderable variant and links its PCB Layout and Dimensions drawings. The linked
    PCB Layout title block names ESP32-C6-DevKitM-1 Rev 1.0 (#38294); the archived
    dimensions drawing is the matching DevKitM-1 carrier outline.
  mounting_holes: []
  record_sha256: a97c987a7d11788363392887d56e9d7afc8ebf7c9381e88a2cc4a6e9fbf9d9e1
  research_file: source_file/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 1082002
    id: mechanical
    kind: manufacturer_drawing
    local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
    locator: 'One-page complete carrier dimensions drawing, full outline and feature
      placement (Unit:mm). PCB outline 25.400 x 48.260; top view, antenna overhang
      excluded. Review all depicted drills: side header and J5 electrical pads plus
      USB/UART connector retention anchors only; no dedicated board mounting holes.'
    registered_at: '2026-11-06T18:29:25+00:00'
    sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
    url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
  - bytes: 1591689
    id: pcb_layout
    kind: manufacturer_cad_drawing
    local_file: mounting_evidence/esp32-c6-devkitm-1-pcb-layout.pdf
    locator: 'Five-page Espressif PCB Layout drawing, title block #38294, ESP32-C6-DevKitM-1
      Rev 1.0, dated 2022-10-13. Pages 1-5 show full copper, silkscreen/assembly and
      composite. Review all drill candidates; visible round pads are J1/J3 header
      holes, J5 test-header pads and USB/UART receptacle retention anchors. No dedicated
      board mounting holes.'
    registered_at: '2026-11-06T18:29:32+00:00'
    sha256: 7882a364a008c486a6f42d159aac1f42c1c8cddf9ac260783c1710346b7ac4fe
    url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-pcb-layout.pdf
  - bytes: 39037
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/esp32-c6-devkitm-1-user-guide.html
    locator: 'ESP32-C6-DevKitM-1 guide: ordering table names exact ESP32-C6-DevKitM-1-N4
      with ESP32-C6-MINI-1, 4 MB; related documents link to the board PCB Layout and
      Dimensions; component descriptions identify both USB Type-C connector functions.'
    registered_at: '2026-11-06T18:29:38+00:00'
    sha256: 80dbd439e0b798ae7dffdf368830031fb9ac0490618914f27fd5e7b2544273c9
    url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
  status: no_holes
name: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30 Pin 25 4
  Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4
name_no_class: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30
  Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4
name_no_size: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30
  Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4
name_no_type: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30
  Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4
name_proper: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm 1 30 Pin
  25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm 1 N4
name_readable: Espressif ESP32-C6 DevKitM-1 N4
name_space: electronic breakout microcontroller esp32 c6 mini 1 n4 devkitm 1 30 pin
  25 4 mm width 53 65 mm height 30 pins espressif esp32 c6 devkitm 1 n4
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C6 MINI 1 N4 DEVKITM 1 30 PIN
  25 4 MM WIDTH 53 65 MM HEIGHT 30 PINS ESPRESSIF ESP32 C6 DEVKITM 1 N4
notes:
- Physical header contacts include supply, ground and reserved contacts; contact count
  is not GPIO count.
onboard_gpio_connections:
- function: addressable_rgb_led
  gpio: 8
  source_id: board_guide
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
        headers: with_headers
      breakout_description: 25_4_mm_width_53_65_mm_height_30_pins
      breakout_pcb_height: 48.26
      breakout_pcb_width: 25.4
      chip:
        family: esp32_c6
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_c6_mini_1_n4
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
      connectors:
        J1:
          contact_count: 15
          pitch_mm: 2.54
          row_spacing_mm: 22.86
          source_id: board_guide
        J3:
          contact_count: 15
          pitch_mm: 2.54
          row_spacing_mm: 22.86
          source_id: board_guide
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
          notes:
          - Defaults apply when selecting this generic Arduino target; they do not
            establish a carrier-specific hardware convention.
          peripheral: null
          pin_keys:
            scl:
            - J3_5
            sda:
            - J3_4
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
          variant: esp32c6
          variant_scope: generic_target_selection
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 20
          mosi_gpio: 19
          notes:
          - Defaults apply when selecting this generic Arduino target; they do not
            establish a carrier-specific hardware convention.
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - J3_7
            mosi:
            - J3_8
            sck:
            - J3_6
            ss:
            - J3_9
          protocol: spi
          sck_gpio: 21
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 18
          status: documented
          variant: esp32c6
          variant_scope: generic_target_selection
        uart:
          api: null
          basis: framework_pin_aliases
          framework: arduino-esp32
          notes:
          - Defaults apply when selecting this generic Arduino target; they do not
            establish a carrier-specific hardware convention.
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          - TX/RX are board variant aliases. Pass the GPIOs explicitly to the selected
            HardwareSerial instance; no-argument pin selection can use SoC UART defaults
            instead.
          peripheral: null
          pin_keys:
            rx:
            - J3_3
            tx:
            - J3_2
          protocol: uart
          rx_gpio: 17
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 16
          variant: esp32c6
          variant_scope: generic_target_selection
      dimensions_mm:
        assembled_height: null
        height: 48.26
        module_antenna_overhang_positive_y: 5.37
        pcb_thickness: null
        scope: carrier_pcb_excludes_module_antenna_and_usb_overhang
        source_id: mechanical
        status: manufacturer_drawing
        width: 25.4
      directory: parts\electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: dual_usb_c
      form_factor: devkitm_1_30_pin
      gpio_summary:
        analog_candidates:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 5
        - 6
        automatic_firmware_enable: false
        exposed:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 5
        - 6
        - 7
        - 8
        - 9
        - 12
        - 13
        - 14
        - 15
        - 16
        - 17
        - 18
        - 19
        - 20
        - 21
        - 22
        - 23
        general_io_candidates:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 5
        - 6
        - 7
        - 8
        - 9
        - 12
        - 13
        - 14
        - 15
        - 16
        - 17
        - 18
        - 19
        - 20
        - 21
        - 22
        - 23
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: espressif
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
        board_revision: Espressif ESP32-C6-DevKitM-1 Rev 1.0 carrier; ordering variant
          ESP32-C6-DevKitM-1-N4 with ESP32-C6-MINI-1, 4 MB flash. PCB layout title
          block
        board_size:
        - 25.4
        - 48.26
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'Use the manufacturer dimension drawing directly: 25.400 mm wide
          x 48.260 mm high (Unit:mm), PCB outline excluding module antenna overhang
          and connector protrusion. The drawing is a top view with USB connectors
          at the bottom. Canonical coordinates are centred on the PCB bounding box:
          x = X_drawing - 12.700 mm; y = 24.130 mm - Y_drawing, so +x points right
          and +y points up/away from USB. Reviewed the complete five-page Rev 1.0
          PCB Layout drawing across copper, silkscreen/assembly and composite sheets.
          Candidate drills are J1/J3 electrical header holes, J5 current-measurement
          header pads, and the USB/UART connector retention anchors identified by
          their locations and silkscreen; none is a PCB mounting hole. The carrier
          drawings show no dedicated board-mount pattern, so mounting_holes is explicitly
          empty.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: Espressif's ESP32-C6-DevKitM-1 user guide identifies the
          exact N4 orderable variant and links its PCB Layout and Dimensions drawings.
          The linked PCB Layout title block names ESP32-C6-DevKitM-1 Rev 1.0 (#38294);
          the archived dimensions drawing is the matching DevKitM-1 carrier outline.
        mounting_holes: []
        record_sha256: a97c987a7d11788363392887d56e9d7afc8ebf7c9381e88a2cc4a6e9fbf9d9e1
        research_file: source_file/electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 1082002
          id: mechanical
          kind: manufacturer_drawing
          local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
          locator: 'One-page complete carrier dimensions drawing, full outline and
            feature placement (Unit:mm). PCB outline 25.400 x 48.260; top view, antenna
            overhang excluded. Review all depicted drills: side header and J5 electrical
            pads plus USB/UART connector retention anchors only; no dedicated board
            mounting holes.'
          registered_at: '2026-11-06T18:29:25+00:00'
          sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
          url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
        - bytes: 1591689
          id: pcb_layout
          kind: manufacturer_cad_drawing
          local_file: mounting_evidence/esp32-c6-devkitm-1-pcb-layout.pdf
          locator: 'Five-page Espressif PCB Layout drawing, title block #38294, ESP32-C6-DevKitM-1
            Rev 1.0, dated 2022-10-13. Pages 1-5 show full copper, silkscreen/assembly
            and composite. Review all drill candidates; visible round pads are J1/J3
            header holes, J5 test-header pads and USB/UART receptacle retention anchors.
            No dedicated board mounting holes.'
          registered_at: '2026-11-06T18:29:32+00:00'
          sha256: 7882a364a008c486a6f42d159aac1f42c1c8cddf9ac260783c1710346b7ac4fe
          url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-pcb-layout.pdf
        - bytes: 39037
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/esp32-c6-devkitm-1-user-guide.html
          locator: 'ESP32-C6-DevKitM-1 guide: ordering table names exact ESP32-C6-DevKitM-1-N4
            with ESP32-C6-MINI-1, 4 MB; related documents link to the board PCB Layout
            and Dimensions; component descriptions identify both USB Type-C connector
            functions.'
          registered_at: '2026-11-06T18:29:38+00:00'
          sha256: 80dbd439e0b798ae7dffdf368830031fb9ac0490618914f27fd5e7b2544273c9
          url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
        status: no_holes
      name: electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
      name_proper: Electronic Breakout Microcontroller Esp32 C6 Mini 1 N4 Devkitm
        1 30 Pin 25 4 Mm Width 53 65 Mm Height 30 Pins Espressif Esp32 C6 Devkitm
        1 N4
      name_readable: Espressif ESP32-C6 DevKitM-1 N4
      name_space: electronic breakout microcontroller esp32 c6 mini 1 n4 devkitm 1
        30 pin 25 4 mm width 53 65 mm height 30 pins espressif esp32 c6 devkitm 1
        n4
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C6 MINI 1 N4 DEVKITM 1
        30 PIN 25 4 MM WIDTH 53 65 MM HEIGHT 30 PINS ESPRESSIF ESP32 C6 DEVKITM 1
        N4
      notes:
      - Physical header contacts include supply, ground and reserved contacts; contact
        count is not GPIO count.
      onboard_gpio_connections:
      - function: addressable_rgb_led
        gpio: 8
        source_id: board_guide
      oobb_details: []
      part_number: esp32_c6_devkitm_1_n4
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        J1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3.3 V power supply
          - 3V3
          gpio: null
          manufacturer_pin_type: P
          name: 3V3
          number: '1'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: 11.43
          y_mm: -22.86
        J1_10:
          adc_channel: 6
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - MTCK
          - GPIO6
          - LP_GPIO6
          - LP_I2C_SDA
          - ADC1_CH6
          - FSPICLK
          gpio: 6
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '6'
          number: '10'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: 0.0
        J1_11:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - MTDO
          - GPIO7
          - LP_GPIO7
          - LP_I2C_SCL
          - FSPID
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '7'
          number: '11'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: 2.54
        J1_12:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO14
          gpio: 14
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '14'
          number: '12'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: 5.08
        J1_13:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - G
          gpio: null
          manufacturer_pin_type: G
          name: G
          number: '13'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: 11.43
          y_mm: 7.62
        J1_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5 V power supply
          - 5V
          gpio: null
          manufacturer_pin_type: P
          name: 5V
          number: '14'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: 11.43
          y_mm: 10.16
        J1_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - G
          gpio: null
          manufacturer_pin_type: G
          name: G
          number: '15'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: 11.43
          y_mm: 12.7
        J1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 'High: Power up; Low: Power down.'
          - RST
          gpio: null
          manufacturer_pin_type: I
          name: RST
          number: '2'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: control
          x_mm: 11.43
          y_mm: -20.32
        J1_3:
          adc_channel: 2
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO2
          - LP_GPIO2
          - LP_UART_RTSN
          - ADC1_CH2
          - FSPIQ
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '2'
          number: '3'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -17.78
        J1_4:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO3
          - LP_GPIO3
          - LP_UART_CTSN
          - ADC1_CH3
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '3'
          number: '4'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -15.24
        J1_5:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - MTMS
          - GPIO4
          - LP_GPIO4
          - LP_UART_RXD
          - ADC1_CH4
          - FSPIHD
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '4'
          number: '5'
          position_source_id: mechanical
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
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -12.7
        J1_6:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - MTDI
          - GPIO5
          - LP_GPIO5
          - LP_UART_TXD
          - ADC1_CH5
          - FSPIWP
          gpio: 5
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '5'
          number: '6'
          position_source_id: mechanical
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
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -10.16
        J1_7:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO0
          - XTAL_32K_P
          - LP_GPIO0
          - LP_UART_DTRN
          - ADC1_CH0
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: 0/N
          number: '7'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -7.62
        J1_8:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO1
          - XTAL_32K_N
          - LP_GPIO1
          - LP_UART_DSRN
          - ADC1_CH1
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: 1/N
          number: '8'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -5.08
        J1_9:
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
          connector: J1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO8
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '8'
          number: '9'
          position_source_id: mechanical
          restrictions:
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: addressable_rgb_led'
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 11.43
          y_mm: -2.54
        J3_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - G
          gpio: null
          manufacturer_pin_type: G
          name: G
          number: '1'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: -11.43
          y_mm: -22.86
        J3_10:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO15
          gpio: 15
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '15'
          number: '10'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: 0.0
        J3_11:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO9
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '9'
          number: '11'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: 2.54
        J3_12:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - G
          gpio: null
          manufacturer_pin_type: G
          name: G
          number: '12'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: -11.43
          y_mm: 5.08
        J3_13:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO13
          - USB_D+
          gpio: 13
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '13'
          number: '13'
          position_source_id: mechanical
          restrictions:
          - 'USB D-/D+ function: GPIO use can disconnect native USB; check board routing.'
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: 7.62
        J3_14:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO12
          - USB_D-
          gpio: 12
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '12'
          number: '14'
          position_source_id: mechanical
          restrictions:
          - 'USB D-/D+ function: GPIO use can disconnect native USB; check board routing.'
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: 10.16
        J3_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - G
          gpio: null
          manufacturer_pin_type: G
          name: G
          number: '15'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: -11.43
          y_mm: 12.7
        J3_2:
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
          connector: J3
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - U0TXD
          - GPIO16
          - FSPICS0
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: TX
          number: '2'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -20.32
        J3_3:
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
          connector: J3
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions:
          - U0RXD
          - GPIO17
          - FSPICS1
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: RX
          number: '3'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -17.78
        J3_4:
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
          connector: J3
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions:
          - GPIO23
          - SDIO_DATA3
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '23'
          number: '4'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -15.24
        J3_5:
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
          connector: J3
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions:
          - GPIO22
          - SDIO_DATA2
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '22'
          number: '5'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -12.7
        J3_6:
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
          connector: J3
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions:
          - GPIO21
          - SDIO_DATA1
          - FSPICS5
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '21'
          number: '6'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -10.16
        J3_7:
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
          connector: J3
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions:
          - GPIO20
          - SDIO_DATA0
          - FSPICS4
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '20'
          number: '7'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -7.62
        J3_8:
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
          connector: J3
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - GPIO19
          - SDIO_CLK
          - FSPICS3
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '19'
          number: '8'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -5.08
        J3_9:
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
          connector: J3
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - GPIO18
          - SDIO_CMD
          - FSPICS2
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O/T
          name: '18'
          number: '9'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -11.43
          y_mm: -2.54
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: esp32-c6-devkitm-1 manufacturer guide
        url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
      - accessed: '2026-10-22'
        id: mechanical
        local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
        scope: Manufacturer mechanical for the stated revision
        sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
        title: ESP32-C6-DevKitM-1 Dimensions
        url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/esp32-c6-devkitm-1-schematics.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: 9155f51c915831829b85902731fa27086d8cd38373d575957365096bab7e4f2c
        title: ESP32-C6-DevKitM-1 Schematic
        url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-schematics.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_esp32c6.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 3347d2cce29f7f55fe7fe5ab773e9ae97e9b888811c2c531cbe5f692a979b3fd
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32c6/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: ec1e046d6b2d5d8b1d6b25072f60dc463d91873790ec5841fa3b24b95e527d27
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
      - bytes: 1082002
        id: mounting_mechanical
        kind: manufacturer_drawing
        local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
        locator: 'One-page complete carrier dimensions drawing, full outline and feature
          placement (Unit:mm). PCB outline 25.400 x 48.260; top view, antenna overhang
          excluded. Review all depicted drills: side header and J5 electrical pads
          plus USB/UART connector retention anchors only; no dedicated board mounting
          holes.'
        registered_at: '2026-11-06T18:29:25+00:00'
        sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
        url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
      - bytes: 1591689
        id: mounting_pcb_layout
        kind: manufacturer_cad_drawing
        local_file: mounting_evidence/esp32-c6-devkitm-1-pcb-layout.pdf
        locator: 'Five-page Espressif PCB Layout drawing, title block #38294, ESP32-C6-DevKitM-1
          Rev 1.0, dated 2022-10-13. Pages 1-5 show full copper, silkscreen/assembly
          and composite. Review all drill candidates; visible round pads are J1/J3
          header holes, J5 test-header pads and USB/UART receptacle retention anchors.
          No dedicated board mounting holes.'
        registered_at: '2026-11-06T18:29:32+00:00'
        sha256: 7882a364a008c486a6f42d159aac1f42c1c8cddf9ac260783c1710346b7ac4fe
        url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-pcb-layout.pdf
      - bytes: 39037
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/esp32-c6-devkitm-1-user-guide.html
        locator: 'ESP32-C6-DevKitM-1 guide: ordering table names exact ESP32-C6-DevKitM-1-N4
          with ESP32-C6-MINI-1, 4 MB; related documents link to the board PCB Layout
          and Dimensions; component descriptions identify both USB Type-C connector
          functions.'
        registered_at: '2026-11-06T18:29:38+00:00'
        sha256: 80dbd439e0b798ae7dffdf368830031fb9ac0490618914f27fd5e7b2544273c9
        url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
      svg_details:
        height: 48.26
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 25.4
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: espressif
      taxonomy_15: esp32_c6_devkitm_1_n4
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_c6_mini_1_n4
      taxonomy_5: devkitm_1_30_pin
      taxonomy_6: 25_4_mm_width_53_65_mm_height_30_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_c6_mini_1_n4
      type_3: devkitm_1_30_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_c6_mini_1_n4_devkitm_1_30_pin_25_4_mm_width_53_65_mm_height_30_pins_espressif_esp32_c6_devkitm_1_n4
part_number: esp32_c6_devkitm_1_n4
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  J1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3.3 V power supply
    - 3V3
    gpio: null
    manufacturer_pin_type: P
    name: 3V3
    number: '1'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: 11.43
    y_mm: -22.86
  J1_10:
    adc_channel: 6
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - MTCK
    - GPIO6
    - LP_GPIO6
    - LP_I2C_SDA
    - ADC1_CH6
    - FSPICLK
    gpio: 6
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '6'
    number: '10'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: 0.0
  J1_11:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - MTDO
    - GPIO7
    - LP_GPIO7
    - LP_I2C_SCL
    - FSPID
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '7'
    number: '11'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: 2.54
  J1_12:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO14
    gpio: 14
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '14'
    number: '12'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: 5.08
  J1_13:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - G
    gpio: null
    manufacturer_pin_type: G
    name: G
    number: '13'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: 11.43
    y_mm: 7.62
  J1_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5 V power supply
    - 5V
    gpio: null
    manufacturer_pin_type: P
    name: 5V
    number: '14'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: 11.43
    y_mm: 10.16
  J1_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - G
    gpio: null
    manufacturer_pin_type: G
    name: G
    number: '15'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: 11.43
    y_mm: 12.7
  J1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 'High: Power up; Low: Power down.'
    - RST
    gpio: null
    manufacturer_pin_type: I
    name: RST
    number: '2'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: control
    x_mm: 11.43
    y_mm: -20.32
  J1_3:
    adc_channel: 2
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO2
    - LP_GPIO2
    - LP_UART_RTSN
    - ADC1_CH2
    - FSPIQ
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '2'
    number: '3'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -17.78
  J1_4:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO3
    - LP_GPIO3
    - LP_UART_CTSN
    - ADC1_CH3
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '3'
    number: '4'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -15.24
  J1_5:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - MTMS
    - GPIO4
    - LP_GPIO4
    - LP_UART_RXD
    - ADC1_CH4
    - FSPIHD
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '4'
    number: '5'
    position_source_id: mechanical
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
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -12.7
  J1_6:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - MTDI
    - GPIO5
    - LP_GPIO5
    - LP_UART_TXD
    - ADC1_CH5
    - FSPIWP
    gpio: 5
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '5'
    number: '6'
    position_source_id: mechanical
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
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -10.16
  J1_7:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO0
    - XTAL_32K_P
    - LP_GPIO0
    - LP_UART_DTRN
    - ADC1_CH0
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: 0/N
    number: '7'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -7.62
  J1_8:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO1
    - XTAL_32K_N
    - LP_GPIO1
    - LP_UART_DSRN
    - ADC1_CH1
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: 1/N
    number: '8'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -5.08
  J1_9:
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
    connector: J1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO8
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '8'
    number: '9'
    position_source_id: mechanical
    restrictions:
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: addressable_rgb_led'
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 11.43
    y_mm: -2.54
  J3_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - G
    gpio: null
    manufacturer_pin_type: G
    name: G
    number: '1'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: -11.43
    y_mm: -22.86
  J3_10:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO15
    gpio: 15
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '15'
    number: '10'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: 0.0
  J3_11:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO9
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '9'
    number: '11'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: 2.54
  J3_12:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - G
    gpio: null
    manufacturer_pin_type: G
    name: G
    number: '12'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: -11.43
    y_mm: 5.08
  J3_13:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO13
    - USB_D+
    gpio: 13
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '13'
    number: '13'
    position_source_id: mechanical
    restrictions:
    - 'USB D-/D+ function: GPIO use can disconnect native USB; check board routing.'
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: 7.62
  J3_14:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO12
    - USB_D-
    gpio: 12
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '12'
    number: '14'
    position_source_id: mechanical
    restrictions:
    - 'USB D-/D+ function: GPIO use can disconnect native USB; check board routing.'
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: 10.16
  J3_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - G
    gpio: null
    manufacturer_pin_type: G
    name: G
    number: '15'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: -11.43
    y_mm: 12.7
  J3_2:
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
    connector: J3
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - U0TXD
    - GPIO16
    - FSPICS0
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: TX
    number: '2'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -20.32
  J3_3:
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
    connector: J3
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions:
    - U0RXD
    - GPIO17
    - FSPICS1
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: RX
    number: '3'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -17.78
  J3_4:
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
    connector: J3
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions:
    - GPIO23
    - SDIO_DATA3
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '23'
    number: '4'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -15.24
  J3_5:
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
    connector: J3
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions:
    - GPIO22
    - SDIO_DATA2
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '22'
    number: '5'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -12.7
  J3_6:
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
    connector: J3
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions:
    - GPIO21
    - SDIO_DATA1
    - FSPICS5
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '21'
    number: '6'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -10.16
  J3_7:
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
    connector: J3
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions:
    - GPIO20
    - SDIO_DATA0
    - FSPICS4
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '20'
    number: '7'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -7.62
  J3_8:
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
    connector: J3
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - GPIO19
    - SDIO_CLK
    - FSPICS3
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '19'
    number: '8'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -5.08
  J3_9:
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
    connector: J3
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - GPIO18
    - SDIO_CMD
    - FSPICS2
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O/T
    name: '18'
    number: '9'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -11.43
    y_mm: -2.54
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32-c6_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: esp32-c6-devkitm-1 manufacturer guide
  url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
- accessed: '2026-10-22'
  id: mechanical
  local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
  scope: Manufacturer mechanical for the stated revision
  sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
  title: ESP32-C6-DevKitM-1 Dimensions
  url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/esp32-c6-devkitm-1-schematics.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: 9155f51c915831829b85902731fa27086d8cd38373d575957365096bab7e4f2c
  title: ESP32-C6-DevKitM-1 Schematic
  url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-schematics.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_esp32c6.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 3347d2cce29f7f55fe7fe5ab773e9ae97e9b888811c2c531cbe5f692a979b3fd
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32c6/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: ec1e046d6b2d5d8b1d6b25072f60dc463d91873790ec5841fa3b24b95e527d27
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
- bytes: 1082002
  id: mounting_mechanical
  kind: manufacturer_drawing
  local_file: reference/esp32-c6-devkitm-1-dimensions.pdf
  locator: 'One-page complete carrier dimensions drawing, full outline and feature
    placement (Unit:mm). PCB outline 25.400 x 48.260; top view, antenna overhang excluded.
    Review all depicted drills: side header and J5 electrical pads plus USB/UART connector
    retention anchors only; no dedicated board mounting holes.'
  registered_at: '2026-11-06T18:29:25+00:00'
  sha256: b8c37ee9de83c565efb33c4b23a2b4106939fe8c278b4b6769b2c73dc6e816b0
  url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-dimensions.pdf
- bytes: 1591689
  id: mounting_pcb_layout
  kind: manufacturer_cad_drawing
  local_file: mounting_evidence/esp32-c6-devkitm-1-pcb-layout.pdf
  locator: 'Five-page Espressif PCB Layout drawing, title block #38294, ESP32-C6-DevKitM-1
    Rev 1.0, dated 2022-10-13. Pages 1-5 show full copper, silkscreen/assembly and
    composite. Review all drill candidates; visible round pads are J1/J3 header holes,
    J5 test-header pads and USB/UART receptacle retention anchors. No dedicated board
    mounting holes.'
  registered_at: '2026-11-06T18:29:32+00:00'
  sha256: 7882a364a008c486a6f42d159aac1f42c1c8cddf9ac260783c1710346b7ac4fe
  url: https://dl.espressif.com/dl/schematics/esp32-c6-devkitm-1-pcb-layout.pdf
- bytes: 39037
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/esp32-c6-devkitm-1-user-guide.html
  locator: 'ESP32-C6-DevKitM-1 guide: ordering table names exact ESP32-C6-DevKitM-1-N4
    with ESP32-C6-MINI-1, 4 MB; related documents link to the board PCB Layout and
    Dimensions; component descriptions identify both USB Type-C connector functions.'
  registered_at: '2026-11-06T18:29:38+00:00'
  sha256: 80dbd439e0b798ae7dffdf368830031fb9ac0490618914f27fd5e7b2544273c9
  url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32c6/esp32-c6-devkitm-1/user_guide.html
svg_details:
  height: 48.26
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 25.4
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: espressif
taxonomy_14_capital: Espressif
taxonomy_14_first_letter: e
taxonomy_14_first_letter_upper: E
taxonomy_14_length_1: e
taxonomy_14_length_2: es
taxonomy_14_length_3: esp
taxonomy_14_length_4: espr
taxonomy_14_length_5: espre
taxonomy_14_upper: ESPRESSIF
taxonomy_14_upper_length_1: E
taxonomy_14_upper_length_2: ES
taxonomy_14_upper_length_3: ESP
taxonomy_14_upper_length_4: ESPR
taxonomy_14_upper_length_5: ESPRE
taxonomy_15: esp32_c6_devkitm_1_n4
taxonomy_15_capital: Esp32 C6 Devkitm 1 N4
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_C6_DEVKITM_1_N4
taxonomy_15_upper_length_1: E
taxonomy_15_upper_length_2: ES
taxonomy_15_upper_length_3: ESP
taxonomy_15_upper_length_4: ESP3
taxonomy_15_upper_length_5: ESP32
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
taxonomy_4: esp32_c6_mini_1_n4
taxonomy_4_capital: Esp32 C6 Mini 1 N4
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_C6_MINI_1_N4
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: devkitm_1_30_pin
taxonomy_5_capital: Devkitm 1.30 Pin
taxonomy_5_first_letter: d
taxonomy_5_first_letter_upper: D
taxonomy_5_length_1: d
taxonomy_5_length_2: de
taxonomy_5_length_3: dev
taxonomy_5_length_4: devk
taxonomy_5_length_5: devki
taxonomy_5_upper: DEVKITM_1_30_PIN
taxonomy_5_upper_length_1: D
taxonomy_5_upper_length_2: DE
taxonomy_5_upper_length_3: DEV
taxonomy_5_upper_length_4: DEVK
taxonomy_5_upper_length_5: DEVKI
taxonomy_6: 25_4_mm_width_53_65_mm_height_30_pins
taxonomy_6_capital: 25.4 mm Width 53.65 mm Height 30 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '25'
taxonomy_6_length_3: '25_'
taxonomy_6_length_4: '25_4'
taxonomy_6_length_5: '25_4_'
taxonomy_6_upper: 25_4_MM_WIDTH_53_65_MM_HEIGHT_30_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '25'
taxonomy_6_upper_length_3: '25_'
taxonomy_6_upper_length_4: '25_4'
taxonomy_6_upper_length_5: '25_4_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_c6_mini_1_n4
type_3: devkitm_1_30_pin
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
# Espressif ESP32 c6 mini 1 n4 devkitm 1 30 pin

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Espressif ESP32 c6 mini 1 n4 devkitm 1 30 pin mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 31.4 × 88.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 45.2 × 59.63 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 45.2 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 45.2 × 88.98 × 3 mm | 1 | — |
| [Espressif ESP32 c6 mini 1 n4 devkitm 1 30 pin](working.yaml) | Hardware | 25.4 × 53.65 mm | 1 | [72slk](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
