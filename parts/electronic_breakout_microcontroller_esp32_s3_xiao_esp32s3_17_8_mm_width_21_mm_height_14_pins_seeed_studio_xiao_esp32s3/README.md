<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width 21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width 21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width 21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3 |
| md5_6 | e10f77 |
| md5_6_alpha | 8s4tz |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_s3 |
| taxonomy_5 | xiao_esp32s3 |
| taxonomy_6 | 17_8_mm_width_21_mm_height_14_pins |
| taxonomy_14 | seeed_studio |
| taxonomy_15 | xiao_esp32s3 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: without_headers
bip_39_2_word_array:
- three
- knife
bip_39_2_word_no_space: threeknife
bip_39_2_word_space: three knife
bip_39_2_word_underscore: three_knife
bip_39_3_word_array:
- three
- knife
- type
bip_39_3_word_no_space: threeknifetype
bip_39_3_word_space: three knife type
bip_39_3_word_underscore: three_knife_type
bip_39_full_array:
- three
- knife
- type
- spell
- dove
- ceiling
- simple
- learn
- lava
- change
- current
- punch
bip_39_full_no_space: threeknifetypespelldoveceilingsimplelearnlavachangecurrentpunch
bip_39_full_space: three knife type spell dove ceiling simple learn lava change current
  punch
bip_39_full_underscore: three_knife_type_spell_dove_ceiling_simple_learn_lava_change_current_punch
breakout_description: 17_8_mm_width_21_mm_height_14_pins
breakout_pcb_height: 21
breakout_pcb_width: 17.8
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
  expansion:
    contact_count: 14
    pitch_mm: 2.54
    source_id: board_guide
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- Manufacturer base-S3 archive currently contains a Sense v1.5 PCB. It is not used
  as the base board's exact geometry.
- Only source-confirmed pad centres are positioned; no shared-XIAO outline pin-position
  inference is applied.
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
      - expansion_D5
      sda:
      - expansion_D4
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
    variant: XIAO_ESP32S3
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 8
    mosi_gpio: 9
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - expansion_D9
      mosi:
      - expansion_D10
      sck:
      - expansion_D8
      ss:
      - expansion_D7
    protocol: spi
    sck_gpio: 7
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 44
    status: documented
    variant: XIAO_ESP32S3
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
      - expansion_D7
      tx:
      - expansion_D6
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
    variant: XIAO_ESP32S3
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 21
  pcb_thickness: null
  scope: manufacturer_nominal_pcb_outline
  source_id: board_guide
  status: manufacturer_nominal
  width: 17.8
directory: parts/electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: usb_c
form_factor: xiao_esp32s3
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
  - 41
  - 42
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
  - 41
  - 42
  - 43
  - 44
id: electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
id_no_class: electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
id_no_size: electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
id_no_type: electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
manufacturer: seeed_studio
md5: e10f77af68941c49f243f67dc4c4d856
md5_10: e10f77af68
md5_10_upper: E10F77AF68
md5_5: e10f7
md5_5_upper: E10F7
md5_6: e10f77
md5_6_alpha: 8s4tz
md5_6_alpha_upper: 8S4TZ
md5_6_upper: E10F77
memory:
  external_flash_bytes: 8388608
  psram_bytes: 8388608
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: not_verified
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width 21 Mm
  Height 14 Pins Seeed Studio Xiao Esp32S3
name_no_class: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width
  21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3
name_no_size: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width
  21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3
name_no_type: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width
  21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3
name_proper: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8 Mm Width
  21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3
name_readable: Seeed Studio XIAO ESP32-S3 (base board)
name_space: electronic breakout microcontroller esp32 s3 xiao esp32s3 17 8 mm width
  21 mm height 14 pins seeed studio xiao esp32s3
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S3 XIAO ESP32S3 17 8 MM WIDTH
  21 MM HEIGHT 14 PINS SEEED STUDIO XIAO ESP32S3
