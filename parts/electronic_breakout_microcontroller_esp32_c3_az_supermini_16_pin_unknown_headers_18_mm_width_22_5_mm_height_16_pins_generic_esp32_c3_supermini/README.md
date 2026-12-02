<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini |
| md5_6 | ef9f0d |
| md5_6_alpha | 9cl59 |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_c3_az |
| taxonomy_5 | supermini_16_pin |
| taxonomy_7 | unknown_headers |
| taxonomy_8 | 18_mm_width_22_5_mm_height_16_pins |
| taxonomy_14 | generic |
| taxonomy_15 | esp32_c3_supermini |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  headers: unknown_headers
bip_39_2_word_array:
- usage
- wear
bip_39_2_word_no_space: usagewear
bip_39_2_word_space: usage wear
bip_39_2_word_underscore: usage_wear
bip_39_3_word_array:
- usage
- wear
- fine
bip_39_3_word_no_space: usagewearfine
bip_39_3_word_space: usage wear fine
bip_39_3_word_underscore: usage_wear_fine
bip_39_full_array:
- usage
- wear
- fine
- eye
- banner
- forum
- round
- nasty
- firm
- chunk
- friend
- family
bip_39_full_no_space: usagewearfineeyebannerforumroundnastyfirmchunkfriendfamily
bip_39_full_space: usage wear fine eye banner forum round nasty firm chunk friend
  family
bip_39_full_underscore: usage_wear_fine_eye_banner_forum_round_nasty_firm_chunk_friend_family
breakout_description: 18_mm_width_22_5_mm_height_16_pins
breakout_pcb_height: 22.5
breakout_pcb_width: 18
chip:
  family: esp32_c3
  manufacturer: espressif
  oomp_id: electronic_ic_qfn_32_microcontroller_esp32_espressif_esp32_c3_az
  part_number: esp32_c3_az
  pinout_source_id: chip_datasheet
  revision: v1.1 (observed with esptool)
  source_id: chip_datasheet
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
  origin: null
  units: mm
  view: null
data_gaps:
- Nominal outline comes from the supplied OOMP catalogue; pad centres, PCB thickness
  and hole measurements remain null.
- User identifies the attached board as mini; SuperMini carrier revision and LED polarity
  have not been visually confirmed.
- The catalogue calls its chip FN4; esptool identifies this attached unit as C3 AZ
  revision v1.1. Chip taxonomy reflects the attached AZ.
- GPIO2/8/9 are reserved strapping/onboard controls. GPIO12-17 flash and GPIO18/19
  USB are not offered.
- Only exposed GPIO0-10/20/21 exist in this profile. ADC controls use ADC1 GPIO0/1/3/4;
  GPIO5 ADC2 is omitted.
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
      - gpio_9
      sda:
      - gpio_8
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
      - gpio_5
      mosi:
      - gpio_6
      sck:
      - gpio_4
      ss:
      - gpio_7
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
      - gpio_20
      tx:
      - gpio_21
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
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: 1ca97eef3a6782af03417f25e3c9b187549badc7664957687b511e76bbc68cba
dimensions_mm:
  assembled_height: null
  height: 22.5
  pcb_thickness: null
  scope: nominal_outline_from_user_oomp_catalogue
  source_id: user_catalogue
  width: 18
directory: parts/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
electrical:
  gpio_5v_tolerant: false
form_factor: supermini_16_pin
gpio_summary:
  analog_candidates:
  - 0
  - 1
  - 2
  - 3
  - 4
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
  - 20
  - 21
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
  - 10
  - 20
  - 21
id: electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
id_no_class: electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
id_no_size: electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
id_no_type: electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
interface_defaults_version: 1
is_device_specific_reference: true
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids: []
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
manufacturer: generic
md5: ef9f0d5b289124b76f1c9957451573a9
md5_10: ef9f0d5b28
md5_10_upper: EF9F0D5B28
md5_5: ef9f0
md5_5_upper: EF9F0
md5_6: ef9f0d
md5_6_alpha: 9cl59
md5_6_alpha_upper: 9CL59
md5_6_upper: EF9F0D
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: none_shown_in_captured_manufacturer_sources
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown Headers
  18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
