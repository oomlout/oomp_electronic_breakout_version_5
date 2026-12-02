<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20 3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20 3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20 3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4 |
| md5_6 | a96088 |
| md5_6_alpha | 6lx1k |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_pico_d4 |
| taxonomy_5 | pico_kit_20_pin |
| taxonomy_6 | 20_3_mm_width_52_mm_height_20_pins |
| taxonomy_14 | espressif |
| taxonomy_15 | esp32_pico_kit_v4 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: with_headers
  normally_fitted_header_contacts: 34
  total_header_pad_count: 40
bip_39_2_word_array:
- practice
- affair
bip_39_2_word_no_space: practiceaffair
bip_39_2_word_space: practice affair
bip_39_2_word_underscore: practice_affair
bip_39_3_word_array:
- practice
- affair
- bread
bip_39_3_word_no_space: practiceaffairbread
bip_39_3_word_space: practice affair bread
bip_39_3_word_underscore: practice_affair_bread
bip_39_full_array:
- practice
- affair
- bread
- thank
- hybrid
- filter
- loyal
- chimney
- harsh
- robust
- hand
- cool
bip_39_full_no_space: practiceaffairbreadthankhybridfilterloyalchimneyharshrobusthandcool
bip_39_full_space: practice affair bread thank hybrid filter loyal chimney harsh robust
  hand cool
bip_39_full_underscore: practice_affair_bread_thank_hybrid_filter_loyal_chimney_harsh_robust_hand_cool
breakout_description: 20_3_mm_width_52_mm_height_20_pins
breakout_pcb_height: 52
breakout_pcb_width: 20.3
chip:
  family: esp32
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_pico_d4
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
    contact_count: 20
    pitch_mm: 2.54
    row_spacing_mm: null
    source_id: board_guide
  J3:
    contact_count: 20
    pitch_mm: 2.54
    row_spacing_mm: null
    source_id: board_guide
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- PICO-KIT carrier outline and row centres require mechanical transcription; existing
  dimensions remain nominal.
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
      - J2_5
      sda:
      - J2_4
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
    variant: pico32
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
      - J2_6
      mosi:
      - J2_7
      sck:
      - J2_8
      ss:
      - J2_9
      - J2_14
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
    variant: pico32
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
      - J2_12
      tx:
      - J2_13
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
    variant: pico32
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 52
  pcb_thickness: null
  scope: nominal_catalogue_outline_not_measured
  source_id: original_catalogue
  status: unverified
  width: 20.3
directory: parts/electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: micro_usb_b
form_factor: pico_kit_20_pin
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
  - 36
  - 37
  - 38
  - 39
  automatic_firmware_enable: false
  exposed:
  - 1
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
  - 36
  - 37
  - 38
  - 39
  general_io_candidates:
  - 1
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
  - 36
  - 37
  - 38
  - 39
id: electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
id_no_class: electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
id_no_size: electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
id_no_type: electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
manufacturer: espressif
md5: a960886defe700ace12140695769a317
md5_10: a960886def
md5_10_upper: A960886DEF
md5_5: a9608
md5_5_upper: A9608
md5_6: a96088
md5_6_alpha: 6lx1k
md5_6_alpha_upper: 6LX1K
md5_6_upper: A96088
memory:
  external_flash_bytes: 4194304
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: not_verified
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20 3 Mm Width
  52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
name_no_class: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20
  3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
name_no_size: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20
  3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
name_no_type: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20
  3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
name_proper: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin 20
  3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
