<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width 40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width 40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam. Use the metadata to identify this variant and the part folder to inspect its available assets.

![Catalogue preview of Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width 40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam](3dpr_presentation.png)

Catalogue illustration; consult the source dimensions and datasheet for specification.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam |
| md5_6 | 0dd035 |
| md5_6_alpha | jeid |
| oomp_key | oomp_electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | esp32_s |
| taxonomy_5 | esp32_cam_16_pin |
| taxonomy_6 | 27_mm_width_40_5_mm_height_16_pins |
| taxonomy_14 | ai_thinker |
| taxonomy_15 | esp32_cam |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: null
  headers: unspecified
bip_39_2_word_array:
- assist
- like
bip_39_2_word_no_space: assistlike
bip_39_2_word_space: assist like
bip_39_2_word_underscore: assist_like
bip_39_3_word_array:
- assist
- like
- exchange
bip_39_3_word_no_space: assistlikeexchange
bip_39_3_word_space: assist like exchange
bip_39_3_word_underscore: assist_like_exchange
bip_39_full_array:
- assist
- like
- exchange
- pear
- doll
- faint
- jaguar
- village
- actress
- fury
- sister
- enter
bip_39_full_no_space: assistlikeexchangepeardollfaintjaguarvillageactressfurysisterenter
bip_39_full_space: assist like exchange pear doll faint jaguar village actress fury
  sister enter
bip_39_full_underscore: assist_like_exchange_pear_doll_faint_jaguar_village_actress_fury_sister_enter
breakout_description: 27_mm_width_40_5_mm_height_16_pins
breakout_pcb_height: 40.5
breakout_pcb_width: 27
chip:
  family: esp32
  identity_scope: catalogue_chip_or_module_label
  oomp_id: null
  part_number: esp32_s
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
  P1:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
  P2:
    contact_count: 8
    coordinate_status: not_transcribed
    pitch_mm: 2.54
    source_id: schematic
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_no_usb_socket_orientation_requires_board_drawing
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled component keepouts and USB insertion/cable envelopes have not been captured.
- Ai-Thinker legacy URLs redirect to its home page. Archived V1.6 schematic is the
  pin reference; exact clone revision, pad coordinates and outline still need confirmation.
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
    - These generic defaults are not broken out on the ESP32-CAM headers; camera/SD
      routing requires an explicit application-specific choice.
    peripheral: null
    pin_keys:
      scl: []
      sda: []
    protocol: i2c
    scl_gpio: 22
    sda_gpio: 21
    signal_status:
      scl: not_in_pinout
      sda: not_in_pinout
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
    - These generic defaults are not broken out on the ESP32-CAM headers; camera/SD
      routing requires an explicit application-specific choice.
    peripheral: null
    pin_keys:
      miso: []
      mosi: []
      sck: []
      ss: []
    protocol: spi
    sck_gpio: 18
    signal_status:
      miso: not_in_pinout
      mosi: not_in_pinout
      sck: not_in_pinout
      ss: not_in_pinout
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
      - P1_3
      tx:
      - P1_2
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
  height: 40.5
  pcb_thickness: null
  scope: nominal_catalogue_outline_not_measured
  source_id: original_catalogue
  status: unverified
  width: 27
directory: parts/electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  source_id: chip_datasheet
  usb_connector: null
form_factor: esp32_cam_16_pin
gpio_summary:
  analog_candidates:
  - 0
  - 2
  - 4
  - 12
  - 13
  - 14
  - 15
  automatic_firmware_enable: false
  exposed:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 12
  - 13
  - 14
  - 15
  - 16
  general_io_candidates:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 12
  - 13
  - 14
  - 15
id: electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
id_no_class: electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
id_no_size: electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
id_no_type: electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: true
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
manufacturer: ai_thinker
md5: 0dd0353ad1040aa3ddcfa002cbcf2625
md5_10: 0dd0353ad1
md5_10_upper: 0DD0353AD1
md5_5: 0dd03
md5_5_upper: 0DD03
md5_6: 0dd035
md5_6_alpha: jeid
md5_6_alpha_upper: JEID
md5_6_upper: 0DD035
memory:
  external_flash_bytes: null
  psram_bytes: null
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: not_verified
mounting_holes: []
name: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width 40
  5 Mm Height 16 Pins Ai Thinker Esp32 Cam
name_no_class: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm
  Width 40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam
name_no_size: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width
  40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam
name_no_type: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width
  40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam
name_proper: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27 Mm Width
  40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam
name_readable: Ai-Thinker ESP32-CAM (V1.6 schematic reference)
name_space: electronic breakout microcontroller esp32 s esp32 cam 16 pin 27 mm width
  40 5 mm height 16 pins ai thinker esp32 cam
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S ESP32 CAM 16 PIN 27 MM WIDTH
  40 5 MM HEIGHT 16 PINS AI THINKER ESP32 CAM
notes: []
onboard_gpio_connections:
- function: camera_pwdn
  gpio: 32
  source_id: board_guide
- function: camera_xclk
  gpio: 0
  source_id: board_guide
- function: camera_siod
  gpio: 26
  source_id: board_guide
- function: camera_sioc
  gpio: 27
  source_id: board_guide
- function: camera_y9
  gpio: 35
  source_id: board_guide
- function: camera_y8
  gpio: 34
  source_id: board_guide
- function: camera_y7
  gpio: 39
  source_id: board_guide
- function: camera_y6
  gpio: 36
  source_id: board_guide
- function: camera_y5
  gpio: 21
  source_id: board_guide
- function: camera_y4
  gpio: 19
  source_id: board_guide
- function: camera_y3
  gpio: 18
  source_id: board_guide
- function: camera_y2
  gpio: 5
  source_id: board_guide
- function: camera_vsync
  gpio: 25
  source_id: board_guide
- function: camera_href
  gpio: 23
  source_id: board_guide
- function: camera_pclk
  gpio: 22
  source_id: board_guide
- function: camera_led
  gpio: 4
  source_id: board_guide
- function: micro_sd_slot
  gpio: 2
  source_id: schematic
- function: micro_sd_slot
  gpio: 4
  source_id: schematic
- function: micro_sd_slot
  gpio: 12
  source_id: schematic
- function: micro_sd_slot
  gpio: 13
  source_id: schematic
- function: micro_sd_slot
  gpio: 14
  source_id: schematic
- function: micro_sd_slot
  gpio: 15
  source_id: schematic