name_no_class: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown
  Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
name_no_size: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown
  Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
name_no_type: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown
  Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
name_proper: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin Unknown
  Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
name_readable: ESP32-C3 SuperMini (16 pin) (observed AZ silicon; carrier unverified)
name_space: electronic breakout microcontroller esp32 c3 az supermini 16 pin unknown
  headers 18 mm width 22 5 mm height 16 pins generic esp32 c3 supermini
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 AZ SUPERMINI 16 PIN UNKNOWN
  HEADERS 18 MM WIDTH 22 5 MM HEIGHT 16 PINS GENERIC ESP32 C3 SUPERMINI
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
        headers: unknown_headers
      breakout_description: 18_mm_width_22_5_mm_height_16_pins
      breakout_pcb_height: 22.5
      breakout_pcb_width: 18
      chip:
        family: esp32_c3
        manufacturer: espressif
        oomp_id: electronic_ic_qfn_32_microcontroller_esp32_espressif_esp32_c3_az
        part_number: esp32_c3_az
        pinout_source_id: chip_datasheet
        revision: v1.1 (observed with esptool)
        source_id: chip_datasheet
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
        origin: null
        units: mm
        view: null
      data_gaps:
      - Nominal outline comes from the supplied OOMP catalogue; pad centres, PCB thickness
        and hole measurements remain null.
      - User identifies the attached board as mini; SuperMini carrier revision and
        LED polarity have not been visually confirmed.
      - The catalogue calls its chip FN4; esptool identifies this attached unit as
        C3 AZ revision v1.1. Chip taxonomy reflects the attached AZ.
      - GPIO2/8/9 are reserved strapping/onboard controls. GPIO12-17 flash and GPIO18/19
        USB are not offered.
      - Only exposed GPIO0-10/20/21 exist in this profile. ADC controls use ADC1 GPIO0/1/3/4;
        GPIO5 ADC2 is omitted.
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
            - gpio_9
            sda:
            - gpio_8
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
            - gpio_5
            mosi:
            - gpio_6
            sck:
            - gpio_4
            ss:
            - gpio_7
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
            - gpio_20
            tx:
            - gpio_21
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
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: 1ca97eef3a6782af03417f25e3c9b187549badc7664957687b511e76bbc68cba
      dimensions_mm:
        assembled_height: null
        height: 22.5
        pcb_thickness: null
        scope: nominal_outline_from_user_oomp_catalogue
        source_id: user_catalogue
        width: 18
      directory: parts\electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
      electrical:
        gpio_5v_tolerant: false
      form_factor: supermini_16_pin
      gpio_summary:
        analog_candidates:
        - 0
        - 1
        - 2
        - 3
        - 4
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
        - 20
        - 21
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
        - 10
        - 20
        - 21
      interface_defaults_version: 1
      is_device_specific_reference: true
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      legacy_ids: []
      manufacturer: generic
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: none_shown_in_captured_manufacturer_sources
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
      name_proper: Electronic Breakout Microcontroller Esp32 C3 Az Supermini 16 Pin
        Unknown Headers 18 Mm Width 22 5 Mm Height 16 Pins Generic Esp32 C3 Supermini
      name_readable: ESP32-C3 SuperMini (16 pin) (observed AZ silicon; carrier unverified)
      name_space: electronic breakout microcontroller esp32 c3 az supermini 16 pin
        unknown headers 18 mm width 22 5 mm height 16 pins generic esp32 c3 supermini
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 C3 AZ SUPERMINI 16 PIN
        UNKNOWN HEADERS 18 MM WIDTH 22 5 MM HEIGHT 16 PINS GENERIC ESP32 C3 SUPERMINI
      notes: []
      onboard_gpio_connections: []
      oobb_details: []
      part_number: esp32_c3_supermini
      pinout_status: documented_contact_inventory
      pins:
        3v3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: row_5v
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          geometry_source_id: null
          gpio: null
          name: 3V3
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
          number: '3'
          restrictions: []
          signal_types: []
          source_id: supermini_board
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        5v:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: row_5v
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          geometry_source_id: null
          gpio: null
          name: 5V
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
          number: '1'
          restrictions: []
          signal_types: []
          source_id: supermini_board
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        gnd:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: row_5v
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          geometry_source_id: null
          gpio: null
          name: GND
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
          number: '2'
          restrictions: []
          signal_types: []
          source_id: supermini_board
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        gpio_0:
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
          chip_pin_number: '4'
          connector: row_5v
          default_interface_roles: []
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO0
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_1:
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
          chip_pin_number: '5'
          connector: row_5v
          default_interface_roles: []
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 1
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO1
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_10:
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
          chip_pin_number: '16'
          connector: row_gpio5
          default_interface_roles: []
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO10
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_2:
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
          chip_pin_number: '6'
          connector: row_5v
          default_interface_roles: []
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO2
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          - analog
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_20:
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
          chip_pin_number: '27'
          connector: row_gpio5
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO20
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_21:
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
          chip_pin_number: '28'
          connector: row_gpio5
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO21
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_3:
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
          chip_pin_number: '8'
          connector: row_5v
          default_interface_roles: []
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 3
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO3
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_4:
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
          chip_pin_number: '9'
          connector: row_5v
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO4
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_5:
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
          chip_pin_number: '10'
          connector: row_gpio5
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO5
          notes: ADC2 GPIO5 omitted from lab analog controls; use ADC1 GPIO0/1/3/4.
          number: '1'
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_6:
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
          chip_pin_number: '12'
          connector: row_gpio5
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO6
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_7:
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
          chip_pin_number: '13'
          connector: row_gpio5
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO7
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_8:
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
          chip_pin_number: '14'
          connector: row_gpio5
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO8
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
          number: '4'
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        gpio_9:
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
          chip_pin_number: '15'
          connector: row_gpio5
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions: []
          geometry_source_id: null
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO9
          notes: Header GPIO label. Pad coordinates not documented; verify orientation
            from the silkscreen.
          number: '5'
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
          source_id: supermini_board
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
      schema_version: 1
      sources:
      - id: chip_datasheet
        manufacturer: Espressif Systems
        supports: Chip GPIO, ADC1 GPIO0-4, six LEDC channels, one I2C controller;
          not the carrier layout.
        url: https://documentation.espressif.com/esp32-c3_datasheet_en.html
      - id: runtime
        publisher: MicroPython
        supports: 4 MiB C3 runtime, native USB GPIO18/19 and flash offset 0.
        url: https://micropython.org/download/ESP32_GENERIC_C3/
      - flash_bytes: 4194304
        id: attached_device
        mac: 44:b1:76:17:5b:fc
        method: esptool 5.6.0 chip-id on COM4, 2026-10-22
        observed_chip: ESP32-C3 AZ revision v1.1
        supports: Attached chip and flash only; board manufacturer and layout remain
          unknown.
        usb: 303a:1001
      - generator: C:/gh/oomp_electronic_breakout_version_5/working_oomp_populate_microcontroller.py
        id: user_catalogue
        path: C:\gh\oomp_electronic_breakout_version_5\parts_source\electronic_breakout_microcontroller_esp32_c3_fn4_supermini_16_pin_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini\working.yaml
        supports: SuperMini 16 pin style, nominal 18 x 22.5 mm outline; catalogue
          FN4 suffix differs from attached AZ silicon.
      - id: supermini_board
        publisher: Apache NuttX board maintainers
        supports: SuperMini exposed GPIO0-10,20,21; GPIO8 LED and GPIO9 BOOT, carrier
          variants exist.
        url: https://nuttx.apache.org/docs/latest/platforms/risc-v/esp32c3/boards/esp32c3-supermini/index.html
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
        height: 22.5
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 18
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: generic
      taxonomy_15: esp32_c3_supermini
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_c3_az
      taxonomy_5: supermini_16_pin
      taxonomy_6: ''
      taxonomy_7: unknown_headers
      taxonomy_8: 18_mm_width_22_5_mm_height_16_pins
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_c3_az
      type_3: supermini_16_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_c3_az_supermini_16_pin_unknown_headers_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini
