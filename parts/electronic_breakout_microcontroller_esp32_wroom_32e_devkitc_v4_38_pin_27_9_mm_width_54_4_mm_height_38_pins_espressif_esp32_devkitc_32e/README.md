<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin 27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin 27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e |
| md5_6 | d5bcfb |
| md5_6_alpha | 8c8aj |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_wroom_32e |
| taxonomy_5 | devkitc_v4_38_pin |
| taxonomy_6 | 27_9_mm_width_54_4_mm_height_38_pins |
| taxonomy_14 | espressif |
| taxonomy_15 | esp32_devkitc_32e |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: with_headers
bip_39_2_word_array:
- stick
- treat
bip_39_2_word_no_space: sticktreat
bip_39_2_word_space: stick treat
bip_39_2_word_underscore: stick_treat
bip_39_3_word_array:
- stick
- treat
- service
bip_39_3_word_no_space: sticktreatservice
bip_39_3_word_space: stick treat service
bip_39_3_word_underscore: stick_treat_service
bip_39_full_array:
- stick
- treat
- service
- doctor
- now
- cruise
- emerge
- enemy
- host
- wage
- release
- crush
bip_39_full_no_space: sticktreatservicedoctornowcruiseemergeenemyhostwagereleasecrush
bip_39_full_space: stick treat service doctor now cruise emerge enemy host wage release
  crush
bip_39_full_underscore: stick_treat_service_doctor_now_cruise_emerge_enemy_host_wage_release_crush
breakout_description: 27_9_mm_width_54_4_mm_height_38_pins
breakout_pcb_height: 48.26
breakout_pcb_width: 27.94
chip:
  family: esp32
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_wroom_32e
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
connectors:
  J2:
    contact_count: 19
    pitch_mm: 2.54
    row_spacing_mm: 25.4
    source_id: board_guide
  J3:
    contact_count: 19
    pitch_mm: 2.54
    row_spacing_mm: 25.4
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
      - J3_3
      sda:
      - J3_6
    protocol: i2c
    scl_gpio: 22
    sda_gpio: 21
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: esp32
    variant_scope: generic_target_selection
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 19
    mosi_gpio: 23
    notes:
    - Defaults apply when selecting this generic Arduino target; they do not establish
      a carrier-specific hardware convention.
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - J3_8
      mosi:
      - J3_2
      sck:
      - J3_9
      ss:
      - J3_10
    protocol: spi
    sck_gpio: 18
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 5
    status: documented
    variant: esp32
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
      - J3_5
      tx:
      - J3_4
    protocol: uart
    rx_gpio: 3
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 1
    variant: esp32
    variant_scope: generic_target_selection
dimensions_mm:
  assembled_height: null
  height: 48.26
  module_antenna_overhang_positive_y: 6.04
  pcb_thickness: null
  scope: carrier_pcb_excludes_module_antenna_and_usb_overhang
  source_id: mechanical
  status: manufacturer_drawing
  width: 27.94
directory: parts/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: micro_usb_b
form_factor: devkitc_v4_38_pin
gpio_summary:
  analog_candidates:
  - 0
  - 2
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
  - 34
  - 35
  - 36
  - 39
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
  - 10
  - 11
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
  - 34
  - 35
  - 36
  - 39
  general_io_candidates:
  - 0
  - 1
  - 2
  - 3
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
  - 34
  - 35
  - 36
  - 39