name_readable: Espressif ESP32-PICO-KIT v4 (40 PCB contacts)
name_space: electronic breakout microcontroller esp32 pico d4 pico kit 20 pin 20 3
  mm width 52 mm height 20 pins espressif esp32 pico kit v4
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 PICO D4 PICO KIT 20 PIN 20 3
  MM WIDTH 52 MM HEIGHT 20 PINS ESPRESSIF ESP32 PICO KIT V4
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
        normally_fitted_header_contacts: 34
        total_header_pad_count: 40
      breakout_description: 20_3_mm_width_52_mm_height_20_pins
      breakout_pcb_height: 52
      breakout_pcb_width: 20.3
      chip:
        family: esp32
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_pico_d4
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
          contact_count: 20
          pitch_mm: 2.54
          row_spacing_mm: null
          source_id: board_guide
        J3:
          contact_count: 20
          pitch_mm: 2.54
          row_spacing_mm: null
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
      - PICO-KIT carrier outline and row centres require mechanical transcription;
        existing dimensions remain nominal.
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
            - J2_5
            sda:
            - J2_4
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
          variant: pico32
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
            - J2_6
            mosi:
            - J2_7
            sck:
            - J2_8
            ss:
            - J2_9
            - J2_14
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
          variant: pico32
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
            - J2_12
            tx:
            - J2_13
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
          variant: pico32
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 52
        pcb_thickness: null
        scope: nominal_catalogue_outline_not_measured
        source_id: original_catalogue
        status: unverified
        width: 20.3
      directory: parts\electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: micro_usb_b
      form_factor: pico_kit_20_pin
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
        - 36
        - 37
        - 38
        - 39
        automatic_firmware_enable: false
        exposed:
        - 1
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
        - 36
        - 37
        - 38
        - 39
        general_io_candidates:
        - 1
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
        - 36
        - 37
        - 38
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
        external_flash_bytes: 4194304
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: not_verified
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
      name_proper: Electronic Breakout Microcontroller Esp32 Pico D4 Pico Kit 20 Pin
        20 3 Mm Width 52 Mm Height 20 Pins Espressif Esp32 Pico Kit V4
      name_readable: Espressif ESP32-PICO-KIT v4 (40 PCB contacts)
      name_space: electronic breakout microcontroller esp32 pico d4 pico kit 20 pin
        20 3 mm width 52 mm height 20 pins espressif esp32 pico kit v4
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 PICO D4 PICO KIT 20 PIN
        20 3 MM WIDTH 52 MM HEIGHT 20 PINS ESPRESSIF ESP32 PICO KIT V4
      notes:
      - Physical header contacts include supply, ground and reserved contacts; contact
        count is not GPIO count.
      onboard_gpio_connections: []
      oobb_details: []
      part_number: esp32_pico_kit_v4
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        J2_1:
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
          - GPIO8
          - SD_DATA1
          - SPID
          - HS1_DATA1 (See 1)
          - U2CTS
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_SD1 (FSD1)
          number: '1'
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
          x_mm: null
          y_mm: null
        J2_10:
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
          - SD_DATA3
          - SPIWP
          - HS1_DATA3
          - U1TXD
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO10
          number: '10'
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
          x_mm: null
          y_mm: null
        J2_11:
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
          - SD_DATA2
          - SPIHD
          - HS1_DATA2
          - U1RXD
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO9
          number: '11'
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
          x_mm: null
          y_mm: null
        J2_12:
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
          connector: J2
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions:
          - GPIO3
          - U0RXD (See 3)
          - CLK_OUT2
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: RXD0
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_13:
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
          connector: J2
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions:
          - GPIO1
          - U0TXD (See 3)
          - CLK_OUT3
          - EMAC_RXD2
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: TXD0
          number: '13'
          restrictions: []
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
        J2_14:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - ADC1_CH7
          - RTC_GPIO5
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO35
          number: '14'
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
        J2_15:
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
          default_interface_roles: []
          direction: bidirectional
          functions:
          - ADC1_CH6
          - RTC_GPIO4
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO34
          number: '15'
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
        J2_16:
          adc_channel: 2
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
          - GPIO38
          - ADC1_CH2
          - RTC_GPIO2
          gpio: 38
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO38
          number: '16'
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
        J2_17:
          adc_channel: 1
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
          - GPIO37
          - ADC1_CH1
          - RTC_GPIO1
          gpio: 37
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: IO37
          number: '17'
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
        J2_18:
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
          - EN
          gpio: null
          manufacturer_pin_type: I
          name: EN
          number: '18'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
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
          - Ground
          - GND
          gpio: null
          manufacturer_pin_type: P
          name: GND
          number: '19'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        J2_2:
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
          - GPIO7
          - SD_DATA0
          - SPIQ
          - HS1_DATA0 (See 1)
          - U2RTS
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_SD3 (FSD3)
          number: '2'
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
          x_mm: null
          y_mm: null
        J2_20:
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
          - VDD33 (3V3)
          gpio: null
          manufacturer_pin_type: P
          name: VDD33 (3V3)
          number: '20'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        J2_3:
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
          - GPIO6
          - SD_CLK
          - SPICLK
          - HS1_CLK (See 1)
          - U1CTS
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_CLK (FCLK)
          number: '3'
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
          x_mm: null
          y_mm: null
        J2_4:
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
          connector: J2
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions:
          - GPIO21
          - VSPIHD
          - EMAC_TX_EN
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO21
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
        J2_5:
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
          connector: J2
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions:
          - GPIO22
          - VSPIWP
          - U0RTS
          - EMAC_TXD1
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO22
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
        J2_6:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions:
          - GPIO19
          - VSPIQ
          - U0CTS
          - EMAC_TXD0
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO19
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
        J2_7:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions:
          - GPIO23
          - VSPID
          - HS1_STROBE
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO23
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
        J2_8:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions:
          - GPIO18
          - VSPICLK
          - HS1_DATA7
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO18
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J2_9:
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
          connector: J2
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions:
          - GPIO5
          - VSPICS0
          - HS1_DATA6
          - EMAC_RX_CLK
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO5
          number: '9'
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
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO16
          - HS1_DATA4 (See 1)
          - U2RXD
          - EMAC_CLK_OUT
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_CS (FCS)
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
        J3_10:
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
          functions:
          - GPIO27
          - ADC2_CH7
          - TOUCH7
          - RTC_GPIO17 EMAC_RX_DV
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO27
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
          - ADC2_CH6
          - TOUCH6
          - RTC_GPIO16
          - MTMS
          - HSPICLK
          - HS2_CLK
          - SD_CLK
          - EMAC_TXD2
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO14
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
          source_id: board_guide
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        J3_12:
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
          - ADC2_CH5
          - TOUCH5
          - RTC_GPIO15
          - MTDI (See 4)
          - HSPIQ
          - HS2_DATA2
          - SD_DATA2
          - EMAC_TXD3
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO12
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
        J3_13:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - ADC2_CH4
          - TOUCH4
          - RTC_GPIO14
          - MTCK
          - HSPID
          - HS2_DATA3
          - SD_DATA3
          - EMAC_RX_ER
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO13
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
        J3_14:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - ADC2_CH3
          - TOUCH3
          - RTC_GPIO13
          - MTDO
          - HSPICS0 HS2_CMD
          - SD_CMD
          - EMAC_RXD3
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO15
          number: '14'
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
        J3_15:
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
          functions:
          - ADC2_CH2
          - TOUCH2
          - RTC_GPIO12
          - HSPIWP
          - HS2_DATA0
          - SD_DATA0
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO2
          number: '15'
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
        J3_16:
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
          - ADC2_CH0
          - TOUCH0
          - RTC_GPIO10
          - HSPIHD
          - HS2_DATA1
          - SD_DATA1
          - EMAC_TX_ER
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO4
          number: '16'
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
          x_mm: null
          y_mm: null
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
          - ADC2_CH1
          - TOUCH1
          - RTC_GPIO11
          - CLK_OUT1 EMAC_TX_CLK
          gpio: 11
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO0
          number: '17'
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
          x_mm: null
          y_mm: null
        J3_18:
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
          - 3.3 V power supply
          - VDD33 (3V3)
          gpio: null
          manufacturer_pin_type: P
          name: VDD33 (3V3)
          number: '18'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        J3_19:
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
          manufacturer_pin_type: P
          name: GND
          number: '19'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: ground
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
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO17
          - HS1_DATA5 (See 1)
          - U2TXD
          - EMAC_CLK_OUT_180
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_SD0 (FSD0)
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
        J3_20:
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
          - 5 V power supply
          - EXT_5V (5V)
          gpio: null
          manufacturer_pin_type: P
          name: EXT_5V (5V)
          number: '20'
          restrictions: []
          signal_types: []
          source_id: board_guide
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        J3_3:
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
          - GPIO11
          - SD_CMD
          - SPICS0
          - HS1_CMD (See 1)
          - U1RTS
          gpio: 11
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: FLASH_SD2 (FSD2)
          number: '3'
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
          x_mm: null
          y_mm: null
        J3_4:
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
          connector: J3
          default_interface_roles: []
          direction: input
          functions:
          - GPIO36
          - ADC1_CH0
          - RTC_GPIO0
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: SENSOR_VP (FSVP)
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
        J3_5:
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
          connector: J3
          default_interface_roles: []
          direction: input
          functions:
          - GPIO39
          - ADC1_CH3
          - RTC_GPIO3
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I
          name: SENSOR_VN (FSVN)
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
        J3_6:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO25
          - DAC_1
          - ADC2_CH8
          - RTC_GPIO6
          - EMAC_RXD0
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO25
          number: '6'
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
        J3_7:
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
          connector: J3
          default_interface_roles: []
          direction: bidirectional
          functions:
          - GPIO26
          - DAC_2
          - ADC2_CH9
          - RTC_GPIO7
          - EMAC_RXD1
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO26
          number: '7'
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
        J3_8:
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
          - 32K_XP (See 2a)
          - ADC1_CH4
          - TOUCH9
          - RTC_GPIO9
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO32
          number: '8'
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
          x_mm: null
          y_mm: null
        J3_9:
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
          - 32K_XN (See 2b)
          - ADC1_CH5
          - TOUCH8
          - RTC_GPIO8
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          manufacturer_pin_type: I/O
          name: IO33
          number: '9'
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
        scope: Board identity, connector pinout and documented functions
        title: esp32-pico-kit manufacturer guide
        url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-pico-kit/user_guide.html
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/esp32-pico-kit-v4_schematic.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: 85b1cf2b4bb234074f9b1cd74860a49e9672042a752e02cf104177e87c8ccfb8
        title: ESP32-PICO-KIT v4 schematic
        url: https://dl.espressif.com/dl/schematics/esp32-pico-kit-v4_schematic.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_pico32.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 133dd74f0d5edb9cd047e2578216d638fb80eba5738bd890aaf8d14374cbc261
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/pico32/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: c7fe74fa266fc1f65665f984a4e5d1cab6b0056edfbb6db5736504e9bd778aa9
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
        height: 52
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 20.3
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: espressif
      taxonomy_15: esp32_pico_kit_v4
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_pico_d4
      taxonomy_5: pico_kit_20_pin
      taxonomy_6: 20_3_mm_width_52_mm_height_20_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_pico_d4
      type_3: pico_kit_20_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_pico_d4_pico_kit_20_pin_20_3_mm_width_52_mm_height_20_pins_espressif_esp32_pico_kit_v4