part_number: esp32_c3_supermini
pinout_status: documented_contact_inventory
pins:
  3v3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: row_5v
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    geometry_source_id: null
    gpio: null
    name: 3V3
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
    number: '3'
    restrictions: []
    signal_types: []
    source_id: supermini_board
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  5v:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: row_5v
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    geometry_source_id: null
    gpio: null
    name: 5V
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
    number: '1'
    restrictions: []
    signal_types: []
    source_id: supermini_board
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  gnd:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: row_5v
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    geometry_source_id: null
    gpio: null
    name: GND
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
    number: '2'
    restrictions: []
    signal_types: []
    source_id: supermini_board
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  gpio_0:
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
    chip_pin_number: '4'
    connector: row_5v
    default_interface_roles: []
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO0
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_1:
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
    chip_pin_number: '5'
    connector: row_5v
    default_interface_roles: []
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 1
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO1
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_10:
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
    chip_pin_number: '16'
    connector: row_gpio5
    default_interface_roles: []
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO10
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_2:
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
    chip_pin_number: '6'
    connector: row_5v
    default_interface_roles: []
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO2
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    - analog
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_20:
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
    chip_pin_number: '27'
    connector: row_gpio5
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO20
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_21:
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
    chip_pin_number: '28'
    connector: row_gpio5
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO21
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_3:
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
    chip_pin_number: '8'
    connector: row_5v
    default_interface_roles: []
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 3
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO3
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_4:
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
    chip_pin_number: '9'
    connector: row_5v
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO4
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_5:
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
    chip_pin_number: '10'
    connector: row_gpio5
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO5
    notes: ADC2 GPIO5 omitted from lab analog controls; use ADC1 GPIO0/1/3/4.
    number: '1'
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_6:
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
    chip_pin_number: '12'
    connector: row_gpio5
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO6
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_7:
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
    chip_pin_number: '13'
    connector: row_gpio5
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO7
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_8:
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
    chip_pin_number: '14'
    connector: row_gpio5
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO8
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
    number: '4'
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  gpio_9:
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
    chip_pin_number: '15'
    connector: row_gpio5
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions: []
    geometry_source_id: null
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO9
    notes: Header GPIO label. Pad coordinates not documented; verify orientation from
      the silkscreen.
    number: '5'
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
    source_id: supermini_board
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
schema_version: 1
sources:
- id: chip_datasheet
  manufacturer: Espressif Systems
  supports: Chip GPIO, ADC1 GPIO0-4, six LEDC channels, one I2C controller; not the
    carrier layout.
  url: https://documentation.espressif.com/esp32-c3_datasheet_en.html