- function: psram_chip_select_do_not_drive
  gpio: 16
  source_id: schematic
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
      breakout_description: 27_mm_width_40_5_mm_height_16_pins
      breakout_pcb_height: 40.5
      breakout_pcb_width: 27
      chip:
        family: esp32
        identity_scope: catalogue_chip_or_module_label
        oomp_id: null
        part_number: esp32_s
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
        P1:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
        P2:
          contact_count: 8
          coordinate_status: not_transcribed
          pitch_mm: 2.54
          source_id: schematic
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_no_usb_socket_orientation_requires_board_drawing
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled component keepouts and USB insertion/cable envelopes have not been
        captured.
      - Ai-Thinker legacy URLs redirect to its home page. Archived V1.6 schematic
        is the pin reference; exact clone revision, pad coordinates and outline still
        need confirmation.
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
          - These generic defaults are not broken out on the ESP32-CAM headers; camera/SD
            routing requires an explicit application-specific choice.
          peripheral: null
          pin_keys:
            scl: []
            sda: []
          protocol: i2c
          scl_gpio: 22
          sda_gpio: 21
          signal_status:
            scl: not_in_pinout
            sda: not_in_pinout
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
          - These generic defaults are not broken out on the ESP32-CAM headers; camera/SD
            routing requires an explicit application-specific choice.
          peripheral: null
          pin_keys:
            miso: []
            mosi: []
            sck: []
            ss: []
          protocol: spi
          sck_gpio: 18
          signal_status:
            miso: not_in_pinout
            mosi: not_in_pinout
            sck: not_in_pinout
            ss: not_in_pinout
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
            - P1_3
            tx:
            - P1_2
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
        height: 40.5
        pcb_thickness: null
        scope: nominal_catalogue_outline_not_measured
        source_id: original_catalogue
        status: unverified
        width: 27
      directory: parts\electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        source_id: chip_datasheet
        usb_connector: null
      form_factor: esp32_cam_16_pin
      gpio_summary:
        analog_candidates:
        - 0
        - 2
        - 4
        - 12
        - 13
        - 14
        - 15
        automatic_firmware_enable: false
        exposed:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 12
        - 13
        - 14
        - 15
        - 16
        general_io_candidates:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 12
        - 13
        - 14
        - 15
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: true
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      manufacturer: ai_thinker
      memory:
        external_flash_bytes: null
        psram_bytes: null
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: not_verified
      mounting_holes: []
      name: electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
      name_proper: Electronic Breakout Microcontroller Esp32 S Esp32 Cam 16 Pin 27
        Mm Width 40 5 Mm Height 16 Pins Ai Thinker Esp32 Cam
      name_readable: Ai-Thinker ESP32-CAM (V1.6 schematic reference)
      name_space: electronic breakout microcontroller esp32 s esp32 cam 16 pin 27
        mm width 40 5 mm height 16 pins ai thinker esp32 cam
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER ESP32 S ESP32 CAM 16 PIN 27
        MM WIDTH 40 5 MM HEIGHT 16 PINS AI THINKER ESP32 CAM
      notes: []
      onboard_gpio_connections:
      - function: camera_pwdn
        gpio: 32
        source_id: board_guide
      - function: camera_xclk
        gpio: 0
        source_id: board_guide
      - function: camera_siod
        gpio: 26
        source_id: board_guide
      - function: camera_sioc
        gpio: 27
        source_id: board_guide
      - function: camera_y9
        gpio: 35
        source_id: board_guide
      - function: camera_y8
        gpio: 34
        source_id: board_guide
      - function: camera_y7
        gpio: 39
        source_id: board_guide
      - function: camera_y6
        gpio: 36
        source_id: board_guide
      - function: camera_y5
        gpio: 21
        source_id: board_guide
      - function: camera_y4
        gpio: 19
        source_id: board_guide
      - function: camera_y3
        gpio: 18
        source_id: board_guide
      - function: camera_y2
        gpio: 5
        source_id: board_guide
      - function: camera_vsync
        gpio: 25
        source_id: board_guide
      - function: camera_href
        gpio: 23
        source_id: board_guide
      - function: camera_pclk
        gpio: 22
        source_id: board_guide
      - function: camera_led
        gpio: 4
        source_id: board_guide
      - function: micro_sd_slot
        gpio: 2
        source_id: schematic
      - function: micro_sd_slot
        gpio: 4
        source_id: schematic
      - function: micro_sd_slot
        gpio: 12
        source_id: schematic
      - function: micro_sd_slot
        gpio: 13
        source_id: schematic
      - function: micro_sd_slot
        gpio: 14
        source_id: schematic
      - function: micro_sd_slot
        gpio: 15
        source_id: schematic
      - function: psram_chip_select_do_not_drive
        gpio: 16
        source_id: schematic
      oobb_details: []
      part_number: esp32_cam
      pinout_scope: Expansion connectors and explicitly listed test pads; USB socket
        contacts excluded.
      pinout_status: documented_contact_inventory
      pins:
        P1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P1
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
        P1_2:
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
          connector: P1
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
        P1_3:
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
          connector: P1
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
        P1_4:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '4'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        P1_5:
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
          connector: P1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 0
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO0
          number: '5'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: camera_xclk'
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
        P1_6:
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
          connector: P1
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO16
          number: '6'
          restrictions:
          - Connected to PSRAM chip select on V1.6; not free GPIO.
          - 'Shared onboard net: psram_chip_select_do_not_drive'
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
        P1_7:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VCC_SELECTED
          gpio: null
          name: VCC_SELECTED
          number: '7'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: power
          x_mm: null
          y_mm: null
        P1_8:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P1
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
        P2_1:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 4
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO4
          number: '1'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - 'Shared onboard net: camera_led'
          - 'Shared onboard net: micro_sd_slot'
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
        P2_2:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 2
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO2
          number: '2'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: micro_sd_slot'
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
        P2_3:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 14
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO14
          number: '3'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - 'Shared onboard net: micro_sd_slot'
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
        P2_4:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 15
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO15
          number: '4'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: micro_sd_slot'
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
        P2_5:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: '5'
          restrictions: []
          signal_types: []
          source_id: schematic
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        P2_6:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 13
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO13
          number: '6'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - 'Shared onboard net: micro_sd_slot'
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
        P2_7:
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
          connector: P2
          default_interface_roles: []
          direction: bidirectional
          functions: []
          gpio: 12
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO12
          number: '7'
          restrictions:
          - ADC2 conflicts with Wi-Fi on classic ESP32.
          - Boot strapping pin; external levels affect startup.
          - 'Shared onboard net: micro_sd_slot'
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
        P2_8:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: P2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 5V
          gpio: null
          name: 5V
          number: '8'
          restrictions: []
          signal_types: []
          source_id: schematic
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
        url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
      - accessed: '2026-10-22'
        id: board_guide
        local_file: reference/camera_pins.h
        scope: Primary Espressif AI_THINKER camera assignments, not expansion-header
          geometry
        sha256: 71de6987ee84a6d119596f3b52c8aead1b4a8e48cf4a7c3e1f39cc050ecf2754
        title: board_guide
        url: https://raw.githubusercontent.com/espressif/arduino-esp32/master/libraries/ESP32/examples/Camera/CameraWebServer/camera_pins.h
      - accessed: '2026-10-22'
        id: schematic
        local_file: reference/esp32_cam_schematic.pdf
        scope: Original ESP32_CAM V1.6 schematic archived by Seeed; 2x8 headers, SD
          and PSRAM wiring
        sha256: ae6785fa28346b27e260802e519e05aacf54674f21fd1b106156003f95b682d9
        title: schematic
        url: https://raw.githubusercontent.com/SeeedDocument/forum_doc/master/reg/ESP32_CAM_V1.6.pdf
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
      svg_details:
        height: 40.5
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 27
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: ai_thinker
      taxonomy_15: esp32_cam
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: esp32_s
      taxonomy_5: esp32_cam_16_pin
      taxonomy_6: 27_mm_width_40_5_mm_height_16_pins
      taxonomy_7: ''
      taxonomy_8: ''
      taxonomy_9: ''
      type_1: microcontroller
      type_2: esp32_s
      type_3: esp32_cam_16_pin
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_esp32_s_esp32_cam_16_pin_27_mm_width_40_5_mm_height_16_pins_ai_thinker_esp32_cam
part_number: esp32_cam
pinout_scope: Expansion connectors and explicitly listed test pads; USB socket contacts
  excluded.
