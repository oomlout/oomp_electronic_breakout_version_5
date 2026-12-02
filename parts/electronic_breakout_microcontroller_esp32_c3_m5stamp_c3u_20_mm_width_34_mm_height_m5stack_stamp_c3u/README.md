<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width 34 Mm Height M5Stack Stamp C3U

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width 34 Mm Height M5Stack Stamp C3U. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width 34 Mm Height M5Stack Stamp C3U](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u |
| md5_6 | 325bba |
| md5_6_alpha | 1yqii |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_c3 |
| taxonomy_5 | m5stamp_c3u |
| taxonomy_6 | 20_mm_width_34_mm_height |
| taxonomy_14 | m5stack |
| taxonomy_15 | stamp_c3u |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: null
  headers: unspecified
bip_39_2_word_array:
- crane
- tape
bip_39_2_word_no_space: cranetape
bip_39_2_word_space: crane tape
bip_39_2_word_underscore: crane_tape
bip_39_3_word_array:
- crane
- tape
- recipe
bip_39_3_word_no_space: cranetaperecipe
bip_39_3_word_space: crane tape recipe
bip_39_3_word_underscore: crane_tape_recipe
bip_39_full_array:
- crane
- tape
- recipe
- sad
- matrix
- post
- segment
- pledge
- trust
- illegal
- achieve
- three
bip_39_full_no_space: cranetaperecipesadmatrixpostsegmentpledgetrustillegalachievethree
bip_39_full_space: crane tape recipe sad matrix post segment pledge trust illegal
  achieve three
bip_39_full_underscore: crane_tape_recipe_sad_matrix_post_segment_pledge_trust_illegal_achieve_three
breakout_description: 20_mm_width_34_mm_height
breakout_pcb_height: 34
breakout_pcb_width: 20
chip:
  family: esp32_c3
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_c3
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
  left_in_vendor_drawing:
    contact_count: 12
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: pinmap
  right_in_vendor_drawing:
    contact_count: 10
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: pinmap
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- Pad X centres are not dimensioned; positions remain null. Row names refer to the
  USB-down manufacturer illustration, not the normalized coordinate view.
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
      - right_in_vendor_drawing_5
      sda:
      - left_in_vendor_drawing_6
    protocol: i2c
    scl_gpio: 9
    sda_gpio: 8
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: esp32c3
    variant_scope: generic_target_selection
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 5
    mosi_gpio: 6
    notes:
    - Defaults apply when selecting this generic Arduino target; they do not establish
      a carrier-specific hardware convention.
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - left_in_vendor_drawing_3
      mosi:
      - left_in_vendor_drawing_4
      sck:
      - left_in_vendor_drawing_2
      ss:
      - left_in_vendor_drawing_5
    protocol: spi
    sck_gpio: 4
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 7
    status: documented
    variant: esp32c3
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
      - right_in_vendor_drawing_3
      tx:
      - right_in_vendor_drawing_2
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
    variant: esp32c3
    variant_scope: generic_target_selection
dimensions_mm:
  assembled_height: 4.6
  height: 34
  pcb_thickness: 1
  scope: dimensioned_board_and_assembled_thickness
  source_id: mechanical
  status: manufacturer_drawing
  width: 20
directory: parts/electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: usb_c_native_serial_jtag
form_factor: m5stamp_c3u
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
  - 9
  - 10
  - 18
  - 19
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
  - 9
  - 10
  - 18
  - 19
  - 20
  - 21
id: electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
id_no_class: electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
id_no_size: electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
id_no_type: electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
manufacturer: m5stack
md5: 325bbaceded8935170cd34e9ae200770
md5_10: 325bbacede
md5_10_upper: 325BBACEDE
md5_5: 325bb
md5_5_upper: 325BB
md5_6: 325bba
md5_6_alpha: 1yqii
md5_6_alpha_upper: 1YQII
md5_6_upper: 325BBA
memory:
  external_flash_bytes: 4194304
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details:
- derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
    to USB-up.
  diameter_mm: 2.1
  source_id: mechanical
  x_mm: 0
  y_mm: -2
mounting_hole_radius_name: m2
mounting_hole_status: manufacturer_dimensioned_drawing
mounting_holes:
- - 0
  - -2
name: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width 34 Mm Height
  M5Stack Stamp C3U
name_no_class: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width
  34 Mm Height M5Stack Stamp C3U
name_no_size: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width
  34 Mm Height M5Stack Stamp C3U
name_no_type: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width
  34 Mm Height M5Stack Stamp C3U
name_proper: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm Width
  34 Mm Height M5Stack Stamp C3U
name_readable: M5Stack Stamp-C3U
name_space: electronic breakout microcontroller esp32 c3 m5stamp c3u 20 mm width 34
  mm height m5stack stamp c3u
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 M5STAMP C3U 20 MM WIDTH 34
  MM HEIGHT M5STACK STAMP C3U
notes:
- Manufacturer specification text incorrectly lists G22. The pinmap and C3 schematic
  show G20/G21, which are used here.
onboard_gpio_connections:
- function: sk6812_rgb_led
  gpio: 2
  source_id: schematic
- function: boot_button
  gpio: 9
  source_id: schematic
oobb_details:
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
  mounting_layout: full_wrap
  oobb_name: mounting_plate_default
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
  mounting_layout: short_sides
  oobb_name: mounting_plate_default
  scad_output: 3dpr_short_sides
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
  mounting_layout: long_side
  oobb_name: mounting_plate_default
  scad_output: 3dpr_long_side
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
  mounting_layout: full_wrap
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
  mounting_layout: short_sides
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb_short_sides
- breakout_pcb_height: 34
  breakout_pcb_width: 20
  mounting_hole_details:
  - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
      to USB-up.
    diameter_mm: 2.1
    source_id: mechanical
    x_mm: 0
    y_mm: -2
  mounting_hole_radius_name: m2
  mounting_holes:
  - - 0
    - -2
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
        header_pitch_mm: null
        headers: unspecified
      breakout_description: 20_mm_width_34_mm_height
      breakout_pcb_height: 34
      breakout_pcb_width: 20
      chip:
        family: esp32_c3
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_c3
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
        left_in_vendor_drawing:
          contact_count: 12
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: pinmap
        right_in_vendor_drawing:
          contact_count: 10
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: pinmap
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_with_usb_at_positive_y
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled component keepouts and USB insertion/cable envelopes have not been
        captured.
      - Pad X centres are not dimensioned; positions remain null. Row names refer
        to the USB-down manufacturer illustration, not the normalized coordinate view.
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
            - right_in_vendor_drawing_5
            sda:
            - left_in_vendor_drawing_6
          protocol: i2c
          scl_gpio: 9
          sda_gpio: 8
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: esp32c3
          variant_scope: generic_target_selection
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 5
          mosi_gpio: 6
          notes:
          - Defaults apply when selecting this generic Arduino target; they do not
            establish a carrier-specific hardware convention.
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - left_in_vendor_drawing_3
            mosi:
            - left_in_vendor_drawing_4
            sck:
            - left_in_vendor_drawing_2
            ss:
            - left_in_vendor_drawing_5
          protocol: spi
          sck_gpio: 4
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 7
          status: documented
          variant: esp32c3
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
            - right_in_vendor_drawing_3
            tx:
            - right_in_vendor_drawing_2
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
          variant: esp32c3
          variant_scope: generic_target_selection
      dimensions_mm:
        assembled_height: 4.6
        height: 34
        pcb_thickness: 1
        scope: dimensioned_board_and_assembled_thickness
        source_id: mechanical
        status: manufacturer_drawing
        width: 20
      directory: parts\electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: usb_c_native_serial_jtag
      form_factor: m5stamp_c3u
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
        - 9
        - 10
        - 18
        - 19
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
        - 9
        - 10
        - 18
        - 19
        - 20
        - 21
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: m5stack
      memory:
        external_flash_bytes: 4194304
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details:
      - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate drawing
          to USB-up.
        diameter_mm: 2.1
        source_id: mechanical
        x_mm: 0
        y_mm: -2
      mounting_hole_radius_name: m2
      mounting_hole_status: manufacturer_dimensioned_drawing
      mounting_holes:
      - - 0
        - -2
      name: electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
      name_proper: Electronic Breakout Microcontroller Esp32 C3 M5Stamp C3U 20 Mm
        Width 34 Mm Height M5Stack Stamp C3U
      name_readable: M5Stack Stamp-C3U
      name_space: electronic breakout microcontroller esp32 c3 m5stamp c3u 20 mm width
        34 mm height m5stack stamp c3u
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 M5STAMP C3U 20 MM WIDTH
        34 MM HEIGHT M5STACK STAMP C3U
      notes:
      - Manufacturer specification text incorrectly lists G22. The pinmap and C3 schematic
        show G20/G21, which are used here.
      onboard_gpio_connections:
      - function: sk6812_rgb_led
        gpio: 2
        source_id: schematic
      - function: boot_button
        gpio: 9
        source_id: schematic
      oobb_details:
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: full_wrap
        oobb_name: mounting_plate_default
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: short_sides
        oobb_name: mounting_plate_default
        scad_output: 3dpr_short_sides
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: long_side
        oobb_name: mounting_plate_default
        scad_output: 3dpr_long_side
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: full_wrap
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: short_sides
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_short_sides
      - breakout_pcb_height: 34
        breakout_pcb_width: 20
        mounting_hole_details:
        - derivation: Centred X; hole 19 mm from USB-end edge, 34 mm board; rotate
            drawing to USB-up.
          diameter_mm: 2.1
          source_id: mechanical
          x_mm: 0
          y_mm: -2
        mounting_hole_radius_name: m2
        mounting_holes:
        - - 0
          - -2
        mounting_layout: long_side
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_long_side
      part_number: stamp_c3u
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        left_in_vendor_drawing_1:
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
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO3
          number: '1'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          gpio: null
          name: 5V
          number: '10'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_11:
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
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO1
          number: '11'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_12:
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
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO0
          number: '12'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_2:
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
          connector: left_in_vendor_drawing
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO4
          number: '2'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_3:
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
          connector: left_in_vendor_drawing
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO5
          number: '3'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_4:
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
          connector: left_in_vendor_drawing
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO6
          number: '4'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_5:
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
          connector: left_in_vendor_drawing
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions: []
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO7
          number: '5'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_6:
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
          connector: left_in_vendor_drawing
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions: []
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO8
          number: '6'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_7:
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
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO10
          number: '7'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_8:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          gpio: null
          name: 5V
          number: '8'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        left_in_vendor_drawing_9:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '9'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          gpio: null
          name: 3V3
          number: '1'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '10'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_2:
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
          connector: right_in_vendor_drawing
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions: []
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO21
          number: '2'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_3:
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
          connector: right_in_vendor_drawing
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions: []
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO20
          number: '3'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_4:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - EN
          gpio: null
          name: EN
          number: '4'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_5:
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
          connector: right_in_vendor_drawing
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions: []
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO9
          number: '5'
          restrictions:
          - Boot strapping pin; verify external levels at reset.
          - 'Shared onboard net: boot_button'
          routable_peripherals:
          - uart
          - spi
          - i2c
          - i2s
          - rmt
          - pwm
          signal_types:
          - digital
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_6:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '6'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_7:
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
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions:
          - USB_D-
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO18
          number: '7'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_8:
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
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: bidirectional
          functions:
          - USB_D+
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO19
          number: '8'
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
          source_id: pinmap
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_in_vendor_drawing_9:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_in_vendor_drawing
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          gpio: null
          name: 5V
          number: '9'
          restrictions: []
          signal_types: []
          source_id: pinmap
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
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
        title: stamp_c3u manufacturer guide
        url: https://docs.m5stack.com/en/core/Stamp-C3U
      - accessed: '2026-10-22'
        id: pinmap
        local_file: reference/pinmap.jpg
        scope: Manufacturer Stamp-C3U pinmap
        sha256: 16e91b56e6bc62729ace2f4d9856f2a90f19de004ce15a96b050c596037e1f96
        title: pinmap
        url: https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/525/C122-B_PinMap_01.jpg
      - accessed: '2026-10-22'
        id: mechanical
        local_file: reference/dimensions.webp
        scope: Manufacturer Stamp-C3U mechanical
        sha256: 63b4d2b16fa855c2aaddfd5b828096d4de1f3a03b366b16cccb9d7bf0fa4ccf4
        title: mechanical
        url: https://static-cdn.m5stack.com/resource/docs/products/core/stamp_c3u/stamp_c3%26c3u_size_01.webp
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/schematic.webp
        scope: Manufacturer Stamp-C3U schematic
        sha256: eafaa3fac84eb1b3d7575a74e0e222e3b4d255255e1460c27ed9f8baf8a11957
        title: schematic
        url: https://static-cdn.m5stack.com/resource/docs/products/core/stamp_c3u/stamp_c3u_sch_01.webp
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_esp32c3.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: ac8fa453d3cac0582430c53156f09241fdd4ce516e11d03f7c39bf1bab018785
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32c3/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: ee8dff33096a208589dd864d01acbabd8853ba5dfb5588cb9a22f96791584f23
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
        height: 34
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 20
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: m5stack
      taxonomy_15: stamp_c3u
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_c3
      taxonomy_5: m5stamp_c3u
      taxonomy_6: 20_mm_width_34_mm_height
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_c3
      type_3: m5stamp_c3u
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_c3_m5stamp_c3u_20_mm_width_34_mm_height_m5stack_stamp_c3u
part_number: stamp_c3u
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  left_in_vendor_drawing_1:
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
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO3
    number: '1'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    gpio: null
    name: 5V
    number: '10'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_11:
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
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO1
    number: '11'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_12:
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
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO0
    number: '12'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_2:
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
    connector: left_in_vendor_drawing
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO4
    number: '2'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_3:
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
    connector: left_in_vendor_drawing
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO5
    number: '3'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_4:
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
    connector: left_in_vendor_drawing
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO6
    number: '4'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_5:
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
    connector: left_in_vendor_drawing
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions: []
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO7
    number: '5'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_6:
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
    connector: left_in_vendor_drawing
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions: []
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO8
    number: '6'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_7:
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
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO10
    number: '7'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_8:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    gpio: null
    name: 5V
    number: '8'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  left_in_vendor_drawing_9:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '9'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    gpio: null
    name: 3V3
    number: '1'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '10'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_2:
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
    connector: right_in_vendor_drawing
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions: []
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO21
    number: '2'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_3:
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
    connector: right_in_vendor_drawing
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions: []
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO20
    number: '3'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_4:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - EN
    gpio: null
    name: EN
    number: '4'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_5:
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
    connector: right_in_vendor_drawing
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions: []
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO9
    number: '5'
    restrictions:
    - Boot strapping pin; verify external levels at reset.
    - 'Shared onboard net: boot_button'
    routable_peripherals:
    - uart
    - spi
    - i2c
    - i2s
    - rmt
    - pwm
    signal_types:
    - digital
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_6:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '6'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_7:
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
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions:
    - USB_D-
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO18
    number: '7'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_8:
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
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: bidirectional
    functions:
    - USB_D+
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO19
    number: '8'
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
    source_id: pinmap
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_in_vendor_drawing_9:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_in_vendor_drawing
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    gpio: null
    name: 5V
    number: '9'
    restrictions: []
    signal_types: []
    source_id: pinmap
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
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
  title: stamp_c3u manufacturer guide
  url: https://docs.m5stack.com/en/core/Stamp-C3U
- accessed: '2026-10-22'
  id: pinmap
  local_file: reference/pinmap.jpg
  scope: Manufacturer Stamp-C3U pinmap
  sha256: 16e91b56e6bc62729ace2f4d9856f2a90f19de004ce15a96b050c596037e1f96
  title: pinmap
  url: https://m5stack-doc.oss-cn-shenzhen.aliyuncs.com/525/C122-B_PinMap_01.jpg
- accessed: '2026-10-22'
  id: mechanical
  local_file: reference/dimensions.webp
  scope: Manufacturer Stamp-C3U mechanical
  sha256: 63b4d2b16fa855c2aaddfd5b828096d4de1f3a03b366b16cccb9d7bf0fa4ccf4
  title: mechanical
  url: https://static-cdn.m5stack.com/resource/docs/products/core/stamp_c3u/stamp_c3%26c3u_size_01.webp
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/schematic.webp
  scope: Manufacturer Stamp-C3U schematic
  sha256: eafaa3fac84eb1b3d7575a74e0e222e3b4d255255e1460c27ed9f8baf8a11957
  title: schematic
  url: https://static-cdn.m5stack.com/resource/docs/products/core/stamp_c3u/stamp_c3u_sch_01.webp
- id: interface_variant
  local_file: reference/interface_defaults/esp32_esp32c3.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: ac8fa453d3cac0582430c53156f09241fdd4ce516e11d03f7c39bf1bab018785
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/esp32c3/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: ee8dff33096a208589dd864d01acbabd8853ba5dfb5588cb9a22f96791584f23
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
  height: 34
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 20
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: m5stack
taxonomy_14_capital: M5Stack
taxonomy_14_first_letter: m
taxonomy_14_first_letter_upper: M
taxonomy_14_length_1: m
taxonomy_14_length_2: m5
taxonomy_14_length_3: m5s
taxonomy_14_length_4: m5st
taxonomy_14_length_5: m5sta
taxonomy_14_upper: M5STACK
taxonomy_14_upper_length_1: M
taxonomy_14_upper_length_2: M5
taxonomy_14_upper_length_3: M5S
taxonomy_14_upper_length_4: M5ST
taxonomy_14_upper_length_5: M5STA
taxonomy_15: stamp_c3u
taxonomy_15_capital: Stamp C3U
taxonomy_15_first_letter: s
taxonomy_15_first_letter_upper: S
taxonomy_15_length_1: s
taxonomy_15_length_2: st
taxonomy_15_length_3: sta
taxonomy_15_length_4: stam
taxonomy_15_length_5: stamp
taxonomy_15_upper: STAMP_C3U
taxonomy_15_upper_length_1: S
taxonomy_15_upper_length_2: ST
taxonomy_15_upper_length_3: STA
taxonomy_15_upper_length_4: STAM
taxonomy_15_upper_length_5: STAMP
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
taxonomy_4: esp32_c3
taxonomy_4_capital: Esp32 C3
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_C3
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: m5stamp_c3u
taxonomy_5_capital: M5Stamp C3U
taxonomy_5_first_letter: m
taxonomy_5_first_letter_upper: M
taxonomy_5_length_1: m
taxonomy_5_length_2: m5
taxonomy_5_length_3: m5s
taxonomy_5_length_4: m5st
taxonomy_5_length_5: m5sta
taxonomy_5_upper: M5STAMP_C3U
taxonomy_5_upper_length_1: M
taxonomy_5_upper_length_2: M5
taxonomy_5_upper_length_3: M5S
taxonomy_5_upper_length_4: M5ST
taxonomy_5_upper_length_5: M5STA
taxonomy_6: 20_mm_width_34_mm_height
taxonomy_6_capital: 20 mm Width 34 mm Height
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '20'
taxonomy_6_length_3: '20_'
taxonomy_6_length_4: 20_m
taxonomy_6_length_5: 20_mm
taxonomy_6_upper: 20_MM_WIDTH_34_MM_HEIGHT
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '20'
taxonomy_6_upper_length_3: '20_'
taxonomy_6_upper_length_4: 20_M
taxonomy_6_upper_length_5: 20_MM
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_c3
type_3: m5stamp_c3u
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
# M5Stack ESP32 c3 m5stamp c3u

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of M5Stack ESP32 c3 m5stamp c3u mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 29 × 73.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 44 × 43.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 44 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 44 × 58.98 × 3 mm | 1 | — |
| [M5Stack ESP32 c3 m5stamp c3u](working.yaml) | Hardware | 20 × 34 mm | 1 | [1yqii](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
