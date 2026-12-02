<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin 28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin 28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin 28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin |
| md5_6 | 93ec0e |
| md5_6_alpha | 5rs3y |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_wroom_32 |
| taxonomy_5 | devkit_v1_30_pin |
| taxonomy_6 | 28_33_mm_width_51_45_mm_height_30_pins |
| taxonomy_14 | doit |
| taxonomy_15 | esp32_devkit_v1_30_pin |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: null
  headers: unspecified
bip_39_2_word_array:
- negative
- gather
bip_39_2_word_no_space: negativegather
bip_39_2_word_space: negative gather
bip_39_2_word_underscore: negative_gather
bip_39_3_word_array:
- negative
- gather
- peanut
bip_39_3_word_no_space: negativegatherpeanut
bip_39_3_word_space: negative gather peanut
bip_39_3_word_underscore: negative_gather_peanut
bip_39_full_array:
- negative
- gather
- peanut
- subway
- ghost
- robust
- tank
- hair
- trouble
- regret
- present
- card
bip_39_full_no_space: negativegatherpeanutsubwayghostrobusttankhairtroubleregretpresentcard
bip_39_full_space: negative gather peanut subway ghost robust tank hair trouble regret
  present card
bip_39_full_underscore: negative_gather_peanut_subway_ghost_robust_tank_hair_trouble_regret_present_card
breakout_description: 28_33_mm_width_51_45_mm_height_30_pins
breakout_pcb_height: 51.45
breakout_pcb_width: 28.33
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
connectors:
  left_reference:
    contact_count: 15
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: board_guide
  right_reference:
    contact_count: 15
    coordinate_status: not_transcribed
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
- 2x15 header inventory is documented; clone PCB dimensions, row spacing, numbering/orientation
  and mounting holes require confirmation.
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
      - right_reference_2
      sda:
      - right_reference_5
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
    variant: doitESP32devkitV1
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-esp32
    miso_gpio: 19
    mosi_gpio: 23
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: null
    pin_keys:
      miso:
      - right_reference_6
      mosi:
      - right_reference_1
      sck:
      - right_reference_7
      ss:
      - right_reference_8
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
    variant: doitESP32devkitV1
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
      - right_reference_4
      tx:
      - right_reference_3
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
    variant: doitESP32devkitV1
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 51.45
  pcb_thickness: null
  scope: nominal_catalogue_outline_not_measured
  source_id: original_catalogue
  status: unverified
  width: 28.33
directory: parts/electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: micro_usb_b_uart_bridge
form_factor: devkit_v1_30_pin
gpio_summary:
  analog_candidates:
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
  general_io_candidates:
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
id: electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
id_no_class: electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
id_no_size: electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
id_no_type: electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
manufacturer: doit
md5: 93ec0e87ec161976b76b42e91696a811
md5_10: 93ec0e87ec
md5_10_upper: 93EC0E87EC
md5_5: 93ec0
md5_5_upper: 93EC0
md5_6: 93ec0e
md5_6_alpha: 5rs3y
md5_6_alpha_upper: 5RS3Y
md5_6_upper: 93EC0E
memory:
  external_flash_bytes: null
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: not_verified
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin 28 33 Mm
  Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
name_no_class: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin
  28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
name_no_size: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin
  28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
name_no_type: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin
  28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30 Pin 28
  33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