id: electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
id_no_class: electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
id_no_size: electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
id_no_type: electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
manufacturer: espressif
md5: d5bcfb10a0297269522a4f6e1ec6d49a
md5_10: d5bcfb10a0
md5_10_upper: D5BCFB10A0
md5_5: d5bcf
md5_5_upper: D5BCF
md5_6: d5bcfb
md5_6_alpha: 8c8aj
md5_6_alpha_upper: 8C8AJ
md5_6_upper: D5BCFB
memory:
  external_flash_bytes: null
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
  board_revision: Espressif ESP32-DevKitC V4, ESP32-DevKitC-32E variant with ESP32-WROOM-32E;
    carrier revision explicitly identified as V4 by manufacturer.
  board_size:
  - 27.94
  - 48.26
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: The official ESP32-DevKitC V4 dimension drawing states the bare carrier
    PCB outline is 27.94 mm wide × 48.26 mm high. Dimensions are recorded as width,
    height in mm. The drawing is top view with the RF antenna/module end at the top
    and Micro-USB connector at the bottom; canonical x points right and y points up,
    so the drawing maps directly to the centred top-view frame with origin at (13.97,
    24.13) mm from its lower-left PCB bound, with no axis swap, rotation, or reflection.
    Reviewed the complete manufacturer dimension sheet and all six pages of the manufacturer
    V4 PCB layout, including the drill depiction. The 38 large through holes are the
    two 19-pin I/O header rows, the four oblong USB receptacle shell anchors are connector
    retention features, the adjacent small drills are USB connector contacts, and
    the other small plated drills are circuit vias/components. None is a board mounting
    hole; the complete carrier drawing and layout show no designated board mounting
    pattern.
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: Espressif’s ESP32-DevKitC V4 user guide names the V4 carrier
    and its ordering table maps ESP32-DevKitC-32E to ESP32-WROOM-32E. The archived
    V4 dimension drawing and six-page V4 PCB layout are both linked by that manufacturer
    guide.
  mounting_holes: []
  record_sha256: ae890e7d91d187fa81bb9c7e745d0e648a82fe054f610a4fa0a3883b70b1e058
  research_file: source_file/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 901070
    id: dimensions
    kind: manufacturer_drawing
    local_file: reference/esp32_devkitc_v4_dimensions.pdf
    locator: Official ESP32-DevKitC V4 dimension drawing, full page reviewed; carrier
      outline 27.94 × 48.26 mm; reviewed header drills and USB connector features,
      no designated board mounting holes.
    registered_at: '2026-11-06T16:48:09+00:00'
    sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
    url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
  - bytes: 37917
    id: guide
    kind: manufacturer_product
    local_file: mounting_evidence/esp32_devkitc_v4_user_guide.html
    locator: ESP32-DevKitC V4 overview and ordering information table identifying
      ESP32-DevKitC-32E with ESP32-WROOM-32E.
    registered_at: '2026-11-06T16:48:10+00:00'
    sha256: aa679945195168ac61ab9f6d6e4a81b5dec32f1359446ba8046d6c456360776e
    url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
  - bytes: 745906
    id: layout
    kind: manufacturer_drawing
    local_file: mounting_evidence/esp32_devkitc_v4_pcb_layout.pdf
    locator: 'Official complete six-page V4 PCB layout including copper, mask, silkscreen
      and drill layers. Reviewed all pages: 38 edge header drills and USB connector
      anchors/signal drills; no board mounting pattern.'
    registered_at: '2026-11-06T16:48:10+00:00'
    sha256: ae7473227cb26713534e70f311ad33b6c7b0a3a250bc2d99d31328456a7c967c
    url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf
  status: no_holes
name: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin 27 9 Mm
  Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
name_no_class: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin
  27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
name_no_size: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin
  27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
name_no_type: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin
  27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4 38 Pin
  27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
name_readable: Espressif ESP32 DevKitC-32E V4
name_space: electronic breakout microcontroller esp32 wroom 32e devkitc v4 38 pin
  27 9 mm width 54 4 mm height 38 pins espressif esp32 devkitc 32e
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32E DEVKITC V4 38 PIN
  27 9 MM WIDTH 54 4 MM HEIGHT 38 PINS ESPRESSIF ESP32 DEVKITC 32E
notes:
- Physical header contacts include supply, ground and reserved contacts; contact count
  is not GPIO count.