pinout_status: documented_contact_inventory
pins:
  P1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P1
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
  P1_2:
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
    connector: P1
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
  P1_3:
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
    connector: P1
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
  P1_4:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '4'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  P1_5:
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
    connector: P1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 0
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO0
    number: '5'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: camera_xclk'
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
  P1_6:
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
    connector: P1
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO16
    number: '6'
    restrictions:
    - Connected to PSRAM chip select on V1.6; not free GPIO.
    - 'Shared onboard net: psram_chip_select_do_not_drive'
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
  P1_7:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VCC_SELECTED
    gpio: null
    name: VCC_SELECTED
    number: '7'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: power
    x_mm: null
    y_mm: null
  P1_8:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P1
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
  P2_1:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 4
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO4
    number: '1'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - 'Shared onboard net: camera_led'
    - 'Shared onboard net: micro_sd_slot'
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
  P2_2:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 2
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO2
    number: '2'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: micro_sd_slot'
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
  P2_3:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 14
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO14
    number: '3'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - 'Shared onboard net: micro_sd_slot'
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
  P2_4:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 15
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO15
    number: '4'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: micro_sd_slot'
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
  P2_5:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: '5'
    restrictions: []
    signal_types: []
    source_id: schematic
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  P2_6:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 13
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO13
    number: '6'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - 'Shared onboard net: micro_sd_slot'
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
  P2_7:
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
    connector: P2
    default_interface_roles: []
    direction: bidirectional
    functions: []
    gpio: 12
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO12
    number: '7'
    restrictions:
    - ADC2 conflicts with Wi-Fi on classic ESP32.
    - Boot strapping pin; external levels affect startup.
    - 'Shared onboard net: micro_sd_slot'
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
  P2_8:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: P2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 5V
    gpio: null
    name: 5V
    number: '8'
    restrictions: []
    signal_types: []
    source_id: schematic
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
  url: https://www.espressif.com/sites/default/files/documentation/esp32_datasheet_en.pdf
- accessed: '2026-10-22'
  id: board_guide
  local_file: reference/camera_pins.h
  scope: Primary Espressif AI_THINKER camera assignments, not expansion-header geometry
  sha256: 71de6987ee84a6d119596f3b52c8aead1b4a8e48cf4a7c3e1f39cc050ecf2754
  title: board_guide
  url: https://raw.githubusercontent.com/espressif/arduino-esp32/master/libraries/ESP32/examples/Camera/CameraWebServer/camera_pins.h