notes: []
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
        headers: without_headers
      breakout_description: 17_8_mm_width_21_mm_height_14_pins
      breakout_pcb_height: 21
      breakout_pcb_width: 17.8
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
        expansion:
          contact_count: 14
          pitch_mm: 2.54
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
      - Manufacturer base-S3 archive currently contains a Sense v1.5 PCB. It is not
        used as the base board's exact geometry.
      - Only source-confirmed pad centres are positioned; no shared-XIAO outline pin-position
        inference is applied.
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
            - expansion_D5
            sda:
            - expansion_D4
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
          variant: XIAO_ESP32S3
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 8
          mosi_gpio: 9
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - expansion_D9
            mosi:
            - expansion_D10
            sck:
            - expansion_D8
            ss:
            - expansion_D7
          protocol: spi
          sck_gpio: 7
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 44
          status: documented
          variant: XIAO_ESP32S3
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
            - expansion_D7
            tx:
            - expansion_D6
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
          variant: XIAO_ESP32S3
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 21
        pcb_thickness: null
        scope: manufacturer_nominal_pcb_outline
        source_id: board_guide
        status: manufacturer_nominal
        width: 17.8
      directory: parts\electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: usb_c
      form_factor: xiao_esp32s3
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
        - 41
        - 42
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
        - 41
        - 42
        - 43
        - 44
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: seeed_studio
      memory:
        external_flash_bytes: 8388608
        psram_bytes: 8388608
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: not_verified
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
      name_proper: Electronic Breakout Microcontroller Esp32 S3 Xiao Esp32S3 17 8
        Mm Width 21 Mm Height 14 Pins Seeed Studio Xiao Esp32S3
      name_readable: Seeed Studio XIAO ESP32-S3 (base board)
      name_space: electronic breakout microcontroller esp32 s3 xiao esp32s3 17 8 mm
        width 21 mm height 14 pins seeed studio xiao esp32s3
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S3 XIAO ESP32S3 17 8 MM
        WIDTH 21 MM HEIGHT 14 PINS SEEED STUDIO XIAO ESP32S3
      notes: []
      onboard_gpio_connections: []
      oobb_details: []
      part_number: xiao_esp32s3
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        expansion_3V3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: expansion
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          gpio: null
          name: 3V3
          number: 3V3
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        expansion_5V:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: expansion
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          gpio: null
          name: 5V
          number: 5V
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        expansion_D0:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH1
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D0
          number: D0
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
          x_mm: null
          y_mm: null
        expansion_D1:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH2
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D1
          number: D1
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
          x_mm: null
          y_mm: null
        expansion_D10:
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
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - Analog, MOSI
          - TOUCH9
          gpio: 9
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D10
          number: D10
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
          x_mm: null
          y_mm: null
        expansion_D11:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH12
          gpio: 42
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D11
          number: D11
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
          x_mm: null
          y_mm: null
        expansion_D12:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH13
          gpio: 41
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D12
          number: D12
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
          x_mm: null
          y_mm: null
        expansion_D2:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH3
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D2
          number: D2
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
          x_mm: null
          y_mm: null
        expansion_D3:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          functions:
          - Analog
          - TOUCH4
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D3
          number: D3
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
          x_mm: null
          y_mm: null
        expansion_D4:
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
          connector: expansion
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions:
          - Analog, SDA
          - TOUCH5
          gpio: 5
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D4
          number: D4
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
          x_mm: null
          y_mm: null
        expansion_D5:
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
          connector: expansion
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions:
          - Analog, SCL
          - TOUCH6
          gpio: 6
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D5
          number: D5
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
          x_mm: null
          y_mm: null
        expansion_D6:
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
          connector: expansion
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - TX
          gpio: 43
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D6
          number: D6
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
          x_mm: null
          y_mm: null
        expansion_D7:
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
          connector: expansion
          default_interface_roles:
          - interface: uart
            signal: rx
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - RX
          gpio: 44
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D7
          number: D7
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
          x_mm: null
          y_mm: null
        expansion_D8:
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
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions:
          - Analog, SCK
          - TOUCH7
          gpio: 7
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D8
          number: D8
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
          x_mm: null
          y_mm: null
        expansion_D9:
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
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions:
          - Analog, MISO
          - TOUCH8
          gpio: 8
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D9
          number: D9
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
          x_mm: null
          y_mm: null
        expansion_GND:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: expansion
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: GND
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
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
        title: xiao_s3 manufacturer guide
        url: https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/202003751_XIAO ESP32S3_v1.4_SCH_260226.pdf.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: 15993097cd695d177af352f4664ca91290a99c833f51d122d1165ef222f9923c
        title: XIAO ESP32-S3 Schematic
        url: https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/new-res/202003751_XIAO%20ESP32S3_v1.4_SCH_260226.pdf.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_XIAO_ESP32S3.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: eb8f06eb7a6485e72ffbc77f27a5f46e6400f3c746c4f0fd71ef57ce6d9ed79b
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/XIAO_ESP32S3/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: a771d769d070d8461a6535865b02bd5ad0bcb4d486bf6713f18229fd8dd2ee9c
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
        height: 21
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.8
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: seeed_studio
      taxonomy_15: xiao_esp32s3
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_s3
      taxonomy_5: xiao_esp32s3
      taxonomy_6: 17_8_mm_width_21_mm_height_14_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_s3
      type_3: xiao_esp32s3
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_s3_xiao_esp32s3_17_8_mm_width_21_mm_height_14_pins_seeed_studio_xiao_esp32s3
part_number: xiao_esp32s3
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  expansion_3V3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: expansion
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    gpio: null
    name: 3V3
    number: 3V3
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  expansion_5V:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: expansion
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    gpio: null
    name: 5V
    number: 5V
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  expansion_D0:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH1
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D0
    number: D0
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
    x_mm: null
    y_mm: null
  expansion_D1:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH2
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D1
    number: D1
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
    x_mm: null
    y_mm: null
  expansion_D10:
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
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - Analog, MOSI
    - TOUCH9
    gpio: 9
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D10
    number: D10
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
    x_mm: null
    y_mm: null
  expansion_D11:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH12
    gpio: 42
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D11
    number: D11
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
    x_mm: null
    y_mm: null
  expansion_D12:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH13
    gpio: 41
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D12
    number: D12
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
    x_mm: null
    y_mm: null
  expansion_D2:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH3
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D2
    number: D2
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
    x_mm: null
    y_mm: null
  expansion_D3:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    functions:
    - Analog
    - TOUCH4
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D3
    number: D3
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
    x_mm: null
    y_mm: null
  expansion_D4:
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
    connector: expansion
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions:
    - Analog, SDA
    - TOUCH5
    gpio: 5
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D4
    number: D4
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
    x_mm: null
    y_mm: null
  expansion_D5:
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
    connector: expansion
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions:
    - Analog, SCL
    - TOUCH6
    gpio: 6
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D5
    number: D5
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
    x_mm: null
    y_mm: null
  expansion_D6:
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
    connector: expansion
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - TX
    gpio: 43
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D6
    number: D6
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
    x_mm: null
    y_mm: null
  expansion_D7:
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
    connector: expansion
    default_interface_roles:
    - interface: uart
      signal: rx
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - RX
    gpio: 44
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D7
    number: D7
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
    x_mm: null
    y_mm: null
  expansion_D8:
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
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions:
    - Analog, SCK
    - TOUCH7
    gpio: 7
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D8
    number: D8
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
    x_mm: null
    y_mm: null
  expansion_D9:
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
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions:
    - Analog, MISO
    - TOUCH8
    gpio: 8
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D9
    number: D9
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
    x_mm: null
    y_mm: null
  expansion_GND:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: expansion
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: GND
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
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
  title: xiao_s3 manufacturer guide
  url: https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/202003751_XIAO ESP32S3_v1.4_SCH_260226.pdf.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: 15993097cd695d177af352f4664ca91290a99c833f51d122d1165ef222f9923c
  title: XIAO ESP32-S3 Schematic
  url: https://files.seeedstudio.com/wiki/SeeedStudio-XIAO-ESP32S3/new-res/202003751_XIAO%20ESP32S3_v1.4_SCH_260226.pdf.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_XIAO_ESP32S3.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: eb8f06eb7a6485e72ffbc77f27a5f46e6400f3c746c4f0fd71ef57ce6d9ed79b
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/XIAO_ESP32S3/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: a771d769d070d8461a6535865b02bd5ad0bcb4d486bf6713f18229fd8dd2ee9c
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
  height: 21
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 17.8
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: seeed_studio
taxonomy_14_capital: Seeed Studio
taxonomy_14_first_letter: s
taxonomy_14_first_letter_upper: S
taxonomy_14_length_1: s
taxonomy_14_length_2: se
taxonomy_14_length_3: see
taxonomy_14_length_4: seee
taxonomy_14_length_5: seeed
taxonomy_14_upper: SEEED_STUDIO
taxonomy_14_upper_length_1: S
taxonomy_14_upper_length_2: SE
taxonomy_14_upper_length_3: SEE
taxonomy_14_upper_length_4: SEEE
taxonomy_14_upper_length_5: SEEED
taxonomy_15: xiao_esp32s3
taxonomy_15_capital: Xiao Esp32S3
taxonomy_15_first_letter: x
taxonomy_15_first_letter_upper: X
taxonomy_15_length_1: x
taxonomy_15_length_2: xi
taxonomy_15_length_3: xia
taxonomy_15_length_4: xiao
taxonomy_15_length_5: xiao_
taxonomy_15_upper: XIAO_ESP32S3
taxonomy_15_upper_length_1: X
taxonomy_15_upper_length_2: XI
taxonomy_15_upper_length_3: XIA
taxonomy_15_upper_length_4: XIAO
taxonomy_15_upper_length_5: XIAO_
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
taxonomy_5: xiao_esp32s3
taxonomy_5_capital: Xiao Esp32S3
taxonomy_5_first_letter: x
taxonomy_5_first_letter_upper: X
taxonomy_5_length_1: x
taxonomy_5_length_2: xi
taxonomy_5_length_3: xia
taxonomy_5_length_4: xiao
taxonomy_5_length_5: xiao_
taxonomy_5_upper: XIAO_ESP32S3
taxonomy_5_upper_length_1: X
taxonomy_5_upper_length_2: XI
taxonomy_5_upper_length_3: XIA
taxonomy_5_upper_length_4: XIAO
taxonomy_5_upper_length_5: XIAO_
taxonomy_6: 17_8_mm_width_21_mm_height_14_pins
taxonomy_6_capital: 17.8 mm Width 21 mm Height 14 Pins
taxonomy_6_first_letter: '1'
taxonomy_6_first_letter_upper: '1'
taxonomy_6_length_1: '1'
taxonomy_6_length_2: '17'
taxonomy_6_length_3: '17_'
taxonomy_6_length_4: '17_8'
taxonomy_6_length_5: '17_8_'
taxonomy_6_upper: 17_8_MM_WIDTH_21_MM_HEIGHT_14_PINS
taxonomy_6_upper_length_1: '1'
taxonomy_6_upper_length_2: '17'
taxonomy_6_upper_length_3: '17_'
taxonomy_6_upper_length_4: '17_8'
taxonomy_6_upper_length_5: '17_8_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_s3
type_3: xiao_esp32s3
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
# Seeed Studio ESP32 s3 XIAO ESP32s3

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Seeed Studio ESP32 s3 XIAO ESP32s3 mounting plates](presentation/images/standard-layouts.png)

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
| [Seeed Studio ESP32 s3 XIAO ESP32s3](working.yaml) | Hardware | 17.8 × 21 mm | 1 | [8s4tz](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