onboard_gpio_connections: []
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
      breakout_description: 27_9_mm_width_54_4_mm_height_38_pins
      breakout_pcb_height: 48.26
      breakout_pcb_width: 27.94
      chip:
        family: esp32
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_wroom_32e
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
      connectors:
        J2:
          contact_count: 19
          pitch_mm: 2.54
          row_spacing_mm: 25.4
          source_id: board_guide
        J3:
          contact_count: 19
          pitch_mm: 2.54
          row_spacing_mm: 25.4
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
            - J3_3
            sda:
            - J3_6
          protocol: i2c
          scl_gpio: 22
          sda_gpio: 21
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: esp32
          variant_scope: generic_target_selection
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 19
          mosi_gpio: 23
          notes:
          - Defaults apply when selecting this generic Arduino target; they do not
            establish a carrier-specific hardware convention.
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - J3_8
            mosi:
            - J3_2
            sck:
            - J3_9
            ss:
            - J3_10
          protocol: spi
          sck_gpio: 18
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 5
          status: documented
          variant: esp32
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
            - J3_5
            tx:
            - J3_4
          protocol: uart
          rx_gpio: 3
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 1
          variant: esp32
          variant_scope: generic_target_selection
      dimensions_mm:
        assembled_height: null
        height: 48.26
        module_antenna_overhang_positive_y: 6.04
        pcb_thickness: null
        scope: carrier_pcb_excludes_module_antenna_and_usb_overhang
        source_id: mechanical
        status: manufacturer_drawing
        width: 27.94
      directory: parts\electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: micro_usb_b
      form_factor: devkitc_v4_38_pin
      gpio_summary:
        analog_candidates:
        - 0
        - 2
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
        - 34
        - 35
        - 36
        - 39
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
        - 10
        - 11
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
        - 34
        - 35
        - 36
        - 39
        general_io_candidates:
        - 0
        - 1
        - 2
        - 3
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
        - 34
        - 35
        - 36
        - 39
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: espressif
      memory:
        external_flash_bytes: null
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
        board_revision: Espressif ESP32-DevKitC V4, ESP32-DevKitC-32E variant with
          ESP32-WROOM-32E; carrier revision explicitly identified as V4 by manufacturer.
        board_size:
        - 27.94
        - 48.26
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: The official ESP32-DevKitC V4 dimension drawing states the bare
          carrier PCB outline is 27.94 mm wide × 48.26 mm high. Dimensions are recorded
          as width, height in mm. The drawing is top view with the RF antenna/module
          end at the top and Micro-USB connector at the bottom; canonical x points
          right and y points up, so the drawing maps directly to the centred top-view
          frame with origin at (13.97, 24.13) mm from its lower-left PCB bound, with
          no axis swap, rotation, or reflection. Reviewed the complete manufacturer
          dimension sheet and all six pages of the manufacturer V4 PCB layout, including
          the drill depiction. The 38 large through holes are the two 19-pin I/O header
          rows, the four oblong USB receptacle shell anchors are connector retention
          features, the adjacent small drills are USB connector contacts, and the
          other small plated drills are circuit vias/components. None is a board mounting
          hole; the complete carrier drawing and layout show no designated board mounting
          pattern.
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: Espressif’s ESP32-DevKitC V4 user guide names the V4 carrier
          and its ordering table maps ESP32-DevKitC-32E to ESP32-WROOM-32E. The archived
          V4 dimension drawing and six-page V4 PCB layout are both linked by that
          manufacturer guide.
        mounting_holes: []
        record_sha256: ae890e7d91d187fa81bb9c7e745d0e648a82fe054f610a4fa0a3883b70b1e058
        research_file: source_file/electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 901070
          id: dimensions
          kind: manufacturer_drawing
          local_file: reference/esp32_devkitc_v4_dimensions.pdf
          locator: Official ESP32-DevKitC V4 dimension drawing, full page reviewed;
            carrier outline 27.94 × 48.26 mm; reviewed header drills and USB connector
            features, no designated board mounting holes.
          registered_at: '2026-11-06T16:48:09+00:00'
          sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
          url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
        - bytes: 37917
          id: guide
          kind: manufacturer_product
          local_file: mounting_evidence/esp32_devkitc_v4_user_guide.html
          locator: ESP32-DevKitC V4 overview and ordering information table identifying
            ESP32-DevKitC-32E with ESP32-WROOM-32E.
          registered_at: '2026-11-06T16:48:10+00:00'
          sha256: aa679945195168ac61ab9f6d6e4a81b5dec32f1359446ba8046d6c456360776e
          url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
        - bytes: 745906
          id: layout
          kind: manufacturer_drawing
          local_file: mounting_evidence/esp32_devkitc_v4_pcb_layout.pdf
          locator: 'Official complete six-page V4 PCB layout including copper, mask,
            silkscreen and drill layers. Reviewed all pages: 38 edge header drills
            and USB connector anchors/signal drills; no board mounting pattern.'
          registered_at: '2026-11-06T16:48:10+00:00'
          sha256: ae7473227cb26713534e70f311ad33b6c7b0a3a250bc2d99d31328456a7c967c
          url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf
        status: no_holes
      name: electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
      name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32E Devkitc V4
        38 Pin 27 9 Mm Width 54 4 Mm Height 38 Pins Espressif Esp32 Devkitc 32E
      name_readable: Espressif ESP32 DevKitC-32E V4
      name_space: electronic breakout microcontroller esp32 wroom 32e devkitc v4 38
        pin 27 9 mm width 54 4 mm height 38 pins espressif esp32 devkitc 32e
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32E DEVKITC V4 38
        PIN 27 9 MM WIDTH 54 4 MM HEIGHT 38 PINS ESPRESSIF ESP32 DEVKITC 32E
      notes:
      - Physical header contacts include supply, ground and reserved contacts; contact
        count is not GPIO count.
      onboard_gpio_connections: []
      oobb_details: []
      part_number: esp32_devkitc_32e
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        J2_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J2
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
          x_mm: 12.7
          y_mm: -22.86
        J2_10:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO26
          - ADC2_CH9
          - DAC_2
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO26
          number: '10'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: 0.0
        J2_11:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO27
          - ADC2_CH7
          - TOUCH_CH7
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO27
          number: '11'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: 2.54
        J2_12:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO14
          - ADC2_CH6
          - TOUCH_CH6
          - MTMS
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO14
          number: '12'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: 5.08
        J2_13:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO12
          - ADC2_CH5
          - TOUCH_CH5
          - MTDI
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO12
          number: '13'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: 7.62
        J2_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - Ground
          - GND
          gpio: null
          manufacturer_pin_type: G
          name: GND
          number: '14'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: 12.7
          y_mm: 10.16
        J2_15:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO13
          - ADC2_CH4
          - TOUCH_CH4
          - MTCK
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO13
          number: '15'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: 12.7
        J2_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO9
          - D2
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: D2
          number: '16'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: 12.7
          y_mm: 15.24
        J2_17:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO10
          - D3
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: D3
          number: '17'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: 12.7
          y_mm: 17.78
        J2_18:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO11
          - CMD
          gpio: 11
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: CMD
          number: '18'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: 12.7
          y_mm: 20.32
        J2_19:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5 V power supply
          - 5V
          gpio: null
          manufacturer_pin_type: P
          name: 5V
          number: '19'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: 12.7
          y_mm: 22.86
        J2_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - CHIP_PU
          - Reset
          - EN
          gpio: null
          manufacturer_pin_type: I
          name: EN
          number: '2'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: control
          x_mm: 12.7
          y_mm: -20.32
        J2_3:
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
          connector: J2
          default_interface_roles: []
          direction: input
          functions:
          - GPIO36
          - ADC1_CH0
          - S_VP
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: VP
          number: '3'
          position_source_id: mechanical
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: -17.78
        J2_4:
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
          connector: J2
          default_interface_roles: []
          direction: input
          functions:
          - GPIO39
          - ADC1_CH3
          - S_VN
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: VN
          number: '4'
          position_source_id: mechanical
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: -15.24
        J2_5:
          adc_channel: 6
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: input
          functions:
          - GPIO34
          - ADC1_CH6
          - VDET_1
          gpio: 34
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO34
          number: '5'
          position_source_id: mechanical
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: -12.7
        J2_6:
          adc_channel: 7
          adc_unit: 1
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: null
          connector: J2
          default_interface_roles: []
          direction: input
          functions:
          - GPIO35
          - ADC1_CH7
          - VDET_2
          gpio: 35
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO35
          number: '6'
          position_source_id: mechanical
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
          y_mm: -10.16
        J2_7:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO32
          - ADC1_CH4
          - TOUCH_CH9
          - XTAL_32K_P
          gpio: 32
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO32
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
          x_mm: 12.7
          y_mm: -7.62
        J2_8:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO33
          - ADC1_CH5
          - TOUCH_CH8
          - XTAL_32K_N
          gpio: 33
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO33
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
          x_mm: 12.7
          y_mm: -5.08
        J2_9:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO25
          - ADC2_CH8
          - DAC_1
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO25
          number: '9'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: 12.7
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
          - GND
          gpio: null
          manufacturer_pin_type: G
          name: GND
          number: '1'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: -12.7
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
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - GPIO5
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO5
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
          x_mm: -12.7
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
          - GPIO17
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO17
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
          x_mm: -12.7
          y_mm: 2.54
        J3_12:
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
          - GPIO16
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO16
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
          x_mm: -12.7
          y_mm: 5.08
        J3_13:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO4
          - ADC2_CH0
          - TOUCH_CH0
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO4
          number: '13'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -12.7
          y_mm: 7.62
        J3_14:
          adc_channel: 1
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO0
          - ADC2_CH1
          - TOUCH_CH1
          - Boot
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO0
          number: '14'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -12.7
          y_mm: 10.16
        J3_15:
          adc_channel: 2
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO2
          - ADC2_CH2
          - TOUCH_CH2
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO2
          number: '15'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -12.7
          y_mm: 12.7
        J3_16:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO15
          - ADC2_CH3
          - TOUCH_CH3
          - MTDO
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO15
          number: '16'
          position_source_id: mechanical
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: -12.7
          y_mm: 15.24
        J3_17:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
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
          - GPIO8
          - D1
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: D1
          number: '17'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: -12.7
          y_mm: 17.78
        J3_18:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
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
          - GPIO7
          - D0
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: D0
          number: '18'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: -12.7
          y_mm: 20.32
        J3_19:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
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
          - GPIO6
          - CLK
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: CLK
          number: '19'
          position_source_id: mechanical
          restrictions:
          - Connected to flash; do not use as application GPIO.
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
          x_mm: -12.7
          y_mm: 22.86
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
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - GPIO23
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO23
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
          x_mm: -12.7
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
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions:
          - GPIO22
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO22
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
          x_mm: -12.7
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
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - GPIO1
          - U0TXD
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: TX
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
          x_mm: -12.7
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
          - interface: uart
            signal: rx
          direction: bidirectional
          functions:
          - GPIO3
          - U0RXD
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: RX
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
          x_mm: -12.7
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
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions:
          - GPIO21
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO21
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
          x_mm: -12.7
          y_mm: -10.16
        J3_7:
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
          - GND
          gpio: null
          manufacturer_pin_type: G
          name: GND
          number: '7'
          position_source_id: mechanical
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: -12.7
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
            signal: miso
          direction: bidirectional
          functions:
          - GPIO19
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO19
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
          x_mm: -12.7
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
            signal: sck
          direction: bidirectional
          functions:
          - GPIO18
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO18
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
          x_mm: -12.7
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: esp32-devkitc manufacturer guide
        url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
      - accessed: '2026-10-22'
        id: mechanical
        local_file: reference/esp32_devkitc_v4_dimensions.pdf
        scope: Manufacturer mechanical for the stated revision
        sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
        title: ESP32-DevKitC V4 Dimensions
        url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/esp32_devkitc_v4_sch.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: ea500de5a3bfa97633f32ddb88fabd2d680637225190ea9c3f81e91b7d8bb7f6
        title: ESP32-DevKitC V4 Schematics
        url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_sch.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_esp32.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 133dd74f0d5edb9cd047e2578216d638fb80eba5738bd890aaf8d14374cbc261
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 860ecb9aaacee8b3b9179b074faf380e72fdf15332efed0ed872eba678b93575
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
      - bytes: 901070
        id: mounting_dimensions
        kind: manufacturer_drawing
        local_file: reference/esp32_devkitc_v4_dimensions.pdf
        locator: Official ESP32-DevKitC V4 dimension drawing, full page reviewed;
          carrier outline 27.94 × 48.26 mm; reviewed header drills and USB connector
          features, no designated board mounting holes.
        registered_at: '2026-11-06T16:48:09+00:00'
        sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
        url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
      - bytes: 37917
        id: mounting_guide
        kind: manufacturer_product
        local_file: mounting_evidence/esp32_devkitc_v4_user_guide.html
        locator: ESP32-DevKitC V4 overview and ordering information table identifying
          ESP32-DevKitC-32E with ESP32-WROOM-32E.
        registered_at: '2026-11-06T16:48:10+00:00'
        sha256: aa679945195168ac61ab9f6d6e4a81b5dec32f1359446ba8046d6c456360776e
        url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
      - bytes: 745906
        id: mounting_layout
        kind: manufacturer_drawing
        local_file: mounting_evidence/esp32_devkitc_v4_pcb_layout.pdf
        locator: 'Official complete six-page V4 PCB layout including copper, mask,
          silkscreen and drill layers. Reviewed all pages: 38 edge header drills and
          USB connector anchors/signal drills; no board mounting pattern.'
        registered_at: '2026-11-06T16:48:10+00:00'
        sha256: ae7473227cb26713534e70f311ad33b6c7b0a3a250bc2d99d31328456a7c967c
        url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf
      svg_details:
        height: 48.26
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 27.94
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: espressif
      taxonomy_15: esp32_devkitc_32e
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_wroom_32e
      taxonomy_5: devkitc_v4_38_pin
      taxonomy_6: 27_9_mm_width_54_4_mm_height_38_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_wroom_32e
      type_3: devkitc_v4_38_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_wroom_32e_devkitc_v4_38_pin_27_9_mm_width_54_4_mm_height_38_pins_espressif_esp32_devkitc_32e