part_number: esp32_pico_kit_v4
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  J2_1:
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
    - GPIO8
    - SD_DATA1
    - SPID
    - HS1_DATA1 (See 1)
    - U2CTS
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_SD1 (FSD1)
    number: '1'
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
    x_mm: null
    y_mm: null
  J2_10:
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
    - SD_DATA3
    - SPIWP
    - HS1_DATA3
    - U1TXD
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO10
    number: '10'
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
    x_mm: null
    y_mm: null
  J2_11:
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
    - SD_DATA2
    - SPIHD
    - HS1_DATA2
    - U1RXD
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO9
    number: '11'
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
    x_mm: null
    y_mm: null
  J2_12:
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
    connector: J2
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions:
    - GPIO3
    - U0RXD (See 3)
    - CLK_OUT2
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: RXD0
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_13:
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
    connector: J2
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions:
    - GPIO1
    - U0TXD (See 3)
    - CLK_OUT3
    - EMAC_RXD2
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: TXD0
    number: '13'
    restrictions: []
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
  J2_14:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - ADC1_CH7
    - RTC_GPIO5
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO35
    number: '14'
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
  J2_15:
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
    default_interface_roles: []
    direction: bidirectional
    functions:
    - ADC1_CH6
    - RTC_GPIO4
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO34
    number: '15'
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
  J2_16:
    adc_channel: 2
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
    - GPIO38
    - ADC1_CH2
    - RTC_GPIO2
    gpio: 38
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO38
    number: '16'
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
  J2_17:
    adc_channel: 1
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
    - GPIO37
    - ADC1_CH1
    - RTC_GPIO1
    gpio: 37
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: IO37
    number: '17'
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
  J2_18:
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
    - EN
    gpio: null
    manufacturer_pin_type: I
    name: EN
    number: '18'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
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
    - Ground
    - GND
    gpio: null
    manufacturer_pin_type: P
    name: GND
    number: '19'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  J2_2:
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
    - GPIO7
    - SD_DATA0
    - SPIQ
    - HS1_DATA0 (See 1)
    - U2RTS
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_SD3 (FSD3)
    number: '2'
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
    x_mm: null
    y_mm: null
  J2_20:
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
    - VDD33 (3V3)
    gpio: null
    manufacturer_pin_type: P
    name: VDD33 (3V3)
    number: '20'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  J2_3:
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
    - GPIO6
    - SD_CLK
    - SPICLK
    - HS1_CLK (See 1)
    - U1CTS
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_CLK (FCLK)
    number: '3'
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
    x_mm: null
    y_mm: null
  J2_4:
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
    connector: J2
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions:
    - GPIO21
    - VSPIHD
    - EMAC_TX_EN
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO21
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
  J2_5:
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
    connector: J2
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions:
    - GPIO22
    - VSPIWP
    - U0RTS
    - EMAC_TXD1
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO22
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
  J2_6:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions:
    - GPIO19
    - VSPIQ
    - U0CTS
    - EMAC_TXD0
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO19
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
  J2_7:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions:
    - GPIO23
    - VSPID
    - HS1_STROBE
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO23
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
  J2_8:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions:
    - GPIO18
    - VSPICLK
    - HS1_DATA7
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO18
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J2_9:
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
    connector: J2
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions:
    - GPIO5
    - VSPICS0
    - HS1_DATA6
    - EMAC_RX_CLK
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO5
    number: '9'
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
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO16
    - HS1_DATA4 (See 1)
    - U2RXD
    - EMAC_CLK_OUT
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_CS (FCS)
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
  J3_10:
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
    functions:
    - GPIO27
    - ADC2_CH7
    - TOUCH7
    - RTC_GPIO17 EMAC_RX_DV
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO27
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
    - ADC2_CH6
    - TOUCH6
    - RTC_GPIO16
    - MTMS
    - HSPICLK
    - HS2_CLK
    - SD_CLK
    - EMAC_TXD2
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO14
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
    source_id: board_guide
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  J3_12:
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
    - ADC2_CH5
    - TOUCH5
    - RTC_GPIO15
    - MTDI (See 4)
    - HSPIQ
    - HS2_DATA2
    - SD_DATA2
    - EMAC_TXD3
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO12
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
  J3_13:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - ADC2_CH4
    - TOUCH4
    - RTC_GPIO14
    - MTCK
    - HSPID
    - HS2_DATA3
    - SD_DATA3
    - EMAC_RX_ER
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO13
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
  J3_14:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - ADC2_CH3
    - TOUCH3
    - RTC_GPIO13
    - MTDO
    - HSPICS0 HS2_CMD
    - SD_CMD
    - EMAC_RXD3
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO15
    number: '14'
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
  J3_15:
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
    functions:
    - ADC2_CH2
    - TOUCH2
    - RTC_GPIO12
    - HSPIWP
    - HS2_DATA0
    - SD_DATA0
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO2
    number: '15'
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
  J3_16:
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
    - ADC2_CH0
    - TOUCH0
    - RTC_GPIO10
    - HSPIHD
    - HS2_DATA1
    - SD_DATA1
    - EMAC_TX_ER
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO4
    number: '16'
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
    x_mm: null
    y_mm: null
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
    - ADC2_CH1
    - TOUCH1
    - RTC_GPIO11
    - CLK_OUT1 EMAC_TX_CLK
    gpio: 11
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO0
    number: '17'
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
    x_mm: null
    y_mm: null
  J3_18:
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
    - 3.3 V power supply
    - VDD33 (3V3)
    gpio: null
    manufacturer_pin_type: P
    name: VDD33 (3V3)
    number: '18'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  J3_19:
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
    manufacturer_pin_type: P
    name: GND
    number: '19'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: ground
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
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO17
    - HS1_DATA5 (See 1)
    - U2TXD
    - EMAC_CLK_OUT_180
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_SD0 (FSD0)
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
  J3_20:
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
    - 5 V power supply
    - EXT_5V (5V)
    gpio: null
    manufacturer_pin_type: P
    name: EXT_5V (5V)
    number: '20'
    restrictions: []
    signal_types: []
    source_id: board_guide
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  J3_3:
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
    - GPIO11
    - SD_CMD
    - SPICS0
    - HS1_CMD (See 1)
    - U1RTS
    gpio: 11
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: FLASH_SD2 (FSD2)
    number: '3'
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
    x_mm: null
    y_mm: null
  J3_4:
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
    connector: J3
    default_interface_roles: []
    direction: input
    functions:
    - GPIO36
    - ADC1_CH0
    - RTC_GPIO0
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: SENSOR_VP (FSVP)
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
  J3_5:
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
    connector: J3
    default_interface_roles: []
    direction: input
    functions:
    - GPIO39
    - ADC1_CH3
    - RTC_GPIO3
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I
    name: SENSOR_VN (FSVN)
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
  J3_6:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO25
    - DAC_1
    - ADC2_CH8
    - RTC_GPIO6
    - EMAC_RXD0
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO25
    number: '6'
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
  J3_7:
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
    connector: J3
    default_interface_roles: []
    direction: bidirectional
    functions:
    - GPIO26
    - DAC_2
    - ADC2_CH9
    - RTC_GPIO7
    - EMAC_RXD1
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO26
    number: '7'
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
  J3_8:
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
    - 32K_XP (See 2a)
    - ADC1_CH4
    - TOUCH9
    - RTC_GPIO9
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO32
    number: '8'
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
    x_mm: null
    y_mm: null
  J3_9:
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
    - 32K_XN (See 2b)
    - ADC1_CH5
    - TOUCH8
    - RTC_GPIO8
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    manufacturer_pin_type: I/O
    name: IO33
    number: '9'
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
  scope: Board identity, connector pinout and documented functions
  title: esp32-pico-kit manufacturer guide
  url: https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-pico-kit/user_guide.html
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/esp32-pico-kit-v4_schematic.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: 85b1cf2b4bb234074f9b1cd74860a49e9672042a752e02cf104177e87c8ccfb8
  title: ESP32-PICO-KIT v4 schematic
  url: https://dl.espressif.com/dl/schematics/esp32-pico-kit-v4_schematic.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_pico32.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 133dd74f0d5edb9cd047e2578216d638fb80eba5738bd890aaf8d14374cbc261
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/pico32/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: c7fe74fa266fc1f65665f984a4e5d1cab6b0056edfbb6db5736504e9bd778aa9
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
  height: 52
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 20.3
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
taxonomy_15: esp32_pico_kit_v4
taxonomy_15_capital: Esp32 Pico Kit V4
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_PICO_KIT_V4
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
taxonomy_4: esp32_pico_d4
taxonomy_4_capital: Esp32 Pico D4
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_PICO_D4
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: pico_kit_20_pin
taxonomy_5_capital: Pico Kit 20 Pin
taxonomy_5_first_letter: p
taxonomy_5_first_letter_upper: P
taxonomy_5_length_1: p
taxonomy_5_length_2: pi
taxonomy_5_length_3: pic
taxonomy_5_length_4: pico
taxonomy_5_length_5: pico_
taxonomy_5_upper: PICO_KIT_20_PIN
taxonomy_5_upper_length_1: P
taxonomy_5_upper_length_2: PI
taxonomy_5_upper_length_3: PIC
taxonomy_5_upper_length_4: PICO
taxonomy_5_upper_length_5: PICO_
taxonomy_6: 20_3_mm_width_52_mm_height_20_pins
taxonomy_6_capital: 20 3 mm Width 52 mm Height 20 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '20'
taxonomy_6_length_3: '20_'
taxonomy_6_length_4: '20_3'
taxonomy_6_length_5: '20_3_'
taxonomy_6_upper: 20_3_MM_WIDTH_52_MM_HEIGHT_20_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '20'
taxonomy_6_upper_length_3: '20_'
taxonomy_6_upper_length_4: '20_3'
taxonomy_6_upper_length_5: '20_3_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_pico_d4
type_3: pico_kit_20_pin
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
# Espressif ESP32 Pico d4 Pico kit 20 pin

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Espressif ESP32 Pico d4 Pico kit 20 pin mounting plates](presentation/images/standard-layouts.png)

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
| [Espressif ESP32 Pico d4 Pico kit 20 pin](working.yaml) | Hardware | 20.3 × 52 mm | 1 | [6lx1k](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