name_readable: DOIT ESP32 DevKit V1 (30 contacts)
name_space: electronic breakout microcontroller esp32 wroom 32 devkit v1 30 pin 28
  33 mm width 51 45 mm height 30 pins doit esp32 devkit v1 30 pin
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 DEVKIT V1 30 PIN 28
  33 MM WIDTH 51 45 MM HEIGHT 30 PINS DOIT ESP32 DEVKIT V1 30 PIN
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
        header_pitch_mm: null
        headers: unspecified
      breakout_description: 28_33_mm_width_51_45_mm_height_30_pins
      breakout_pcb_height: 51.45
      breakout_pcb_width: 28.33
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
      connectors:
        left_reference:
          contact_count: 15
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: board_guide
        right_reference:
          contact_count: 15
          coordinate_status: not_transcribed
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
      - 2x15 header inventory is documented; clone PCB dimensions, row spacing, numbering/orientation
        and mounting holes require confirmation.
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
            - right_reference_2
            sda:
            - right_reference_5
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
          variant: doitESP32devkitV1
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-esp32
          miso_gpio: 19
          mosi_gpio: 23
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: null
          pin_keys:
            miso:
            - right_reference_6
            mosi:
            - right_reference_1
            sck:
            - right_reference_7
            ss:
            - right_reference_8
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
          variant: doitESP32devkitV1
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
            - right_reference_4
            tx:
            - right_reference_3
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
          variant: doitESP32devkitV1
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 51.45
        pcb_thickness: null
        scope: nominal_catalogue_outline_not_measured
        source_id: original_catalogue
        status: unverified
        width: 28.33
      directory: parts\electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: micro_usb_b_uart_bridge
      form_factor: devkit_v1_30_pin
      gpio_summary:
        analog_candidates:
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
        general_io_candidates:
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
      manufacturer: doit
      memory:
        external_flash_bytes: null
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: not_verified
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
      name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 Devkit V1 30
        Pin 28 33 Mm Width 51 45 Mm Height 30 Pins Doit Esp32 Devkit V1 30 Pin
      name_readable: DOIT ESP32 DevKit V1 (30 contacts)
      name_space: electronic breakout microcontroller esp32 wroom 32 devkit v1 30
        pin 28 33 mm width 51 45 mm height 30 pins doit esp32 devkit v1 30 pin
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 DEVKIT V1 30
        PIN 28 33 MM WIDTH 51 45 MM HEIGHT 30 PINS DOIT ESP32 DEVKIT V1 30 PIN
      notes: []
      onboard_gpio_connections: []
      oobb_details: []
      part_number: esp32_devkit_v1_30_pin
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        left_reference_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_reference
          default_interface_roles: []
          direction: not_applicable
          functions:
          - EN
          gpio: null
          name: EN
          number: '1'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
        left_reference_10:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO27
          number: '10'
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
          x_mm: null
          y_mm: null
        left_reference_11:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO14
          number: '11'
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
          x_mm: null
          y_mm: null
        left_reference_12:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO12
          number: '12'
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
          x_mm: null
          y_mm: null
        left_reference_13:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO13
          number: '13'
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
          x_mm: null
          y_mm: null
        left_reference_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_reference
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '14'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        left_reference_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: left_reference
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VIN
          gpio: null
          name: VIN
          number: '15'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        left_reference_2:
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
          connector: left_reference
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO36
          number: '2'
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
          x_mm: null
          y_mm: null
        left_reference_3:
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
          connector: left_reference
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO39
          number: '3'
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
          x_mm: null
          y_mm: null
        left_reference_4:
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
          connector: left_reference
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 34
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO34
          number: '4'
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
          x_mm: null
          y_mm: null
        left_reference_5:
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
          connector: left_reference
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 35
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO35
          number: '5'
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
          x_mm: null
          y_mm: null
        left_reference_6:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 32
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO32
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_reference_7:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 33
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO33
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        left_reference_8:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions:
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO25
          number: '8'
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
          x_mm: null
          y_mm: null
        left_reference_9:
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
          connector: left_reference
          default_interface_roles: []
          direction: bidirectional
          functions:
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO26
          number: '9'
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
          x_mm: null
          y_mm: null
        right_reference_1:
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
          connector: right_reference
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO23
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_10:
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
          connector: right_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO16
          number: '10'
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
        right_reference_11:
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
          connector: right_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO4
          number: '11'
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
          x_mm: null
          y_mm: null
        right_reference_12:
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
          connector: right_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO2
          number: '12'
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
          x_mm: null
          y_mm: null
        right_reference_13:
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
          connector: right_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO15
          number: '13'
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
          x_mm: null
          y_mm: null
        right_reference_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_reference
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '14'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        right_reference_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: right_reference
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          gpio: null
          name: 3V3
          number: '15'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        right_reference_2:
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
          connector: right_reference
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions: []
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO22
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_3:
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
          connector: right_reference
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions: []
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO1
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_4:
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
          connector: right_reference
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions: []
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO3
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_5:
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
          connector: right_reference
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions: []
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO21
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_6:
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
          connector: right_reference
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO19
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_7:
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
          connector: right_reference
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO18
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        right_reference_8:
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
          connector: right_reference
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions: []
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO5
          number: '8'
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
          x_mm: null
          y_mm: null
        right_reference_9:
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
          connector: right_reference
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO17
          number: '9'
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
        local_file: reference/doit_schematic.pdf
        scope: DOIT schematic 2x15 signal inventory; not carrier dimensions
        sha256: 4f41a0cc695c2eb7344d6c8b970d944286000c05c7b4af48c60b133c811774f5
        title: DOIT V0 schematic, manufacturer drawing mirrored by Zephyr reference
        url: https://embedded-systems-design.github.io/overview-of-the-esp32-devkit-doit-v1/SchematicsforESP32.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_doitESP32devkitV1.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 94a7aa8d3ae6f863d150adb67325e3cff158bb62d0f85521b12813b8489e8f08
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/doitESP32devkitV1/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: d0a1ce5b2ed2c4c97f0a2b031dab81c0569d9bb26ec04f82f162f91f0487b3b8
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
        height: 51.45
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 28.33
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: doit
      taxonomy_15: esp32_devkit_v1_30_pin
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_wroom_32
      taxonomy_5: devkit_v1_30_pin
      taxonomy_6: 28_33_mm_width_51_45_mm_height_30_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_wroom_32
      type_3: devkit_v1_30_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_wroom_32_devkit_v1_30_pin_28_33_mm_width_51_45_mm_height_30_pins_doit_esp32_devkit_v1_30_pin