part_number: esp32_devkitc_32e
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  J2_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J2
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
    x_mm: 12.7
    y_mm: -22.86
  J2_10:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO26
    - ADC2_CH9
    - DAC_2
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO26
    number: '10'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: 0.0
  J2_11:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO27
    - ADC2_CH7
    - TOUCH_CH7
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO27
    number: '11'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: 2.54
  J2_12:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO14
    - ADC2_CH6
    - TOUCH_CH6
    - MTMS
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO14
    number: '12'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: 5.08
  J2_13:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO12
    - ADC2_CH5
    - TOUCH_CH5
    - MTDI
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO12
    number: '13'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: 7.62
  J2_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - Ground
    - GND
    gpio: null
    manufacturer_pin_type: G
    name: GND
    number: '14'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: 12.7
    y_mm: 10.16
  J2_15:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO13
    - ADC2_CH4
    - TOUCH_CH4
    - MTCK
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO13
    number: '15'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: 12.7
  J2_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO9
    - D2
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: D2
    number: '16'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: 12.7
    y_mm: 15.24
  J2_17:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO10
    - D3
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: D3
    number: '17'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: 12.7
    y_mm: 17.78
  J2_18:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO11
    - CMD
    gpio: 11
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: CMD
    number: '18'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: 12.7
    y_mm: 20.32
  J2_19:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5 V power supply
    - 5V
    gpio: null
    manufacturer_pin_type: P
    name: 5V
    number: '19'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: 12.7
    y_mm: 22.86
  J2_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - CHIP_PU
    - Reset
    - EN
    gpio: null
    manufacturer_pin_type: I
    name: EN
    number: '2'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: control
    x_mm: 12.7
    y_mm: -20.32
  J2_3:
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
    connector: J2
    default_interface_roles: []
    direction: input
    functions:
    - GPIO36
    - ADC1_CH0
    - S_VP
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: VP
    number: '3'
    position_source_id: mechanical
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: -17.78
  J2_4:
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
    connector: J2
    default_interface_roles: []
    direction: input
    functions:
    - GPIO39
    - ADC1_CH3
    - S_VN
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: VN
    number: '4'
    position_source_id: mechanical
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: -15.24
  J2_5:
    adc_channel: 6
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: input
    functions:
    - GPIO34
    - ADC1_CH6
    - VDET_1
    gpio: 34
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO34
    number: '5'
    position_source_id: mechanical
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: -12.7
  J2_6:
    adc_channel: 7
    adc_unit: 1
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: null
    connector: J2
    default_interface_roles: []
    direction: input
    functions:
    - GPIO35
    - ADC1_CH7
    - VDET_2
    gpio: 35
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO35
    number: '6'
    position_source_id: mechanical
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
    y_mm: -10.16
  J2_7:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO32
    - ADC1_CH4
    - TOUCH_CH9
    - XTAL_32K_P
    gpio: 32
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO32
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
    x_mm: 12.7
    y_mm: -7.62
  J2_8:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO33
    - ADC1_CH5
    - TOUCH_CH8
    - XTAL_32K_N
    gpio: 33
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO33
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
    x_mm: 12.7
    y_mm: -5.08
  J2_9:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO25
    - ADC2_CH8
    - DAC_1
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO25
    number: '9'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: 12.7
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
    - GND
    gpio: null
    manufacturer_pin_type: G
    name: GND
    number: '1'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: -12.7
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
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - GPIO5
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO5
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
    x_mm: -12.7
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
    - GPIO17
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO17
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
    x_mm: -12.7
    y_mm: 2.54
  J3_12:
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
    - GPIO16
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO16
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
    x_mm: -12.7
    y_mm: 5.08
  J3_13:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO4
    - ADC2_CH0
    - TOUCH_CH0
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO4
    number: '13'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -12.7
    y_mm: 7.62
  J3_14:
    adc_channel: 1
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO0
    - ADC2_CH1
    - TOUCH_CH1
    - Boot
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO0
    number: '14'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -12.7
    y_mm: 10.16
  J3_15:
    adc_channel: 2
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO2
    - ADC2_CH2
    - TOUCH_CH2
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO2
    number: '15'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -12.7
    y_mm: 12.7
  J3_16:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO15
    - ADC2_CH3
    - TOUCH_CH3
    - MTDO
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO15
    number: '16'
    position_source_id: mechanical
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: -12.7
    y_mm: 15.24
  J3_17:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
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
    - GPIO8
    - D1
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: D1
    number: '17'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: -12.7
    y_mm: 17.78
  J3_18:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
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
    - GPIO7
    - D0
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: D0
    number: '18'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: -12.7
    y_mm: 20.32
  J3_19:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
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
    - GPIO6
    - CLK
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: CLK
    number: '19'
    position_source_id: mechanical
    restrictions:
    - Connected to flash; do not use as application GPIO.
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
    x_mm: -12.7
    y_mm: 22.86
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
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - GPIO23
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO23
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
    x_mm: -12.7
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
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions:
    - GPIO22
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO22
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
    x_mm: -12.7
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
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - GPIO1
    - U0TXD
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: TX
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
    x_mm: -12.7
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
    - interface: uart
      signal: rx
    direction: bidirectional
    functions:
    - GPIO3
    - U0RXD
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: RX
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
    x_mm: -12.7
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
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions:
    - GPIO21
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO21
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
    x_mm: -12.7
    y_mm: -10.16
  J3_7:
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
    - GND
    gpio: null
    manufacturer_pin_type: G
    name: GND
    number: '7'
    position_source_id: mechanical
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: -12.7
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
      signal: miso
    direction: bidirectional
    functions:
    - GPIO19
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO19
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
    x_mm: -12.7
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
      signal: sck
    direction: bidirectional
    functions:
    - GPIO18
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO18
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
    x_mm: -12.7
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: esp32-devkitc manufacturer guide
  url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