- accessed: '2026-10-22'
  id: schematic
  local_file: reference/esp32_cam_schematic.pdf
  scope: Original ESP32_CAM V1.6 schematic archived by Seeed; 2x8 headers, SD and
    PSRAM wiring
  sha256: ae6785fa28346b27e260802e519e05aacf54674f21fd1b106156003f95b682d9
  title: schematic
  url: https://raw.githubusercontent.com/SeeedDocument/forum_doc/master/reg/ESP32_CAM_V1.6.pdf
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
svg_details:
  height: 40.5
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 27
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: ai_thinker
taxonomy_14_capital: Ai Thinker
taxonomy_14_first_letter: a
taxonomy_14_first_letter_upper: A
taxonomy_14_length_1: a
taxonomy_14_length_2: ai
taxonomy_14_length_3: ai_
taxonomy_14_length_4: ai_t
taxonomy_14_length_5: ai_th
taxonomy_14_upper: AI_THINKER
taxonomy_14_upper_length_1: A
taxonomy_14_upper_length_2: AI
taxonomy_14_upper_length_3: AI_
taxonomy_14_upper_length_4: AI_T
taxonomy_14_upper_length_5: AI_TH
taxonomy_15: esp32_cam
taxonomy_15_capital: Esp32 Cam
taxonomy_15_first_letter: e
taxonomy_15_first_letter_upper: E
taxonomy_15_length_1: e
taxonomy_15_length_2: es
taxonomy_15_length_3: esp
taxonomy_15_length_4: esp3
taxonomy_15_length_5: esp32
taxonomy_15_upper: ESP32_CAM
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
taxonomy_4: esp32_s
taxonomy_4_capital: Esp32 S
taxonomy_4_first_letter: e
taxonomy_4_first_letter_upper: E
taxonomy_4_length_1: e
taxonomy_4_length_2: es
taxonomy_4_length_3: esp
taxonomy_4_length_4: esp3
taxonomy_4_length_5: esp32
taxonomy_4_upper: ESP32_S
taxonomy_4_upper_length_1: E
taxonomy_4_upper_length_2: ES
taxonomy_4_upper_length_3: ESP
taxonomy_4_upper_length_4: ESP3
taxonomy_4_upper_length_5: ESP32
taxonomy_5: esp32_cam_16_pin
taxonomy_5_capital: Esp32 Cam 16 Pin
taxonomy_5_first_letter: e
taxonomy_5_first_letter_upper: E
taxonomy_5_length_1: e
taxonomy_5_length_2: es
taxonomy_5_length_3: esp
taxonomy_5_length_4: esp3
taxonomy_5_length_5: esp32
taxonomy_5_upper: ESP32_CAM_16_PIN
taxonomy_5_upper_length_1: E
taxonomy_5_upper_length_2: ES
taxonomy_5_upper_length_3: ESP
taxonomy_5_upper_length_4: ESP3
taxonomy_5_upper_length_5: ESP32
taxonomy_6: 27_mm_width_40_5_mm_height_16_pins
taxonomy_6_capital: 27 mm Width 40 5 mm Height 16 Pins
taxonomy_6_first_letter: '2'
taxonomy_6_first_letter_upper: '2'
taxonomy_6_length_1: '2'
taxonomy_6_length_2: '27'
taxonomy_6_length_3: '27_'
taxonomy_6_length_4: 27_m
taxonomy_6_length_5: 27_mm
taxonomy_6_upper: 27_MM_WIDTH_40_5_MM_HEIGHT_16_PINS
taxonomy_6_upper_length_1: '2'
taxonomy_6_upper_length_2: '27'
taxonomy_6_upper_length_3: '27_'
taxonomy_6_upper_length_4: 27_M
taxonomy_6_upper_length_5: 27_MM
taxonomy_7: ''
taxonomy_8: ''
taxonomy_9: ''
type_1: microcontroller
type_2: esp32_s
type_3: esp32_cam_16_pin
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
# Ai Thinker ESP32 s ESP32 cam 16 pin

AI-generated images and instructions. Errors possible.

![AI-generated CAD renders of Ai Thinker ESP32 s ESP32 cam 16 pin mounting plates](presentation/images/standard-layouts.png)

Mounting plates for the listed board. Board not shown.

M6: Ø6.5 mm holes, Ø13 mm head/nut clearance, 15 mm pitch.

## Parts

One board and one plate. Choose a plate variant.

| Part | Type | Specification | Qty | MD5 alpha |
| --- | --- | --- | ---: | --- |
| [Standard — Full wrap](3dpr.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Standard — Two short sides](3dpr_short_sides.stl) | Printed | 33 × 73.98 × 3 mm | 1 | — |
| [Standard — One long side](3dpr_long_side.stl) | Printed | 46 × 46.48 × 3 mm | 1 | — |
| [Wire-holder — Full wrap](working_oobb.stl) | Printed | 59 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — Two short sides](working_oobb_short_sides.stl) | Printed | 46 × 73.98 × 3 mm | 1 | — |
| [Wire-holder — One long side](working_oobb_long_side.stl) | Printed | 46 × 60.23 × 3 mm | 1 | — |
| [Ai Thinker ESP32 s ESP32 cam 16 pin](working.yaml) | Hardware | 27 × 40.5 mm | 1 | [jeid](working.yaml) |

## Wire-holder plates

![AI-generated CAD renders of wire-holder plate layouts](presentation/images/wire-holder-layouts.png)

## Installation

Select a plate and download its STL. Board fixing hardware is not specified in this record.

## Files

[Catalogue record](working.yaml) · [Render sources](presentation/manifest.json)
<!-- oobb-presentation:end -->

</details>