part_number: esp32_devkit_v1_30_pin
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  left_reference_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_reference
    default_interface_roles: []
    direction: not_applicable
    functions:
    - EN
    gpio: null
    name: EN
    number: '1'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
  left_reference_10:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO27
    number: '10'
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
    x_mm: null
    y_mm: null
  left_reference_11:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO14
    number: '11'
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
    x_mm: null
    y_mm: null
  left_reference_12:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO12
    number: '12'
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
    x_mm: null
    y_mm: null
  left_reference_13:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO13
    number: '13'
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
    x_mm: null
    y_mm: null
  left_reference_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_reference
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '14'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  left_reference_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: left_reference
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VIN
    gpio: null
    name: VIN
    number: '15'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  left_reference_2:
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
    connector: left_reference
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO36
    number: '2'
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
    x_mm: null
    y_mm: null
  left_reference_3:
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
    connector: left_reference
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO39
    number: '3'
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
    x_mm: null
    y_mm: null
  left_reference_4:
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
    connector: left_reference
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 34
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO34
    number: '4'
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
    x_mm: null
    y_mm: null
  left_reference_5:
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
    connector: left_reference
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 35
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO35
    number: '5'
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
    x_mm: null
    y_mm: null
  left_reference_6:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 32
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO32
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_reference_7:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 33
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO33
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  left_reference_8:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions:
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO25
    number: '8'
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
    x_mm: null
    y_mm: null
  left_reference_9:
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
    connector: left_reference
    default_interface_roles: []
    direction: bidirectional
    functions:
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO26
    number: '9'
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
    x_mm: null
    y_mm: null
  right_reference_1:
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
    connector: right_reference
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO23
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_10:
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
    connector: right_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO16
    number: '10'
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
  right_reference_11:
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
    connector: right_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO4
    number: '11'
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
    x_mm: null
    y_mm: null
  right_reference_12:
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
    connector: right_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO2
    number: '12'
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
    x_mm: null
    y_mm: null
  right_reference_13:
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
    connector: right_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO15
    number: '13'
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
    x_mm: null
    y_mm: null
  right_reference_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_reference
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '14'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  right_reference_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: right_reference
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    gpio: null
    name: 3V3
    number: '15'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  right_reference_2:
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
    connector: right_reference
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions: []
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO22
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_3:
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
    connector: right_reference
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions: []
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO1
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_4:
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
    connector: right_reference
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions: []
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO3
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_5:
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
    connector: right_reference
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions: []
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO21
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_6:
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
    connector: right_reference
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO19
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_7:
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
    connector: right_reference
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO18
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  right_reference_8:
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
    connector: right_reference
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions: []
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO5
    number: '8'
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
    x_mm: null
    y_mm: null
  right_reference_9:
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
    connector: right_reference
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO17
    number: '9'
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
  local_file: reference/doit_schematic.pdf
  scope: DOIT schematic 2x15 signal inventory; not carrier dimensions
  sha256: 4f41a0cc695c2eb7344d6c8b970d944286000c05c7b4af48c60b133c811774f5
  title: DOIT V0 schematic, manufacturer drawing mirrored by Zephyr reference
  url: https://embedded-systems-design.github.io/overview-of-the-esp32-devkit-doit-v1/SchematicsforESP32.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_doitESP32devkitV1.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 94a7aa8d3ae6f863d150adb67325e3cff158bb62d0f85521b12813b8489e8f08
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/doitESP32devkitV1/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: d0a1ce5b2ed2c4c97f0a2b031dab81c0569d9bb26ec04f82f162f91f0487b3b8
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
  height: 51.45
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 28.33
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: doit
taxonomy_14_capital: Doit
taxonomy_14_first_letter: d
taxonomy_14_first_letter_upper: D
taxonomy_14_length_1: d
taxonomy_14_length_2: do
taxonomy_14_length_3: doi
taxonomy_14_length_4: doit
taxonomy_14_length_5: doit
taxonomy_14_upper: DOIT
taxonomy_14_upper_length_1: D
taxonomy_14_upper_length_2: DO
taxonomy_14_upper_length_3: DOI
taxonomy_14_upper_length_4: DOIT
taxonomy_14_upper_length_5: DOIT
taxonomy_15: esp32_devkit_v1_30_pin
taxonomy_15_capital: Esp32 Devkit V1.30 Pin
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_DEVKIT_V1_30_PIN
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
taxonomy_5: devkit_v1_30_pin
taxonomy_5_capital: Devkit V1.30 Pin
taxonomy_5_first_letter: d
taxonomy_5_first_letter_upper: D
taxonomy_5_length_1: d
taxonomy_5_length_2: de
taxonomy_5_length_3: dev
taxonomy_5_length_4: devk
taxonomy_5_length_5: devki
taxonomy_5_upper: DEVKIT_V1_30_PIN
taxonomy_5_upper_length_1: D
taxonomy_5_upper_length_2: DE
taxonomy_5_upper_length_3: DEV
taxonomy_5_upper_length_4: DEVK
taxonomy_5_upper_length_5: DEVKI
taxonomy_6: 28_33_mm_width_51_45_mm_height_30_pins
taxonomy_6_capital: 28.33 mm Width 51.45 mm Height 30 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '28'
taxonomy_6_length_3: '28_'
taxonomy_6_length_4: '28_3'
taxonomy_6_length_5: '28_33'
taxonomy_6_upper: 28_33_MM_WIDTH_51_45_MM_HEIGHT_30_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '28'
taxonomy_6_upper_length_3: '28_'
taxonomy_6_upper_length_4: '28_3'
taxonomy_6_upper_length_5: '28_33'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_wroom_32
type_3: devkit_v1_30_pin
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
# Doit ESP32 wroom 32 devkit v1 30 pin

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Doit ESP32 wroom 32 devkit v1 30 pin mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 34.33 × 88.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 46.665 × 58.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 46.665 × 88.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 46.665 × 88.98 × 3 mm | 1 | — |
| [Doit ESP32 wroom 32 devkit v1 30 pin](working.yaml) | Hardware | 28.33 × 51.45 mm | 1 | [5rs3y](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