- accessed: '2026-10-22'
  id: mechanical
  local_file: reference/esp32_devkitc_v4_dimensions.pdf
  scope: Manufacturer mechanical for the stated revision
  sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
  title: ESP32-DevKitC V4 Dimensions
  url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/esp32_devkitc_v4_sch.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: ea500de5a3bfa97633f32ddb88fabd2d680637225190ea9c3f81e91b7d8bb7f6
  title: ESP32-DevKitC V4 Schematics
  url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_sch.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_esp32.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 133dd74f0d5edb9cd047e2578216d638fb80eba5738bd890aaf8d14374cbc261
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 860ecb9aaacee8b3b9179b074faf380e72fdf15332efed0ed872eba678b93575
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
- bytes: 901070
  id: mounting_dimensions
  kind: manufacturer_drawing
  local_file: reference/esp32_devkitc_v4_dimensions.pdf
  locator: Official ESP32-DevKitC V4 dimension drawing, full page reviewed; carrier
    outline 27.94 × 48.26 mm; reviewed header drills and USB connector features, no
    designated board mounting holes.
  registered_at: '2026-11-06T16:48:09+00:00'
  sha256: 93769872f5640475a25e6c367230b407606771e4bbee0aba56903263b17d8d30
  url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf
- bytes: 37917
  id: mounting_guide
  kind: manufacturer_product
  local_file: mounting_evidence/esp32_devkitc_v4_user_guide.html
  locator: ESP32-DevKitC V4 overview and ordering information table identifying ESP32-DevKitC-32E
    with ESP32-WROOM-32E.
  registered_at: '2026-11-06T16:48:10+00:00'
  sha256: aa679945195168ac61ab9f6d6e4a81b5dec32f1359446ba8046d6c456360776e
  url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html
