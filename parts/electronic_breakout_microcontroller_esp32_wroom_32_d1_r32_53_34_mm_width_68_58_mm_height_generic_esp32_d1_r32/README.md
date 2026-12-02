<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width 68 58 Mm Height Generic Esp32 D1 R32

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width 68 58 Mm Height Generic Esp32 D1 R32. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width 68 58 Mm Height Generic Esp32 D1 R32](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32 |
| md5_6 | 740658 |
| md5_6_alpha | 4iz4o |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_wroom_32 |
| taxonomy_5 | d1_r32 |
| taxonomy_6 | 53_34_mm_width_68_58_mm_height |
| taxonomy_14 | generic |
| taxonomy_15 | esp32_d1_r32 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: null
  headers: unspecified
bip_39_2_word_array:
- inject
- crazy
bip_39_2_word_no_space: injectcrazy
bip_39_2_word_space: inject crazy
bip_39_2_word_underscore: inject_crazy
bip_39_3_word_array:
- inject
- crazy
- diamond
bip_39_3_word_no_space: injectcrazydiamond
bip_39_3_word_space: inject crazy diamond
bip_39_3_word_underscore: inject_crazy_diamond
bip_39_full_array:
- inject
- crazy
- diamond
- element
- slim
- holiday
- arrest
- badge
- travel
- floor
- ring
- capital
bip_39_full_no_space: injectcrazydiamondelementslimholidayarrestbadgetravelfloorringcapital
bip_39_full_space: inject crazy diamond element slim holiday arrest badge travel floor
  ring capital
bip_39_full_underscore: inject_crazy_diamond_element_slim_holiday_arrest_badge_travel_floor_ring_capital
breakout_description: 53_34_mm_width_68_58_mm_height
breakout_pcb_height: 68.58
breakout_pcb_width: 53.34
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
- UNO outline does not establish electrical shield compatibility. Power/ICSP headers,
  mounting holes and physical contact order are not verified; pins are SDK aliases
  only.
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
      - SCL
      sda:
      - SDA
    protocol: i2c
    scl_gpio: 22
    sda_gpio: 21
    signal_status:
      scl: software_alias_only
      sda: software_alias_only
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: d1_uno32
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
      - MISO
      - D12
      mosi:
      - MOSI
      - D11
      sck:
      - SCK
      - D13
      ss:
      - SS
      - D10
    protocol: spi
    sck_gpio: 18
    signal_status:
      miso: software_alias_only
      mosi: software_alias_only
      sck: software_alias_only
      ss: software_alias_only
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 5
    status: documented
    variant: d1_uno32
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
      - RX
      - D0
      tx:
      - TX
      - D1
    protocol: uart
    rx_gpio: 3
    signal_status:
      rx: software_alias_only
      tx: software_alias_only
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 1
    variant: d1_uno32
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 68.58
  pcb_thickness: null
  scope: nominal_catalogue_outline_not_measured
  source_id: original_catalogue
  status: unverified
  width: 53.34
directory: parts/electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: null
form_factor: d1_r32
gpio_summary:
  analog_candidates:
  - 2
  - 4
  - 12
  - 13
  - 14
  - 25
  - 26
  - 27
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
  - 34
  - 35
  - 36
  - 39
id: electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
id_no_class: electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
id_no_size: electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
id_no_type: electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
manufacturer: generic
md5: 740658f4a3dcbcd983188be78b2ee811
md5_10: 740658f4a3
md5_10_upper: 740658F4A3
md5_5: '74065'
md5_5_upper: '74065'
md5_6: '740658'
md5_6_alpha: 4iz4o
md5_6_alpha_upper: 4IZ4O
md5_6_upper: '740658'
memory:
  external_flash_bytes: null
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: not_verified
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width 68
  58 Mm Height Generic Esp32 D1 R32
name_no_class: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm
  Width 68 58 Mm Height Generic Esp32 D1 R32
name_no_size: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width
  68 58 Mm Height Generic Esp32 D1 R32
name_no_type: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width
  68 58 Mm Height Generic Esp32 D1 R32
name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34 Mm Width
  68 58 Mm Height Generic Esp32 D1 R32
name_readable: Generic ESP32 D1 R32 (SDK aliases)
name_space: electronic breakout microcontroller esp32 wroom 32 d1 r32 53 34 mm width
  68 58 mm height generic esp32 d1 r32
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 D1 R32 53 34 MM WIDTH
  68 58 MM HEIGHT GENERIC ESP32 D1 R32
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
      breakout_description: 53_34_mm_width_68_58_mm_height
      breakout_pcb_height: 68.58
      breakout_pcb_width: 53.34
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
      - UNO outline does not establish electrical shield compatibility. Power/ICSP
        headers, mounting holes and physical contact order are not verified; pins
        are SDK aliases only.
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
            - SCL
            sda:
            - SDA
          protocol: i2c
          scl_gpio: 22
          sda_gpio: 21
          signal_status:
            scl: software_alias_only
            sda: software_alias_only
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: d1_uno32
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
            - MISO
            - D12
            mosi:
            - MOSI
            - D11
            sck:
            - SCK
            - D13
            ss:
            - SS
            - D10
          protocol: spi
          sck_gpio: 18
          signal_status:
            miso: software_alias_only
            mosi: software_alias_only
            sck: software_alias_only
            ss: software_alias_only
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 5
          status: documented
          variant: d1_uno32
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
            - RX
            - D0
            tx:
            - TX
            - D1
          protocol: uart
          rx_gpio: 3
          signal_status:
            rx: software_alias_only
            tx: software_alias_only
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 1
          variant: d1_uno32
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 68.58
        pcb_thickness: null
        scope: nominal_catalogue_outline_not_measured
        source_id: original_catalogue
        status: unverified
        width: 53.34
      directory: parts\electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: null
      form_factor: d1_r32
      gpio_summary:
        analog_candidates:
        - 2
        - 4
        - 12
        - 13
        - 14
        - 25
        - 26
        - 27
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
      manufacturer: generic
      memory:
        external_flash_bytes: null
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: not_verified
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
      name_proper: Electronic Breakout Microcontroller Esp32 Wroom 32 D1 R32 53 34
        Mm Width 68 58 Mm Height Generic Esp32 D1 R32
      name_readable: Generic ESP32 D1 R32 (SDK aliases)
      name_space: electronic breakout microcontroller esp32 wroom 32 d1 r32 53 34
        mm width 68 58 mm height generic esp32 d1 r32
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROOM 32 D1 R32 53 34
        MM WIDTH 68 58 MM HEIGHT GENERIC ESP32 D1 R32
      notes: []
      onboard_gpio_connections: []
      oobb_details: []
      part_number: esp32_d1_r32
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: software_aliases_only
      pins:
        A0:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - A0
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A0
          number: A0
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
        A1:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - A1
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A1
          number: A1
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
        A2:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: input
          functions:
          - A2
          gpio: 35
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A2
          number: A2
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
        A3:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: input
          functions:
          - A3
          gpio: 34
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3
          number: A3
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
        A4:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: input
          functions:
          - A4
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A4
          number: A4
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
        A5:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: input
          functions:
          - A5
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A5
          number: A5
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
        D0:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions:
          - D0
          gpio: 3
          input_only: false
          lab_analog_eligible: false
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        D1:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - D1
          gpio: 1
          input_only: false
          lab_analog_eligible: false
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        D10:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - D10
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D10
          number: D10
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
        D11:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - D11
          gpio: 23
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
        D12:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions:
          - D12
          gpio: 19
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
        D13:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions:
          - D13
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: D13
          number: D13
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
        D2:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D2
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D2
          number: D2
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
        D3:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D3
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D3
          number: D3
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
        D4:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D4
          gpio: 17
          input_only: false
          lab_analog_eligible: false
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        D5:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D5
          gpio: 16
          input_only: false
          lab_analog_eligible: false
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        D6:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D6
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D6
          number: D6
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
        D7:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D7
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D7
          number: D7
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
        D8:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D8
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D8
          number: D8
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
        D9:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles: []
          direction: bidirectional
          functions:
          - D9
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: D9
          number: D9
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
        MISO:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions:
          - MISO
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          number: MISO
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
        MOSI:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - MOSI
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
          number: MOSI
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
        RX:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions:
          - RX
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: RX
          number: RX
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
        SCK:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions:
          - SCK
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
          number: SCK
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
        SCL:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions:
          - SCL
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          number: SCL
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
        SDA:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions:
          - SDA
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          number: SDA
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
        SS:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - SS
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SS
          number: SS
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
        TX:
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
          connector: software_alias
          contact_scope: software_alias_not_unique_physical_pad
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - TX
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: TX
          number: TX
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
        local_file: reference/d1_uno32.h
        scope: Primary Espressif Arduino D1 UNO32 software aliases; not a mechanical
          header drawing
        sha256: 4360e81d314c29869825cd35fe8519270d0ad4c27e7c8a7ad90ec79932043f76
        title: board_guide
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/d1_uno32/pins_arduino.h
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_d1_uno32.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: a4ebb686bca3e28ab4e3f9036bd8253cfe2512d4f3ce411ae83d65987393321b
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d1_uno32/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: e2ff9a44a409b64b98b07d2725e3897e004001c77d14030da9d19bc2a49e8bdc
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
        height: 68.58
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 53.34
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: generic
      taxonomy_15: esp32_d1_r32
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_wroom_32
      taxonomy_5: d1_r32
      taxonomy_6: 53_34_mm_width_68_58_mm_height
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_wroom_32
      type_3: d1_r32
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_wroom_32_d1_r32_53_34_mm_width_68_58_mm_height_generic_esp32_d1_r32
part_number: esp32_d1_r32
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: software_aliases_only
pins:
  A0:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - A0
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A0
    number: A0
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
  A1:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - A1
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A1
    number: A1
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
  A2:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: input
    functions:
    - A2
    gpio: 35
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A2
    number: A2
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
  A3:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: input
    functions:
    - A3
    gpio: 34
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3
    number: A3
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
  A4:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: input
    functions:
    - A4
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A4
    number: A4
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
  A5:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: input
    functions:
    - A5
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A5
    number: A5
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
  D0:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions:
    - D0
    gpio: 3
    input_only: false
    lab_analog_eligible: false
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  D1:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - D1
    gpio: 1
    input_only: false
    lab_analog_eligible: false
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  D10:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - D10
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D10
    number: D10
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
  D11:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - D11
    gpio: 23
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
  D12:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions:
    - D12
    gpio: 19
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
  D13:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions:
    - D13
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: D13
    number: D13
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
  D2:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D2
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D2
    number: D2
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
  D3:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D3
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D3
    number: D3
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
  D4:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D4
    gpio: 17
    input_only: false
    lab_analog_eligible: false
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  D5:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D5
    gpio: 16
    input_only: false
    lab_analog_eligible: false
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  D6:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D6
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D6
    number: D6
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
  D7:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D7
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D7
    number: D7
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
  D8:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D8
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D8
    number: D8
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
  D9:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles: []
    direction: bidirectional
    functions:
    - D9
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: D9
    number: D9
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
  MISO:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions:
    - MISO
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    number: MISO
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
  MOSI:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - MOSI
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
    number: MOSI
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
  RX:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions:
    - RX
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: RX
    number: RX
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
  SCK:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions:
    - SCK
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
    number: SCK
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
  SCL:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions:
    - SCL
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    number: SCL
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
  SDA:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions:
    - SDA
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    number: SDA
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
  SS:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - SS
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SS
    number: SS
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
  TX:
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
    connector: software_alias
    contact_scope: software_alias_not_unique_physical_pad
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - TX
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: TX
    number: TX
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
  local_file: reference/d1_uno32.h
  scope: Primary Espressif Arduino D1 UNO32 software aliases; not a mechanical header
    drawing
  sha256: 4360e81d314c29869825cd35fe8519270d0ad4c27e7c8a7ad90ec79932043f76
  title: board_guide
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/master/variants/d1_uno32/pins_arduino.h
- id: interface_variant
  local_file: reference/interface_defaults/esp32_d1_uno32.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: a4ebb686bca3e28ab4e3f9036bd8253cfe2512d4f3ce411ae83d65987393321b
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d1_uno32/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: e2ff9a44a409b64b98b07d2725e3897e004001c77d14030da9d19bc2a49e8bdc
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
  height: 68.58
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 53.34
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
taxonomy_15: esp32_d1_r32
taxonomy_15_capital: Esp32 D1 R32
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_D1_R32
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
taxonomy_5: d1_r32
taxonomy_5_capital: D1 R32
taxonomy_5_first_letter: d
taxonomy_5_first_letter_upper: D
taxonomy_5_length_1: d
taxonomy_5_length_2: d1
taxonomy_5_length_3: d1_
taxonomy_5_length_4: d1_r
taxonomy_5_length_5: d1_r3
taxonomy_5_upper: D1_R32
taxonomy_5_upper_length_1: D
taxonomy_5_upper_length_2: D1
taxonomy_5_upper_length_3: D1_
taxonomy_5_upper_length_4: D1_R
taxonomy_5_upper_length_5: D1_R3
taxonomy_6: 53_34_mm_width_68_58_mm_height
taxonomy_6_capital: 53.34 mm Width 68.58 mm Height
taxonomy_6_first_letter: '5'
taxonomy_6_first_letter_upper: '5'
taxonomy_6_length_1: '5'
taxonomy_6_length_2: '53'
taxonomy_6_length_3: '53_'
taxonomy_6_length_4: '53_3'
taxonomy_6_length_5: '53_34'
taxonomy_6_upper: 53_34_MM_WIDTH_68_58_MM_HEIGHT
taxonomy_6_upper_length_1: '5'
taxonomy_6_upper_length_2: '53'
taxonomy_6_upper_length_3: '53_'
taxonomy_6_upper_length_4: '53_3'
taxonomy_6_upper_length_5: '53_34'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_wroom_32
type_3: d1_r32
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
# Generic ESP32 wroom 32 d1 r32

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Generic ESP32 wroom 32 d1 r32 mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 89 × 103.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 59.34 × 103.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 74.17 × 74.56 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 89 × 103.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 59.34 × 103.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 74.17 × 103.98 × 3 mm | 1 | — |
| [Generic ESP32 wroom 32 d1 r32](working.yaml) | Hardware | 53.34 × 68.58 mm | 1 | [4iz4o](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