- id: runtime
  publisher: MicroPython
  supports: 4 MiB C3 runtime, native USB GPIO18/19 and flash offset 0.
  url: https://micropython.org/download/ESP32_GENERIC_C3/
- flash_bytes: 4194304
  id: attached_device
  mac: 44:b1:76:17:5b:fc
  method: esptool 5.6.0 chip-id on COM4, 2026-10-22
  observed_chip: ESP32-C3 AZ revision v1.1
  supports: Attached chip and flash only; board manufacturer and layout remain unknown.
  usb: 303a:1001
- generator: C:/gh/oomp_electronic_breakout_version_5/working_oomp_populate_microcontroller.py
  id: user_catalogue
  path: C:\gh\oomp_electronic_breakout_version_5\parts_source\electronic_breakout_microcontroller_esp32_c3_fn4_supermini_16_pin_18_mm_width_22_5_mm_height_16_pins_generic_esp32_c3_supermini\working.yaml
  supports: SuperMini 16 pin style, nominal 18 x 22.5 mm outline; catalogue FN4 suffix
    differs from attached AZ silicon.
- id: supermini_board
  publisher: Apache NuttX board maintainers
  supports: SuperMini exposed GPIO0-10,20,21; GPIO8 LED and GPIO9 BOOT, carrier variants
    exist.
  url: https://nuttx.apache.org/docs/latest/platforms/risc-v/esp32c3/boards/esp32c3-supermini/index.html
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
  height: 22.5
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 18
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: generic
taxonomy_14_capital: Generic
taxonomy_14_first_letter: g
taxonomy_14_first_letter_upper: G
taxonomy_14_length_1: g
taxonomy_14_length_2: ge
taxonomy_14_length_3: gen
taxonomy_14_length_4: gene
taxonomy_14_length_5: gener
taxonomy_14_upper: GENERIC
taxonomy_14_upper_length_1: G
taxonomy_14_upper_length_2: GE
taxonomy_14_upper_length_3: GEN
taxonomy_14_upper_length_4: GENE
taxonomy_14_upper_length_5: GENER
taxonomy_15: esp32_c3_supermini
taxonomy_15_capital: Esp32 C3 Supermini
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_C3_SUPERMINI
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
taxonomy_4: esp32_c3_az
taxonomy_4_capital: Esp32 C3 Az
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_C3_AZ
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: supermini_16_pin
taxonomy_5_capital: Supermini 16 Pin
taxonomy_5_first_letter: s
taxonomy_5_first_letter_upper: S
taxonomy_5_length_1: s
taxonomy_5_length_2: su
taxonomy_5_length_3: sup
taxonomy_5_length_4: supe
taxonomy_5_length_5: super
taxonomy_5_upper: SUPERMINI_16_PIN
taxonomy_5_upper_length_1: S
taxonomy_5_upper_length_2: SU
taxonomy_5_upper_length_3: SUP
taxonomy_5_upper_length_4: SUPE
taxonomy_5_upper_length_5: SUPER
taxonomy_6: ''
taxonomy_7: unknown_headers
taxonomy_7_capital: Unknown Headers
taxonomy_7_first_letter: u
taxonomy_7_first_letter_upper: U
taxonomy_7_length_1: u
taxonomy_7_length_2: un
taxonomy_7_length_3: unk
taxonomy_7_length_4: unkn
taxonomy_7_length_5: unkno
taxonomy_7_upper: UNKNOWN_HEADERS
taxonomy_7_upper_length_1: U
taxonomy_7_upper_length_2: UN
taxonomy_7_upper_length_3: UNK
taxonomy_7_upper_length_4: UNKN
taxonomy_7_upper_length_5: UNKNO
taxonomy_8: 18_mm_width_22_5_mm_height_16_pins
taxonomy_8_capital: 18 mm Width 22.5 mm Height 16 Pins
taxonomy_8_first_letter: '1'
taxonomy_8_first_letter_upper: '1'
taxonomy_8_length_1: '1'
taxonomy_8_length_2: '18'
taxonomy_8_length_3: '18_'
taxonomy_8_length_4: 18_m
taxonomy_8_length_5: 18_mm
taxonomy_8_upper: 18_MM_WIDTH_22_5_MM_HEIGHT_16_PINS
taxonomy_8_upper_length_1: '1'
taxonomy_8_upper_length_2: '18'
taxonomy_8_upper_length_3: '18_'
taxonomy_8_upper_length_4: 18_M
taxonomy_8_upper_length_5: 18_MM
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_c3_az
type_3: supermini_16_pin
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