- bytes: 745906
  id: mounting_layout
  kind: manufacturer_drawing
  local_file: mounting_evidence/esp32_devkitc_v4_pcb_layout.pdf
  locator: 'Official complete six-page V4 PCB layout including copper, mask, silkscreen
    and drill layers. Reviewed all pages: 38 edge header drills and USB connector
    anchors/signal drills; no board mounting pattern.'
  registered_at: '2026-11-06T16:48:10+00:00'
  sha256: ae7473227cb26713534e70f311ad33b6c7b0a3a250bc2d99d31328456a7c967c
  url: https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_pcb_layout.pdf
svg_details:
  height: 48.26
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 27.94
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
taxonomy_15: esp32_devkitc_32e
taxonomy_15_capital: Esp32 Devkitc 32E
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_DEVKITC_32E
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
taxonomy_4: esp32_wroom_32e
taxonomy_4_capital: Esp32 Wroom 32E
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_WROOM_32E
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: devkitc_v4_38_pin
taxonomy_5_capital: Devkitc V4.38 Pin
taxonomy_5_first_letter: d
taxonomy_5_first_letter_upper: D
taxonomy_5_length_1: d
taxonomy_5_length_2: de
taxonomy_5_length_3: dev
taxonomy_5_length_4: devk
taxonomy_5_length_5: devki
taxonomy_5_upper: DEVKITC_V4_38_PIN
taxonomy_5_upper_length_1: D
taxonomy_5_upper_length_2: DE
taxonomy_5_upper_length_3: DEV
taxonomy_5_upper_length_4: DEVK
taxonomy_5_upper_length_5: DEVKI
taxonomy_6: 27_9_mm_width_54_4_mm_height_38_pins
taxonomy_6_capital: 27.9 mm Width 54.4 mm Height 38 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '27'
taxonomy_6_length_3: '27_'
taxonomy_6_length_4: '27_9'
taxonomy_6_length_5: '27_9_'
taxonomy_6_upper: 27_9_MM_WIDTH_54_4_MM_HEIGHT_38_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '27'
taxonomy_6_upper_length_3: '27_'
taxonomy_6_upper_length_4: '27_9'
taxonomy_6_upper_length_5: '27_9_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_wroom_32e
type_3: devkitc_v4_38_pin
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
# Espressif ESP32 wroom 32e devkitc v4 38 pin

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Espressif ESP32 wroom 32e devkitc v4 38 pin mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 33.9 × 88.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 46.45 × 60.38 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 46.45 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 46.45 × 88.98 × 3 mm | 1 | — |
| [Espressif ESP32 wroom 32e devkitc v4 38 pin](working.yaml) | Hardware | 27.9 × 54.4 mm | 1 | [8c8aj](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
