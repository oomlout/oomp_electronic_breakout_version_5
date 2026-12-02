<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4 Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4 Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4 Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro |
| md5_6 | 9f41c5 |
| md5_6_alpha | 67pad |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_wrover |
| taxonomy_5 | lolin_d32_pro |
| taxonomy_6 | 25_4_mm_width_65_mm_height_32_pins |
| taxonomy_14 | wemos |
| taxonomy_15 | lolin_d32_pro |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  headers: unspecified
bip_39_2_word_array:
- palm
- athlete
bip_39_2_word_no_space: palmathlete
bip_39_2_word_space: palm athlete
bip_39_2_word_underscore: palm_athlete
bip_39_3_word_array:
- palm
- athlete
- jacket
bip_39_3_word_no_space: palmathletejacket
bip_39_3_word_space: palm athlete jacket
bip_39_3_word_underscore: palm_athlete_jacket
bip_39_full_array:
- palm
- athlete
- jacket
- brick
- cluster
- knock
- spike
- chronic
- hockey
- nephew
- nephew
- ribbon
bip_39_full_no_space: palmathletejacketbrickclusterknockspikechronichockeynephewnephewribbon
bip_39_full_space: palm athlete jacket brick cluster knock spike chronic hockey nephew
  nephew ribbon
bip_39_full_underscore: palm_athlete_jacket_brick_cluster_knock_spike_chronic_hockey_nephew_nephew_ribbon
breakout_description: 25_4_mm_width_65_mm_height_32_pins
breakout_pcb_height: 65
breakout_pcb_width: 25.4
chip:
  family: esp32
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_wrover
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
  JP1:
    contact_count: 16
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  JP2:
    contact_count: 16
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  P3_i2c:
    contact_count: 4
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  P4_tft:
    contact_count: 10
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
      - JP2_3
      - P3_i2c_3
      sda:
      - JP2_6
      - P3_i2c_4
    protocol: i2c
    scl_gpio: 22
    sda_gpio: 21
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_variant_base
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: d32_pro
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
    - SS expands to TF_CS (GPIO4), shared with the onboard microSD slot; the included
      base header's SS=5 is overridden.
    peripheral: null
    pin_keys:
      miso:
      - JP2_7
      - P4_tft_8
      mosi:
      - JP2_2
      - P4_tft_3
      sck:
      - JP2_8
      - P4_tft_4
      ss:
      - JP2_12
    protocol: spi
    sck_gpio: 18
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_variant_base
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 4
    status: documented
    variant: d32_pro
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
      - JP2_5
      tx:
      - JP2_4
    protocol: uart
    rx_gpio: 3
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_variant_base
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 1
    variant: d32_pro
    variant_scope: board_variant
dimensions_mm:
  assembled_height: null
  height: 65
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: mechanical
  status: manufacturer_drawing
  width: 25.4
directory: parts/electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: micro_usb_b
form_factor: lolin_d32_pro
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
  - 12
  - 13
  - 14
  - 15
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
  - 36
  - 39
id: electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
id_no_class: electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
id_no_size: electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
id_no_type: electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
manufacturer: wemos
md5: 9f41c5dc0dd2c6f7b471436c728a515c
md5_10: 9f41c5dc0d
md5_10_upper: 9F41C5DC0D
md5_5: 9f41c
md5_5_upper: 9F41C
md5_6: 9f41c5
md5_6_alpha: 67pad
md5_6_alpha_upper: 67PAD
md5_6_upper: 9F41C5
memory:
  external_flash_bytes: null
  psram_bytes: null
mounting_hole_candidates:
- diameter_mm: 2.1
  source_id: mechanical
  status: x_and_diameter_only_y_not_dimensioned
  x_mm: -10.7
  y_mm: null
- diameter_mm: 2.1
  source_id: mechanical
  status: x_and_diameter_only_y_not_dimensioned
  x_mm: 10.7
  y_mm: null
mounting_hole_details: []
mounting_hole_status: partially_dimensioned_in_manufacturer_drawing
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4 Mm Width
  65 Mm Height 32 Pins Wemos Lolin D32 Pro
name_no_class: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4
  Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro
name_no_size: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4
  Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro
name_no_type: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4
  Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro
name_proper: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro 25 4 Mm
  Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro
name_readable: LOLIN D32 Pro v2.0
name_space: electronic breakout microcontroller esp32 wrover lolin d32 pro 25 4 mm
  width 65 mm height 32 pins wemos lolin d32 pro
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROVER LOLIN D32 PRO 25 4 MM
  WIDTH 65 MM HEIGHT 32 PINS WEMOS LOLIN D32 PRO
notes:
- Manufacturer page disagrees on PSRAM capacity and lists 4MB/16MB flash variants.
  Memory is deliberately unspecified.
onboard_gpio_connections:
- function: led
  gpio: 5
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
      breakout_description: 25_4_mm_width_65_mm_height_32_pins
      breakout_pcb_height: 65
      breakout_pcb_width: 25.4
      chip:
        family: esp32
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_wrover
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
        JP1:
          contact_count: 16
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        JP2:
          contact_count: 16
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        P3_i2c:
          contact_count: 4
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        P4_tft:
          contact_count: 10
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
            - JP2_3
            - P3_i2c_3
            sda:
            - JP2_6
            - P3_i2c_4
          protocol: i2c
          scl_gpio: 22
          sda_gpio: 21
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_variant_base
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: d32_pro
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
          - SS expands to TF_CS (GPIO4), shared with the onboard microSD slot; the
            included base header's SS=5 is overridden.
          peripheral: null
          pin_keys:
            miso:
            - JP2_7
            - P4_tft_8
            mosi:
            - JP2_2
            - P4_tft_3
            sck:
            - JP2_8
            - P4_tft_4
            ss:
            - JP2_12
          protocol: spi
          sck_gpio: 18
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_variant_base
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 4
          status: documented
          variant: d32_pro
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
            - JP2_5
            tx:
            - JP2_4
          protocol: uart
          rx_gpio: 3
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_variant_base
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 1
          variant: d32_pro
          variant_scope: board_variant
      dimensions_mm:
        assembled_height: null
        height: 65
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: mechanical
        status: manufacturer_drawing
        width: 25.4
      directory: parts\electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: micro_usb_b
      form_factor: lolin_d32_pro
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
        - 12
        - 13
        - 14
        - 15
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
        - 36
        - 39
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: wemos
      memory:
        external_flash_bytes: null
        psram_bytes: null
      mounting_hole_candidates:
      - diameter_mm: 2.1
        source_id: mechanical
        status: x_and_diameter_only_y_not_dimensioned
        x_mm: -10.7
        y_mm: null
      - diameter_mm: 2.1
        source_id: mechanical
        status: x_and_diameter_only_y_not_dimensioned
        x_mm: 10.7
        y_mm: null
      mounting_hole_details: []
      mounting_hole_status: partially_dimensioned_in_manufacturer_drawing
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
      name_proper: Electronic Breakout Microcontroller Esp32 Wrover Lolin D32 Pro
        25 4 Mm Width 65 Mm Height 32 Pins Wemos Lolin D32 Pro
      name_readable: LOLIN D32 Pro v2.0
      name_space: electronic breakout microcontroller esp32 wrover lolin d32 pro 25
        4 mm width 65 mm height 32 pins wemos lolin d32 pro
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 WROVER LOLIN D32 PRO 25
        4 MM WIDTH 65 MM HEIGHT 32 PINS WEMOS LOLIN D32 PRO
      notes:
      - Manufacturer page disagrees on PSRAM capacity and lists 4MB/16MB flash variants.
        Memory is deliberately unspecified.
      onboard_gpio_connections:
      - function: led
        gpio: 5
        source_id: board_guide
      oobb_details: []
      part_number: lolin_d32_pro
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        JP1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          gpio: null
          name: 3V3
          number: '1'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        JP1_10:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_11:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO14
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_12:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_13:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - EN
          gpio: null
          name: EN
          number: '14'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
        JP1_15:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBUS
          gpio: null
          name: VBUS
          number: '15'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        JP1_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBAT
          gpio: null
          name: VBAT
          number: '16'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        JP1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - RESET
          gpio: null
          name: RESET
          number: '2'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: control
          x_mm: null
          y_mm: null
        JP1_3:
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
          connector: JP1
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 36
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO36
          number: '3'
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_4:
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
          connector: JP1
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 39
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO39
          number: '4'
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_5:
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
          connector: JP1
          default_interface_roles: []
          direction: input
          functions: []
          gpio: 34
          input_only: true
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO34
          number: '5'
          restrictions:
          - Input only; no internal pull-up or pull-down.
          routable_peripherals:
          - gpio_matrix_inputs_only
          signal_types:
          - digital
          - analog
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_6:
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
          functions: []
          gpio: 32
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO32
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
        JP1_7:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 33
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO33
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
        JP1_8:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - DAC1
          gpio: 25
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO25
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP1_9:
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
          connector: JP1
          default_interface_roles: []
          direction: bidirectional
          functions:
          - DAC2
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO26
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '1'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        JP2_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - NC
          gpio: null
          name: NC
          number: '10'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: not_connected
          x_mm: null
          y_mm: null
        JP2_11:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - NC
          gpio: null
          name: NC
          number: '11'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: not_connected
          x_mm: null
          y_mm: null
        JP2_12:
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
          connector: JP2
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          functions: []
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO4
          number: '12'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_13:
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
          connector: JP2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO0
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_14:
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
          connector: JP2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO2
          number: '14'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_15:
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
          connector: JP2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO15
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '16'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        JP2_2:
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
          connector: JP2
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO23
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
        JP2_3:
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
          connector: JP2
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions: []
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO22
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
        JP2_4:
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
          connector: JP2
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          functions: []
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO1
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
        JP2_5:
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
          connector: JP2
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          functions: []
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO3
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
        JP2_6:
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
          connector: JP2
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions: []
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO21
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_7:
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
          connector: JP2
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO19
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_8:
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
          connector: JP2
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        JP2_9:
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
          connector: JP2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO5
          number: '9'
          restrictions:
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: led'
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
        P3_i2c_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P3_i2c
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3V3
          gpio: null
          name: 3V3
          number: '1'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        P3_i2c_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P3_i2c
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '2'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        P3_i2c_3:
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
          connector: P3_i2c
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          functions: []
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO22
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
        P3_i2c_4:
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
          connector: P3_i2c
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          functions: []
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        P4_tft_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P4_tft
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBAT
          gpio: null
          name: VBAT
          number: '1'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        P4_tft_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P4_tft
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '10'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        P4_tft_2:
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
          connector: P4_tft
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 32
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO32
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
        P4_tft_3:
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
          connector: P4_tft
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          functions: []
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO23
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
        P4_tft_4:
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
          connector: P4_tft
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          functions: []
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO18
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
        P4_tft_5:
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
          connector: P4_tft
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO14
          number: '5'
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        P4_tft_6:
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
          connector: P4_tft
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO27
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        P4_tft_7:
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
          connector: P4_tft
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 33
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO33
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
        P4_tft_8:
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
          connector: P4_tft
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          functions: []
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: IO19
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
          source_id: schematic
          surface: unspecified
          type: gpio
          x_mm: null
          y_mm: null
        P4_tft_9:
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
          connector: P4_tft
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: IO12
          number: '9'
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        scope: Board identity, connector pinout and documented functions
        title: d32_pro manufacturer guide
        url: https://www.wemos.cc/en/latest/d32/d32_pro.html
      - accessed: '2026-10-22'
        id: mechanical
        local_file: reference/dim_d32_pro_v2.0.0.pdf
        scope: Manufacturer mechanical for the stated revision
        sha256: 332a0ba3f8324d181a7fb768e8727c4eb3b228e0e01113efbed599dc1817e10c
        title: Dimension V2.0.0[PDF]
        url: https://www.wemos.cc/en/latest/_static/files/dim_d32_pro_v2.0.0.pdf
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/sch_d32_pro_v2.0.0.pdf
        scope: Manufacturer schematic for the stated revision
        sha256: 54cc89a4df45f76c847cae09e2acac86a95891a89c85421a8f146bca91cb3f60
        title: Schematic V2.0.0[PDF]
        url: https://www.wemos.cc/en/latest/_static/files/sch_d32_pro_v2.0.0.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/esp32_d32_pro.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 474f89848527c826363b5aff0369196e67e26550aa922fb0697adb8bdefd223c
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d32_pro/pins_arduino.h
      - id: interface_variant_base
        local_file: reference/interface_defaults/esp32_d32_core.h
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Included common LOLIN D32 pin aliases
        sha256: d9368f23ba1261325be718ca52f261485ff83aade175efd4780f8adf2f81f600
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d32/d32_core.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/esp32_boards.txt
        retrieved_date: '2026-10-23'
        revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: f526dfe9644a42464afe316d16b89603b6fb85c545233598d0404c3d106d54b8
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
        height: 65
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 25.4
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: wemos
      taxonomy_15: lolin_d32_pro
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_wrover
      taxonomy_5: lolin_d32_pro
      taxonomy_6: 25_4_mm_width_65_mm_height_32_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_wrover
      type_3: lolin_d32_pro
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_wrover_lolin_d32_pro_25_4_mm_width_65_mm_height_32_pins_wemos_lolin_d32_pro
part_number: lolin_d32_pro
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  JP1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    gpio: null
    name: 3V3
    number: '1'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  JP1_10:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_11:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO14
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_12:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_13:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - EN
    gpio: null
    name: EN
    number: '14'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
  JP1_15:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBUS
    gpio: null
    name: VBUS
    number: '15'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  JP1_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBAT
    gpio: null
    name: VBAT
    number: '16'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  JP1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - RESET
    gpio: null
    name: RESET
    number: '2'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: control
    x_mm: null
    y_mm: null
  JP1_3:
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
    connector: JP1
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 36
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO36
    number: '3'
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_4:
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
    connector: JP1
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 39
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO39
    number: '4'
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_5:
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
    connector: JP1
    default_interface_roles: []
    direction: input
    functions: []
    gpio: 34
    input_only: true
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO34
    number: '5'
    restrictions:
    - Input only; no internal pull-up or pull-down.
    routable_peripherals:
    - gpio_matrix_inputs_only
    signal_types:
    - digital
    - analog
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_6:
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
    functions: []
    gpio: 32
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO32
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
  JP1_7:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 33
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO33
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
  JP1_8:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - DAC1
    gpio: 25
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO25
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP1_9:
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
    connector: JP1
    default_interface_roles: []
    direction: bidirectional
    functions:
    - DAC2
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO26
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '1'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  JP2_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - NC
    gpio: null
    name: NC
    number: '10'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: not_connected
    x_mm: null
    y_mm: null
  JP2_11:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - NC
    gpio: null
    name: NC
    number: '11'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: not_connected
    x_mm: null
    y_mm: null
  JP2_12:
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
    connector: JP2
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    functions: []
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO4
    number: '12'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_13:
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
    connector: JP2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO0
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_14:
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
    connector: JP2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO2
    number: '14'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_15:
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
    connector: JP2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO15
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '16'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  JP2_2:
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
    connector: JP2
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO23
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
  JP2_3:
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
    connector: JP2
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions: []
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO22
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
  JP2_4:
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
    connector: JP2
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    functions: []
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO1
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
  JP2_5:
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
    connector: JP2
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    functions: []
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO3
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
  JP2_6:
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
    connector: JP2
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions: []
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO21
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_7:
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
    connector: JP2
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO19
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_8:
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
    connector: JP2
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  JP2_9:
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
    connector: JP2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO5
    number: '9'
    restrictions:
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: led'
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
  P3_i2c_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P3_i2c
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3V3
    gpio: null
    name: 3V3
    number: '1'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  P3_i2c_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P3_i2c
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '2'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  P3_i2c_3:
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
    connector: P3_i2c
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    functions: []
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO22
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
  P3_i2c_4:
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
    connector: P3_i2c
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    functions: []
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  P4_tft_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P4_tft
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBAT
    gpio: null
    name: VBAT
    number: '1'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  P4_tft_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P4_tft
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '10'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  P4_tft_2:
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
    connector: P4_tft
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 32
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO32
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
  P4_tft_3:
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
    connector: P4_tft
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    functions: []
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO23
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
  P4_tft_4:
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
    connector: P4_tft
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    functions: []
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO18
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
  P4_tft_5:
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
    connector: P4_tft
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO14
    number: '5'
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  P4_tft_6:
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
    connector: P4_tft
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO27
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  P4_tft_7:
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
    connector: P4_tft
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 33
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO33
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
  P4_tft_8:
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
    connector: P4_tft
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    functions: []
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: IO19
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
    source_id: schematic
    surface: unspecified
    type: gpio
    x_mm: null
    y_mm: null
  P4_tft_9:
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
    connector: P4_tft
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: IO12
    number: '9'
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  scope: Board identity, connector pinout and documented functions
  title: d32_pro manufacturer guide
  url: https://www.wemos.cc/en/latest/d32/d32_pro.html
