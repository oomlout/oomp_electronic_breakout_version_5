<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width 34 3 Mm Height Wemos Lolin S3 Mini

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width 34 3 Mm Height Wemos Lolin S3 Mini. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width 34 3 Mm Height Wemos Lolin S3 Mini](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini |
| md5_6 | a62f70 |
| md5_6_alpha | 6hfn4 |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_s3 |
| taxonomy_5 | lolin_s3_mini |
| taxonomy_6 | 25_4_mm_width_34_3_mm_height |
| taxonomy_14 | wemos |
| taxonomy_15 | lolin_s3_mini |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: unspecified
bip_39_2_word_array:
- plate
- knee
bip_39_2_word_no_space: plateknee
bip_39_2_word_space: plate knee
bip_39_2_word_underscore: plate_knee
bip_39_3_word_array:
- plate
- knee
- bean
bip_39_3_word_no_space: platekneebean
bip_39_3_word_space: plate knee bean
bip_39_3_word_underscore: plate_knee_bean
bip_39_full_array:
- plate
- knee
- bean
- convince
- hidden
- day
- crowd
- cash
- spatial
- acquire
- scene
- first
bip_39_full_no_space: platekneebeanconvincehiddendaycrowdcashspatialacquirescenefirst
bip_39_full_space: plate knee bean convince hidden day crowd cash spatial acquire
  scene first
bip_39_full_underscore: plate_knee_bean_convince_hidden_day_crowd_cash_spatial_acquire_scene_first
breakout_description: 25_4_mm_width_34_3_mm_height
breakout_pcb_height: 34.3
breakout_pcb_width: 25.4
chip:
  family: esp32_s3
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_s3
  silicon_revision: null
chip_resources:
  clock_max_mhz: 240
  cpu_core_count: 2
  general_purpose_spi_controllers: 2
  hardware_i2c_controllers: 2
  hardware_uart_controllers: 3
  pio_state_machines: 0
  pwm_channels: 8
  scope: silicon resources; board routing and firmware may reduce availability
  source_id: chip_datasheet
connectors:
  J2:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  J3:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  J4:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  J5:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- Mounting-hole X centres and diameters are dimensioned; Y centres are not. Partial
  holes are not passed to SCAD or drawn as located holes.
- Header numbers and signals are transcribed from schematic; absolute pad centres
  remain null pending CAD or a dimensioned pin drawing.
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
      - J3_3
      sda:
      - J3_4
    protocol: i2c
    scl_gpio: 36
    sda_gpio: 35
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: lolin_s3_mini
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 13
    mosi_gpio: 11
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - J2_5
      mosi:
      - J2_6
      sck:
      - J2_4
      ss:
      - J2_7
    protocol: spi
    sck_gpio: 12
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 10
    status: documented
    variant: lolin_s3_mini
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
      - J3_2
      tx:
      - J3_1
    protocol: uart
    rx_gpio: 44
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 43
    variant: lolin_s3_mini
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 34.3
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: mechanical
  status: manufacturer_drawing
  width: 25.4
directory: parts/electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: usb_c
form_factor: lolin_s3_mini
gpio_summary:
  analog_candidates:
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
  automatic_firmware_enable: false
  exposed:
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
  - 21
  - 33
  - 34
  - 35
  - 36
  - 37
  - 38
  - 43
  - 44
  general_io_candidates:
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
  - 21
  - 33
  - 34
  - 35
  - 36
  - 37
  - 38
  - 43
  - 44
id: electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
id_no_class: electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
id_no_size: electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
id_no_type: electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
manufacturer: wemos
md5: a62f704e17c6b6700d111ad08047022b
md5_10: a62f704e17
md5_10_upper: A62F704E17
md5_5: a62f7
md5_5_upper: A62F7
md5_6: a62f70
md5_6_alpha: 6hfn4
md5_6_alpha_upper: 6HFN4
md5_6_upper: A62F70
memory:
  external_flash_bytes: 4194304
  psram_bytes: 2097152
mounting_hole_candidates:
- diameter_mm: 2
  source_id: mechanical
  status: x_and_diameter_only_y_not_dimensioned
  x_mm: -10.2
  y_mm: null
- diameter_mm: 2
  source_id: mechanical
  status: x_and_diameter_only_y_not_dimensioned
  x_mm: 10.2
  y_mm: null
mounting_hole_details: []
mounting_hole_status: partially_dimensioned_in_manufacturer_drawing
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width 34
  3 Mm Height Wemos Lolin S3 Mini
name_no_class: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm
  Width 34 3 Mm Height Wemos Lolin S3 Mini
name_no_size: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width
  34 3 Mm Height Wemos Lolin S3 Mini
name_no_type: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width
  34 3 Mm Height Wemos Lolin S3 Mini
name_proper: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4 Mm Width
  34 3 Mm Height Wemos Lolin S3 Mini
name_readable: LOLIN S3 Mini v1.0
name_space: electronic breakout microcontroller esp32 s3 lolin s3 mini 25 4 mm width
  34 3 mm height wemos lolin s3 mini
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S3 LOLIN S3 MINI 25 4 MM WIDTH
  34 3 MM HEIGHT WEMOS LOLIN S3 MINI
notes: []
onboard_gpio_connections:
- function: rgb_led
  gpio: 47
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
        headers: unspecified
      breakout_description: 25_4_mm_width_34_3_mm_height
      breakout_pcb_height: 34.3
      breakout_pcb_width: 25.4
      chip:
        family: esp32_s3
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_s3
        silicon_revision: null
      chip_resources:
        clock_max_mhz: 240
        cpu_core_count: 2
        general_purpose_spi_controllers: 2
        hardware_i2c_controllers: 2
        hardware_uart_controllers: 3
        pio_state_machines: 0
        pwm_channels: 8
        scope: silicon resources; board routing and firmware may reduce availability
        source_id: chip_datasheet
      connectors:
        J2:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        J3:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        J4:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        J5:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_with_usb_at_positive_y
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled component keepouts and USB insertion/cable envelopes have not been
        captured.
      - Mounting-hole X centres and diameters are dimensioned; Y centres are not.
        Partial holes are not passed to SCAD or drawn as located holes.
      - Header numbers and signals are transcribed from schematic; absolute pad centres
        remain null pending CAD or a dimensioned pin drawing.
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
            - J3_3
            sda:
            - J3_4
          protocol: i2c
          scl_gpio: 36
          sda_gpio: 35
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: lolin_s3_mini
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 13
          mosi_gpio: 11
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - J2_5
            mosi:
            - J2_6
            sck:
            - J2_4
            ss:
            - J2_7
          protocol: spi
          sck_gpio: 12
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 10
          status: documented
          variant: lolin_s3_mini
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
            - J3_2
            tx:
            - J3_1
          protocol: uart
          rx_gpio: 44
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 43
          variant: lolin_s3_mini
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 34.3
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: mechanical
        status: manufacturer_drawing
        width: 25.4
      directory: parts\electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: usb_c
      form_factor: lolin_s3_mini
      gpio_summary:
        analog_candidates:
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
        automatic_firmware_enable: false
        exposed:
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
        - 21
        - 33
        - 34
        - 35
        - 36
        - 37
        - 38
        - 43
        - 44
        general_io_candidates:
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
        - 21
        - 33
        - 34
        - 35
        - 36
        - 37
        - 38
        - 43
        - 44
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: wemos
      memory:
        external_flash_bytes: 4194304
        psram_bytes: 2097152
      mounting_hole_candidates:
      - diameter_mm: 2
        source_id: mechanical
        status: x_and_diameter_only_y_not_dimensioned
        x_mm: -10.2
        y_mm: null
      - diameter_mm: 2
        source_id: mechanical
        status: x_and_diameter_only_y_not_dimensioned
        x_mm: 10.2
        y_mm: null
      mounting_hole_details: []
      mounting_hole_status: partially_dimensioned_in_manufacturer_drawing
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
      name_proper: Electronic Breakout Microcontroller Esp32 S3 Lolin S3 Mini 25 4
        Mm Width 34 3 Mm Height Wemos Lolin S3 Mini
      name_readable: LOLIN S3 Mini v1.0
      name_space: electronic breakout microcontroller esp32 s3 lolin s3 mini 25 4
        mm width 34 3 mm height wemos lolin s3 mini
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S3 LOLIN S3 MINI 25 4
        MM WIDTH 34 3 MM HEIGHT WEMOS LOLIN S3 MINI
      notes: []
      onboard_gpio_connections:
      - function: rgb_led
        gpio: 47
        source_id: board_guide
      oobb_details: []
      part_number: lolin_s3_mini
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
          - EN
          gpio: null
          name: EN
          number: '1'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
        J2_2:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO2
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_3:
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
          connector: J2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO4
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_4:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO12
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_5:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO13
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_6:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          gpio: 11
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO11
          number: '6'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_7:
          adc_channel: 9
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
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions: []
          gpio: 10
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO10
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_8:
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
          - 3V3
          gpio: null
          name: 3V3
          number: '8'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        J3_1:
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
          functions: []
          gpio: 43
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO43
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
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
            signal: rx
          direction: bidirectional
          functions: []
          gpio: 44
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO44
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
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
          functions: []
          gpio: 36
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO36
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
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
          functions: []
          gpio: 35
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO35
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J3_5:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 18
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO18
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J3_6:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 16
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO16
          number: '6'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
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
          - GND
          gpio: null
          name: GND
          number: '7'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        J3_8:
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
          - VBUS
          gpio: null
          name: VBUS
          number: '8'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        J4_1:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 33
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO33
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_2:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 37
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO37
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_3:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 38
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO38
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_4:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 34
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO34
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_5:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO21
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_6:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 17
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO17
          number: '6'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J4_7:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: J4
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '7'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        J4_8:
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
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO15
          number: '8'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_1:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO1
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_2:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO3
          number: '2'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_3:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 5
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO5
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_4:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 6
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO6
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_5:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 7
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO7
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_6:
          adc_channel: 7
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 8
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO8
          number: '6'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_7:
          adc_channel: 8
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 9
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO9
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
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J5_8:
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
          connector: J5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO14
          number: '8'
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
          source_id: schematic
          surface: unspecified
          type: gpio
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: s3_mini manufacturer guide
        url: https://www.wemos.cc/en/latest/s3/s3_mini.html
      - accessed: '2026-10-22'
        id: mechanical
        local_file: reference/dim_s3_mini_v1.0.0.pdf
        scope: Manufacturer mechanical for the stated revision
        sha256: 110f14d19c7f16ef2b0ad5771d56ec8877782129b68fca6be161faf95fe0770c
        title: Dimension V1.0.0[PDF]
        url: https://www.wemos.cc/en/latest/_static/files/dim_s3_mini_v1.0.0.pdf
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/sch_s3_mini_v1.0.0.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: 23e49e9d7904eb2d9480b0707a19c46c8dddfdeed53dd8085e3f620d3edf4270
        title: Schematic V1.0.0[PDF]
        url: https://www.wemos.cc/en/latest/_static/files/sch_s3_mini_v1.0.0.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_lolin_s3_mini.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 231213633fb7b4bc96e2635c1db2db78278428be294c9e37acfc9da3ccb59aa1
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/lolin_s3_mini/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 386f1de3199d537f589f650a8dd691544ec3202d7a02b17f33505956b4f4acc6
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
        height: 34.3
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 25.4
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: wemos
      taxonomy_15: lolin_s3_mini
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_s3
      taxonomy_5: lolin_s3_mini
      taxonomy_6: 25_4_mm_width_34_3_mm_height
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_s3
      type_3: lolin_s3_mini
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_s3_lolin_s3_mini_25_4_mm_width_34_3_mm_height_wemos_lolin_s3_mini
part_number: lolin_s3_mini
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
    - EN
    gpio: null
    name: EN
    number: '1'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
  J2_2:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO2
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_3:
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
    connector: J2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO4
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_4:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO12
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_5:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO13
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_6:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    gpio: 11
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO11
    number: '6'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_7:
    adc_channel: 9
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
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions: []
    gpio: 10
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO10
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_8:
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
    - 3V3
    gpio: null
    name: 3V3
    number: '8'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  J3_1:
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
    functions: []
    gpio: 43
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO43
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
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
      signal: rx
    direction: bidirectional
    functions: []
    gpio: 44
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO44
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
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
    functions: []
    gpio: 36
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO36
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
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
    functions: []
    gpio: 35
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO35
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J3_5:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 18
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO18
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J3_6:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 16
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO16
    number: '6'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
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
    - GND
    gpio: null
    name: GND
    number: '7'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  J3_8:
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
    - VBUS
    gpio: null
    name: VBUS
    number: '8'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  J4_1:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 33
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO33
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_2:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 37
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO37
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_3:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 38
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO38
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_4:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 34
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO34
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_5:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO21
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_6:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 17
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO17
    number: '6'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J4_7:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: J4
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '7'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  J4_8:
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
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO15
    number: '8'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_1:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO1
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_2:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO3
    number: '2'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_3:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 5
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO5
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_4:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 6
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO6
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_5:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 7
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO7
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_6:
    adc_channel: 7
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 8
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO8
    number: '6'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_7:
    adc_channel: 8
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 9
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO9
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
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J5_8:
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
    connector: J5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO14
    number: '8'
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
    source_id: schematic
    surface: unspecified
    type: gpio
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32-s3_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: s3_mini manufacturer guide
  url: https://www.wemos.cc/en/latest/s3/s3_mini.html
- accessed: '2026-10-22'
  id: mechanical
  local_file: reference/dim_s3_mini_v1.0.0.pdf
  scope: Manufacturer mechanical for the stated revision
  sha256: 110f14d19c7f16ef2b0ad5771d56ec8877782129b68fca6be161faf95fe0770c
  title: Dimension V1.0.0[PDF]
  url: https://www.wemos.cc/en/latest/_static/files/dim_s3_mini_v1.0.0.pdf
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/sch_s3_mini_v1.0.0.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: 23e49e9d7904eb2d9480b0707a19c46c8dddfdeed53dd8085e3f620d3edf4270
  title: Schematic V1.0.0[PDF]
  url: https://www.wemos.cc/en/latest/_static/files/sch_s3_mini_v1.0.0.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_lolin_s3_mini.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 231213633fb7b4bc96e2635c1db2db78278428be294c9e37acfc9da3ccb59aa1
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/lolin_s3_mini/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 386f1de3199d537f589f650a8dd691544ec3202d7a02b17f33505956b4f4acc6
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
  height: 34.3
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 25.4
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: wemos
taxonomy_14_capital: Wemos
taxonomy_14_first_letter: w
taxonomy_14_first_letter_upper: W
taxonomy_14_length_1: w
taxonomy_14_length_2: we
taxonomy_14_length_3: wem
taxonomy_14_length_4: wemo
taxonomy_14_length_5: wemos
taxonomy_14_upper: WEMOS
taxonomy_14_upper_length_1: W
taxonomy_14_upper_length_2: WE
taxonomy_14_upper_length_3: WEM
taxonomy_14_upper_length_4: WEMO
taxonomy_14_upper_length_5: WEMOS
taxonomy_15: lolin_s3_mini
taxonomy_15_capital: Lolin S3 Mini
taxonomy_15_first_letter: l
taxonomy_15_first_letter_upper: L
taxonomy_15_length_1: l
taxonomy_15_length_2: lo
taxonomy_15_length_3: lol
taxonomy_15_length_4: loli
taxonomy_15_length_5: lolin
taxonomy_15_upper: LOLIN_S3_MINI
taxonomy_15_upper_length_1: L
taxonomy_15_upper_length_2: LO
taxonomy_15_upper_length_3: LOL
taxonomy_15_upper_length_4: LOLI
taxonomy_15_upper_length_5: LOLIN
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
taxonomy_4: esp32_s3
taxonomy_4_capital: Esp32 S3
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_S3
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: lolin_s3_mini
taxonomy_5_capital: Lolin S3 Mini
taxonomy_5_first_letter: l
taxonomy_5_first_letter_upper: L
taxonomy_5_length_1: l
taxonomy_5_length_2: lo
taxonomy_5_length_3: lol
taxonomy_5_length_4: loli
taxonomy_5_length_5: lolin
taxonomy_5_upper: LOLIN_S3_MINI
taxonomy_5_upper_length_1: L
taxonomy_5_upper_length_2: LO
taxonomy_5_upper_length_3: LOL
taxonomy_5_upper_length_4: LOLI
taxonomy_5_upper_length_5: LOLIN
taxonomy_6: 25_4_mm_width_34_3_mm_height
taxonomy_6_capital: 25.4 mm Width 34.3 mm Height
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '25'
taxonomy_6_length_3: '25_'
taxonomy_6_length_4: '25_4'
taxonomy_6_length_5: '25_4_'
taxonomy_6_upper: 25_4_MM_WIDTH_34_3_MM_HEIGHT
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '25'
taxonomy_6_upper_length_3: '25_'
taxonomy_6_upper_length_4: '25_4'
taxonomy_6_upper_length_5: '25_4_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_s3
type_3: lolin_s3_mini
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
# Wemos ESP32 s3 lolin s3 mini

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Wemos ESP32 s3 lolin s3 mini mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 31.4 × 73.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 45.2 × 43.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 45.2 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 45.2 × 58.98 × 3 mm | 1 | — |
| [Wemos ESP32 s3 lolin s3 mini](working.yaml) | Hardware | 25.4 × 34.3 mm | 1 | [6hfn4](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