- accessed: '2026-10-22'
  id: mechanical
  local_file: reference/dim_d32_pro_v2.0.0.pdf
  scope: Manufacturer mechanical for the stated revision
  sha256: 332a0ba3f8324d181a7fb768e8727c4eb3b228e0e01113efbed599dc1817e10c
  title: Dimension V2.0.0[PDF]
  url: https://www.wemos.cc/en/latest/_static/files/dim_d32_pro_v2.0.0.pdf
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/sch_d32_pro_v2.0.0.pdf
  scope: Manufacturer schematic for the stated revision
  sha256: 54cc89a4df45f76c847cae09e2acac86a95891a89c85421a8f146bca91cb3f60
  title: Schematic V2.0.0[PDF]
  url: https://www.wemos.cc/en/latest/_static/files/sch_d32_pro_v2.0.0.pdf
- id: interface_variant
  local_file: reference/interface_defaults/esp32_d32_pro.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 474f89848527c826363b5aff0369196e67e26550aa922fb0697adb8bdefd223c
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d32_pro/pins_arduino.h
- id: interface_variant_base
  local_file: reference/interface_defaults/esp32_d32_core.h
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Included common LOLIN D32 pin aliases
  sha256: d9368f23ba1261325be718ca52f261485ff83aade175efd4780f8adf2f81f600
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/6b41cf6f6f272538ee91746f26c5068e2ca692e4/variants/d32/d32_core.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/esp32_boards.txt
  retrieved_date: '2026-10-23'
  revision: 6b41cf6f6f272538ee91746f26c5068e2ca692e4
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: f526dfe9644a42464afe316d16b89603b6fb85c545233598d0404c3d106d54b8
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
  height: 65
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
taxonomy_15: lolin_d32_pro
taxonomy_15_capital: Lolin D32 Pro
taxonomy_15_first_letter: l
taxonomy_15_first_letter_upper: L
taxonomy_15_length_1: l
taxonomy_15_length_2: lo
taxonomy_15_length_3: lol
taxonomy_15_length_4: loli
taxonomy_15_length_5: lolin
taxonomy_15_upper: LOLIN_D32_PRO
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
taxonomy_4: esp32_wrover
taxonomy_4_capital: Esp32 Wrover
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_WROVER
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: lolin_d32_pro
taxonomy_5_capital: Lolin D32 Pro
taxonomy_5_first_letter: l
taxonomy_5_first_letter_upper: L
taxonomy_5_length_1: l
taxonomy_5_length_2: lo
taxonomy_5_length_3: lol
taxonomy_5_length_4: loli
taxonomy_5_length_5: lolin
taxonomy_5_upper: LOLIN_D32_PRO
taxonomy_5_upper_length_1: L
taxonomy_5_upper_length_2: LO
taxonomy_5_upper_length_3: LOL
taxonomy_5_upper_length_4: LOLI
taxonomy_5_upper_length_5: LOLIN
taxonomy_6: 25_4_mm_width_65_mm_height_32_pins
taxonomy_6_capital: 25.4 mm Width 65 mm Height 32 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '25'
taxonomy_6_length_3: '25_'
taxonomy_6_length_4: '25_4'
taxonomy_6_length_5: '25_4_'
taxonomy_6_upper: 25_4_MM_WIDTH_65_MM_HEIGHT_32_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '25'
taxonomy_6_upper_length_3: '25_'
taxonomy_6_upper_length_4: '25_4'
taxonomy_6_upper_length_5: '25_4_'
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_wrover
type_3: lolin_d32_pro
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
# Wemos ESP32 wrover lolin d32 pro

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Wemos ESP32 wrover lolin d32 pro mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 103.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 31.4 × 103.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 45.2 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 103.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 45.2 × 103.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 45.2 × 103.98 × 3 mm | 1 | — |
| [Wemos ESP32 wrover lolin d32 pro](working.yaml) | Hardware | 25.4 × 65 mm | 1 | [67pad](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
