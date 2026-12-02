<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers |
| md5_6 | e96f8b |
| md5_6_alpha | 93wcr |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2350a |
| taxonomy_5 | pico |
| taxonomy_6 | wifi_bluetooth |
| taxonomy_7 | with_headers |
| taxonomy_8 | 21_mm_width_51_mm_height |
| taxonomy_14 | raspberry_pi |
| taxonomy_15 | pico_2_w_with_headers |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: with_headers
bip_39_2_word_array:
- truly
- labor
bip_39_2_word_no_space: trulylabor
bip_39_2_word_space: truly labor
bip_39_2_word_underscore: truly_labor
bip_39_3_word_array:
- truly
- labor
- suspect
bip_39_3_word_no_space: trulylaborsuspect
bip_39_3_word_space: truly labor suspect
bip_39_3_word_underscore: truly_labor_suspect
bip_39_full_array:
- truly
- labor
- suspect
- enjoy
- spawn
- gap
- beauty
- dutch
- owner
- access
- real
- swing
bip_39_full_no_space: trulylaborsuspectenjoyspawngapbeautydutchowneraccessrealswing
bip_39_full_space: truly labor suspect enjoy spawn gap beauty dutch owner access real
  swing
bip_39_full_underscore: truly_labor_suspect_enjoy_spawn_gap_beauty_dutch_owner_access_real_swing
breakout_description: 21_mm_width_51_mm_height
breakout_pcb_height: 51
breakout_pcb_width: 21
chip:
  family: rp2350
  oomp_id: electronic_ic_qfn_60_microcontroller_rp2_raspberry_pi_rp2350a
  part_number: rp2350a
  silicon_revision: null
chip_resources:
  clock_max_mhz: 150
  cpu_core_count: 2
  general_purpose_spi_controllers: 2
  hardware_i2c_controllers: 2
  hardware_uart_controllers: 2
  pio_state_machines: 12
  pwm_channels: 24
  scope: silicon resources; board routing and firmware may reduce availability
  source_id: chip_datasheet
connectors:
  expansion:
    contact_count: 40
    pitch_mm: 2.54
    row_spacing_mm: 17.78
  swd:
    contact_count: 3
    fitted_connector: jst_sh_3_pin
    location: central_board_area
    numbering: Signal names; physical contact numbering is not transcribed.
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled height and component keepout envelopes have not been captured.
- SWD contact coordinates are not transcribed. Use the drawing for its board-specific
  position.
default_interfaces:
  i2c:
    api: Wire
    basis: framework_defaults
    framework: arduino-pico
    notes: []
    peripheral: i2c0
    pin_keys:
      scl:
      - expansion_7
      sda:
      - expansion_6
    protocol: i2c
    scl_gpio: 5
    sda_gpio: 4
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: rpipico2w
    variant_scope: board_variant
  i2c_secondary:
    api: Wire1
    basis: framework_defaults
    framework: arduino-pico
    notes: []
    peripheral: i2c1
    pin_keys:
      scl:
      - expansion_32
      sda:
      - expansion_31
    protocol: i2c
    scl_gpio: 27
    sda_gpio: 26
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: rpipico2w
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-pico
    miso_gpio: 16
    mosi_gpio: 19
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: spi0
    pin_keys:
      miso:
      - expansion_21
      mosi:
      - expansion_25
      sck:
      - expansion_24
      ss:
      - expansion_22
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
    ss_gpio: 17
    status: documented
    variant: rpipico2w
    variant_scope: board_variant
  spi_secondary:
    api: SPI1
    basis: framework_defaults
    framework: arduino-pico
    miso_gpio: 12
    mosi_gpio: 15
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: spi1
    pin_keys:
      miso:
      - expansion_16
      mosi:
      - expansion_20
      sck:
      - expansion_19
      ss:
      - expansion_17
    protocol: spi
    sck_gpio: 14
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 13
    status: documented
    variant: rpipico2w
    variant_scope: board_variant
  uart:
    api: Serial1
    basis: framework_defaults
    framework: arduino-pico
    notes:
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    peripheral: uart0
    pin_keys:
      rx:
      - expansion_2
      tx:
      - expansion_1
    protocol: uart
    rx_gpio: 1
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 0
    variant: rpipico2w
    variant_scope: board_variant
  uart_secondary:
    api: Serial2
    basis: framework_defaults
    framework: arduino-pico
    notes:
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    peripheral: uart1
    pin_keys:
      rx:
      - expansion_12
      tx:
      - expansion_11
    protocol: uart
    rx_gpio: 9
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 8
    variant: rpipico2w
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: d15a387f8b739c94a403823a382d719b26e1b97c577cc4dabb321919eb62da1b
dimensions_mm:
  assembled_height: null
  height: 51
  pcb_thickness: 1
  scope: pcb_outline_excludes_usb_overhang
  source_id: datasheet
  width: 21
directory: parts/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  usb_connector: micro_usb_b
form_factor: pico
gpio_summary:
  analog_candidates:
  - 26
  - 27
  - 28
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
  - 20
  - 21
  - 22
  - 26
  - 27
  - 28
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
  - 11
  - 12
  - 13
  - 14
  - 15
  - 16
  - 17
  - 18
  - 19
  - 20
  - 21
  - 22
  - 26
  - 27
  - 28
id: electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
id_no_class: electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
id_no_size: electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
id_no_type: electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_21_mm_width_51_mm_height_40_pin_raspberry_pi_pico_2_w_with_headers
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
manufacturer: raspberry_pi
md5: e96f8b6b255d0abe84ea239e202acbee
md5_10: e96f8b6b25
md5_10_upper: E96F8B6B25
md5_5: e96f8
md5_5_upper: E96F8
md5_6: e96f8b
md5_6_alpha: 93wcr
md5_6_alpha_upper: 93WCR
md5_6_upper: E96F8B
memory:
  external_flash_bytes: 4194304
mounting_hole_candidates: []
mounting_hole_details:
- diameter_mm: 2.1
  id: H1
  plated: null
  source_id: datasheet
  x_mm: -5.7
  y_mm: -23.5
- diameter_mm: 2.1
  id: H2
  plated: null
  source_id: datasheet
  x_mm: -5.7
  y_mm: 23.5
- diameter_mm: 2.1
  id: H3
  plated: null
  source_id: datasheet
  x_mm: 5.7
  y_mm: -23.5
- diameter_mm: 2.1
  id: H4
  plated: null
  source_id: datasheet
  x_mm: 5.7
  y_mm: 23.5
mounting_hole_radius_name: m2
mounting_hole_status: documented
mounting_holes:
- - -5.7
  - -23.5
- - -5.7
  - 23.5
- - 5.7
  - -23.5
- - 5.7
  - 23.5
name: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With Headers
  21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
name_no_class: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With
  Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
name_no_size: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With
  Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
name_no_type: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With
  Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
name_proper: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth With
  Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
name_readable: Raspberry Pi Pico 2 W With Headers
name_space: electronic breakout microcontroller rp2350a pico wifi bluetooth with headers
  21 mm width 51 mm height raspberry pi pico 2 w with headers
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A PICO WIFI BLUETOOTH WITH HEADERS
  21 MM WIDTH 51 MM HEIGHT RASPBERRY PI PICO 2 W WITH HEADERS
notes:
- Headered and unheadered items are separate assembly variants. PCB dimensions do
  not include soldered pins.
- Onboard LED is on the wireless controller WL_GPIO0, not MCU GPIO25. Keep the antenna
  area clear.
onboard_gpio_connections: []
oobb_details:
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
  mounting_layout: full_wrap
  oobb_name: mounting_plate_default
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
  mounting_layout: short_sides
  oobb_name: mounting_plate_default
  scad_output: 3dpr_short_sides
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
  mounting_layout: long_side
  oobb_name: mounting_plate_default
  scad_output: 3dpr_long_side
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
  mounting_layout: full_wrap
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
  mounting_layout: short_sides
  oobb_name: mounting_plate_oobb
  scad_output: working_oobb_short_sides
- breakout_pcb_height: 51
  breakout_pcb_width: 21
  mounting_hole_details:
  - diameter_mm: 2.1
    id: H1
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H2
    plated: null
    source_id: datasheet
    x_mm: -5.7
    y_mm: 23.5
  - diameter_mm: 2.1
    id: H3
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: -23.5
  - diameter_mm: 2.1
    id: H4
    plated: null
    source_id: datasheet
    x_mm: 5.7
    y_mm: 23.5
  mounting_hole_radius_name: m2
  mounting_holes:
  - - -5.7
    - -23.5
  - - -5.7
    - 23.5
  - - 5.7
    - -23.5
  - - 5.7
    - 23.5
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
        header_pitch_mm: 2.54
        header_scope: main_expansion_headers_only
        headers: with_headers
      breakout_description: 21_mm_width_51_mm_height
      breakout_pcb_height: 51
      breakout_pcb_width: 21
      chip:
        family: rp2350
        oomp_id: electronic_ic_qfn_60_microcontroller_rp2_raspberry_pi_rp2350a
        part_number: rp2350a
        silicon_revision: null
      chip_resources:
        clock_max_mhz: 150
        cpu_core_count: 2
        general_purpose_spi_controllers: 2
        hardware_i2c_controllers: 2
        hardware_uart_controllers: 2
        pio_state_machines: 12
        pwm_channels: 24
        scope: silicon resources; board routing and firmware may reduce availability
        source_id: chip_datasheet
      connectors:
        expansion:
          contact_count: 40
          pitch_mm: 2.54
          row_spacing_mm: 17.78
        swd:
          contact_count: 3
          fitted_connector: jst_sh_3_pin
          location: central_board_area
          numbering: Signal names; physical contact numbering is not transcribed.
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_with_usb_at_positive_y
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled height and component keepout envelopes have not been captured.
      - SWD contact coordinates are not transcribed. Use the drawing for its board-specific
        position.
      default_interfaces:
        i2c:
          api: Wire
          basis: framework_defaults
          framework: arduino-pico
          notes: []
          peripheral: i2c0
          pin_keys:
            scl:
            - expansion_7
            sda:
            - expansion_6
          protocol: i2c
          scl_gpio: 5
          sda_gpio: 4
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: rpipico2w
          variant_scope: board_variant
        i2c_secondary:
          api: Wire1
          basis: framework_defaults
          framework: arduino-pico
          notes: []
          peripheral: i2c1
          pin_keys:
            scl:
            - expansion_32
            sda:
            - expansion_31
          protocol: i2c
          scl_gpio: 27
          sda_gpio: 26
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: rpipico2w
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-pico
          miso_gpio: 16
          mosi_gpio: 19
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: spi0
          pin_keys:
            miso:
            - expansion_21
            mosi:
            - expansion_25
            sck:
            - expansion_24
            ss:
            - expansion_22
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
          ss_gpio: 17
          status: documented
          variant: rpipico2w
          variant_scope: board_variant
        spi_secondary:
          api: SPI1
          basis: framework_defaults
          framework: arduino-pico
          miso_gpio: 12
          mosi_gpio: 15
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: spi1
          pin_keys:
            miso:
            - expansion_16
            mosi:
            - expansion_20
            sck:
            - expansion_19
            ss:
            - expansion_17
          protocol: spi
          sck_gpio: 14
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 13
          status: documented
          variant: rpipico2w
          variant_scope: board_variant
        uart:
          api: Serial1
          basis: framework_defaults
          framework: arduino-pico
          notes:
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          peripheral: uart0
          pin_keys:
            rx:
            - expansion_2
            tx:
            - expansion_1
          protocol: uart
          rx_gpio: 1
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 0
          variant: rpipico2w
          variant_scope: board_variant
        uart_secondary:
          api: Serial2
          basis: framework_defaults
          framework: arduino-pico
          notes:
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          peripheral: uart1
          pin_keys:
            rx:
            - expansion_12
            tx:
            - expansion_11
          protocol: uart
          rx_gpio: 9
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 8
          variant: rpipico2w
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: d15a387f8b739c94a403823a382d719b26e1b97c577cc4dabb321919eb62da1b
      dimensions_mm:
        assembled_height: null
        height: 51
        pcb_thickness: 1
        scope: pcb_outline_excludes_usb_overhang
        source_id: datasheet
        width: 21
      directory: parts\electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        usb_connector: micro_usb_b
      form_factor: pico
      gpio_summary:
        analog_candidates:
        - 26
        - 27
        - 28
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
        - 20
        - 21
        - 22
        - 26
        - 27
        - 28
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
        - 11
        - 12
        - 13
        - 14
        - 15
        - 16
        - 17
        - 18
        - 19
        - 20
        - 21
        - 22
        - 26
        - 27
        - 28
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: false
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      legacy_ids:
      - electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_21_mm_width_51_mm_height_40_pin_raspberry_pi_pico_2_w_with_headers
      manufacturer: raspberry_pi
      memory:
        external_flash_bytes: 4194304
      mounting_hole_candidates: []
      mounting_hole_details:
      - diameter_mm: 2.1
        id: H1
        plated: null
        source_id: datasheet
        x_mm: -5.7
        y_mm: -23.5
      - diameter_mm: 2.1
        id: H2
        plated: null
        source_id: datasheet
        x_mm: -5.7
        y_mm: 23.5
      - diameter_mm: 2.1
        id: H3
        plated: null
        source_id: datasheet
        x_mm: 5.7
        y_mm: -23.5
      - diameter_mm: 2.1
        id: H4
        plated: null
        source_id: datasheet
        x_mm: 5.7
        y_mm: 23.5
      mounting_hole_radius_name: m2
      mounting_hole_status: documented
      mounting_holes:
      - - -5.7
        - -23.5
      - - -5.7
        - 23.5
      - - 5.7
        - -23.5
      - - 5.7
        - 23.5
      name: electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
      name_proper: Electronic Breakout Microcontroller Rp2350A Pico Wifi Bluetooth
        With Headers 21 Mm Width 51 Mm Height Raspberry Pi Pico 2 W With Headers
      name_readable: Raspberry Pi Pico 2 W With Headers
      name_space: electronic breakout microcontroller rp2350a pico wifi bluetooth
        with headers 21 mm width 51 mm height raspberry pi pico 2 w with headers
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A PICO WIFI BLUETOOTH
        WITH HEADERS 21 MM WIDTH 51 MM HEIGHT RASPBERRY PI PICO 2 W WITH HEADERS
      notes:
      - Headered and unheadered items are separate assembly variants. PCB dimensions
        do not include soldered pins.
      - Onboard LED is on the wireless controller WL_GPIO0, not MCU GPIO25. Keep the
        antenna area clear.
      onboard_gpio_connections: []
      oobb_details:
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: full_wrap
        oobb_name: mounting_plate_default
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: short_sides
        oobb_name: mounting_plate_default
        scad_output: 3dpr_short_sides
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: long_side
        oobb_name: mounting_plate_default
        scad_output: 3dpr_long_side
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: full_wrap
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: short_sides
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_short_sides
      - breakout_pcb_height: 51
        breakout_pcb_width: 21
        mounting_hole_details:
        - diameter_mm: 2.1
          id: H1
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H2
          plated: null
          source_id: datasheet
          x_mm: -5.7
          y_mm: 23.5
        - diameter_mm: 2.1
          id: H3
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: -23.5
        - diameter_mm: 2.1
          id: H4
          plated: null
          source_id: datasheet
          x_mm: 5.7
          y_mm: 23.5
        mounting_hole_radius_name: m2
        mounting_holes:
        - - -5.7
          - -23.5
        - - -5.7
          - 23.5
        - - 5.7
          - -23.5
        - - 5.7
          - 23.5
        mounting_layout: long_side
        oobb_name: mounting_plate_oobb
        scad_output: working_oobb_long_side
      part_number: pico_2_w_with_headers
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
      pinout_status: documented_contact_inventory
      pins:
        expansion_1:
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
          chip_pin_number: '2'
          connector: expansion
          default_interface_roles:
          - interface: uart
            signal: tx
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM0A
          - PIO
          - UART0_TX
          - I2C0_SDA
          - SPI0_RX
          gpio: 0
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO0
          number: '1'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 24.13
        expansion_10:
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
          chip_pin_number: '10'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM3B
          - PIO
          - UART1_RTS
          - I2C1_SCL
          - SPI0_TX
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO7
          number: '10'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 1.27
        expansion_11:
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
          connector: expansion
          default_interface_roles:
          - interface: uart_secondary
            signal: tx
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4A
          - PIO
          - UART1_TX
          - I2C0_SDA
          - SPI1_RX
          gpio: 8
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO8
          number: '11'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -1.27
        expansion_12:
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
          connector: expansion
          default_interface_roles:
          - interface: uart_secondary
            signal: rx
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4B
          - PIO
          - UART1_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 9
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO9
          number: '12'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -3.81
        expansion_13:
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
          number: '13'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: -8.89
          y_mm: -6.35
        expansion_14:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM5A
          - PIO
          - UART1_CTS
          - I2C1_SDA
          - SPI1_SCK
          gpio: 10
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO10
          number: '14'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -8.89
        expansion_15:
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
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM5B
          - PIO
          - UART1_RTS
          - I2C1_SCL
          - SPI1_TX
          gpio: 11
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO11
          number: '15'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -11.43
        expansion_16:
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
          connector: expansion
          default_interface_roles:
          - interface: spi_secondary
            signal: miso
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM6A
          - PIO
          - UART0_TX
          - I2C0_SDA
          - SPI1_RX
          gpio: 12
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO12
          number: '16'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -13.97
        expansion_17:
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
          chip_pin_number: '17'
          connector: expansion
          default_interface_roles:
          - interface: spi_secondary
            signal: ss
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM6B
          - PIO
          - UART0_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 13
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO13
          number: '17'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -16.51
        expansion_18:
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
          number: '18'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: -8.89
          y_mm: -19.05
        expansion_19:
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
          chip_pin_number: '18'
          connector: expansion
          default_interface_roles:
          - interface: spi_secondary
            signal: sck
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM7A
          - PIO
          - UART0_CTS
          - I2C1_SDA
          - SPI1_SCK
          gpio: 14
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO14
          number: '19'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -21.59
        expansion_2:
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
          chip_pin_number: '3'
          connector: expansion
          default_interface_roles:
          - interface: uart
            signal: rx
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM0B
          - PIO
          - UART0_RX
          - I2C0_SCL
          - SPI0_CSn
          gpio: 1
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO1
          number: '2'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 21.59
        expansion_20:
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
          chip_pin_number: '19'
          connector: expansion
          default_interface_roles:
          - interface: spi_secondary
            signal: mosi
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM7B
          - PIO
          - UART0_RTS
          - I2C1_SCL
          - SPI1_TX
          gpio: 15
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO15
          number: '20'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -24.13
        expansion_21:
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
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: miso
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM0A
          - PIO
          - UART0_TX
          - I2C0_SDA
          - SPI0_RX
          gpio: 16
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO16
          number: '21'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -24.13
        expansion_22:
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
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: ss
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM0B
          - PIO
          - UART0_RX
          - I2C0_SCL
          - SPI0_CSn
          gpio: 17
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO17
          number: '22'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -21.59
        expansion_23:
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
          number: '23'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: -19.05
        expansion_24:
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
          chip_pin_number: '29'
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: sck
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM1A
          - PIO
          - UART0_CTS
          - I2C1_SDA
          - SPI0_SCK
          gpio: 18
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO18
          number: '24'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -16.51
        expansion_25:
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
          chip_pin_number: '31'
          connector: expansion
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM1B
          - PIO
          - UART0_RTS
          - I2C1_SCL
          - SPI0_TX
          gpio: 19
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO19
          number: '25'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -13.97
        expansion_26:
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
          chip_pin_number: '32'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM2A
          - PIO
          - UART1_TX
          - I2C0_SDA
          - SPI0_RX
          gpio: 20
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO20
          number: '26'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -11.43
        expansion_27:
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
          chip_pin_number: '33'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM2B
          - PIO
          - UART1_RX
          - I2C0_SCL
          - SPI0_CSn
          gpio: 21
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO21
          number: '27'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -8.89
        expansion_28:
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
          number: '28'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: -6.35
        expansion_29:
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
          chip_pin_number: '34'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM3A
          - PIO
          - UART1_CTS
          - I2C1_SDA
          - SPI0_SCK
          gpio: 22
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO22
          number: '29'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -3.81
        expansion_3:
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
          number: '3'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: -8.89
          y_mm: 19.05
        expansion_30:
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
          - RUN
          gpio: null
          name: RUN
          number: '30'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: control
          x_mm: 8.89
          y_mm: -1.27
        expansion_31:
          adc_channel: 0
          adc_unit: 0
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: expansion
          default_interface_roles:
          - interface: i2c_secondary
            signal: sda
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM5A
          - PIO
          - UART1_CTS
          - I2C1_SDA
          - SPI1_SCK
          gpio: 26
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO26
          number: '31'
          restrictions: []
          signal_types:
          - digital
          - analog
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: 1.27
        expansion_32:
          adc_channel: 1
          adc_unit: 0
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: expansion
          default_interface_roles:
          - interface: i2c_secondary
            signal: scl
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM5B
          - PIO
          - UART1_RTS
          - I2C1_SCL
          - SPI1_TX
          gpio: 27
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO27
          number: '32'
          restrictions: []
          signal_types:
          - digital
          - analog
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: 3.81
        expansion_33:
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
          - AGND
          gpio: null
          name: AGND
          number: '33'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: 6.35
        expansion_34:
          adc_channel: 2
          adc_unit: 0
          aliases: []
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '42'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM6A
          - PIO
          - UART0_TX
          - I2C0_SDA
          - SPI1_RX
          gpio: 28
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: GPIO28
          number: '34'
          restrictions: []
          signal_types:
          - digital
          - analog
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: 8.89
        expansion_35:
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
          - ADC_VREF
          gpio: null
          name: ADC_VREF
          number: '35'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: analog_reference
          x_mm: 8.89
          y_mm: 11.43
        expansion_36:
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
          - 3V3_OUT
          gpio: null
          name: 3V3_OUT
          number: '36'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 13.97
        expansion_37:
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
          - 3V3_EN
          gpio: null
          name: 3V3_EN
          number: '37'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: control
          x_mm: 8.89
          y_mm: 16.51
        expansion_38:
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
          number: '38'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: 19.05
        expansion_39:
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
          - VSYS
          gpio: null
          name: VSYS
          number: '39'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 21.59
        expansion_4:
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
          chip_pin_number: '4'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM1A
          - PIO
          - UART0_CTS
          - I2C1_SDA
          - SPI0_SCK
          gpio: 2
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO2
          number: '4'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 16.51
        expansion_40:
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
          - VBUS
          gpio: null
          name: VBUS
          number: '40'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 24.13
        expansion_5:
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
          chip_pin_number: '5'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM1B
          - PIO
          - UART0_RTS
          - I2C1_SCL
          - SPI0_TX
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO3
          number: '5'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 13.97
        expansion_6:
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
          chip_pin_number: '7'
          connector: expansion
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM2A
          - PIO
          - UART1_TX
          - I2C0_SDA
          - SPI0_RX
          gpio: 4
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO4
          number: '6'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 11.43
        expansion_7:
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
          chip_pin_number: '8'
          connector: expansion
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM2B
          - PIO
          - UART1_RX
          - I2C0_SCL
          - SPI0_CSn
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO5
          number: '7'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 8.89
        expansion_8:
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
          number: '8'
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: -8.89
          y_mm: 6.35
        expansion_9:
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
          chip_pin_number: '9'
          connector: expansion
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM3A
          - PIO
          - UART1_CTS
          - I2C1_SDA
          - SPI0_SCK
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO6
          number: '9'
          restrictions: []
          signal_types:
          - digital
          source_id: datasheet
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 3.81
        swd_GND:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: swd
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          number: GND
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: ground
          x_mm: null
          y_mm: null
        swd_SWCLK:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: swd
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWCLK
          gpio: null
          name: SWCLK
          number: SWCLK
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: debug
          x_mm: null
          y_mm: null
        swd_SWDIO:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: swd
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDIO
          gpio: null
          name: SWDIO
          number: SWDIO
          restrictions: []
          signal_types: []
          source_id: datasheet
          surface: unspecified
          type: debug
          x_mm: null
          y_mm: null
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: datasheet
        scope: 40-pin expansion pinout, PCB dimensions, mounting-hole drawing, memory
          and onboard GPIO
        title: Raspberry Pi Pico 2 W With Headers base board datasheet
        url: https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf
      - accessed: '2026-10-20'
        id: drawing
        local_file: reference/mechanical.png
        scope: Rendered mechanical drawing from datasheet
        sha256: 9ee76baa477d0187536097d388b7e53d359291b973d30a776c17a7e8543920c6
        title: Manufacturer mechanical drawing
        url: https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf
      - accessed: '2026-10-20'
        id: variants
        scope: Headered variants and chip families
        title: Raspberry Pi Pico series
        url: https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_rpipico2w.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: a603b2be94a070a1a1c052056a33f7f1102476037a92314635c46370a6630387
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/rpipico2w/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 24576028c2081b248d94dd39cb4a7c038d7d0b099009929c0e620f156ae70d0c
        source_document_sha256: 12fb03a0c15a09f5bd61d32ce1a59e1bca721b6e9aa059494b060623fcb7a26f
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/boards.txt
      - id: interface_runtime_uart
        local_file: reference/interface_defaults/rp_SerialUART.cpp
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: 52976eb468d3a8776a685eb3cd9f770023c2b7dc3017c78e79ddb7f0e86c163c
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/cores/rp2040/SerialUART.cpp
      - id: interface_runtime_i2c
        local_file: reference/interface_defaults/rp_Wire.cpp
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: a27b11701b99a3d7e1936fc47ebb05d639ca318357bba574800b5bbd40c80075
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/libraries/Wire/src/Wire.cpp
      - id: interface_runtime_spi
        local_file: reference/interface_defaults/rp_SPI.cpp
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework API construction/default behavior; USB Serial is separate
          from UART pin aliases
        sha256: 523423a2d53d9cb5ce37ee7c3533850fcaea3c43e50a4e55454e4dc3e81e6029
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/libraries/SPI/src/SPI.cpp
      svg_details:
        height: 51
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 21
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: raspberry_pi
      taxonomy_15: pico_2_w_with_headers
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2350a
      taxonomy_5: pico
      taxonomy_6: wifi_bluetooth
      taxonomy_7: with_headers
      taxonomy_8: 21_mm_width_51_mm_height
      taxonomy_9: ''
      type_1: microcontroller
      type_2: rp2350a
      type_3: pico
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2350a_pico_wifi_bluetooth_with_headers_21_mm_width_51_mm_height_raspberry_pi_pico_2_w_with_headers
part_number: pico_2_w_with_headers
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
pinout_status: documented_contact_inventory
pins:
  expansion_1:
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
    chip_pin_number: '2'
    connector: expansion
    default_interface_roles:
    - interface: uart
      signal: tx
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM0A
    - PIO
    - UART0_TX
    - I2C0_SDA
    - SPI0_RX
    gpio: 0
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO0
    number: '1'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 24.13
  expansion_10:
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
    chip_pin_number: '10'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM3B
    - PIO
    - UART1_RTS
    - I2C1_SCL
    - SPI0_TX
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO7
    number: '10'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 1.27
  expansion_11:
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
    connector: expansion
    default_interface_roles:
    - interface: uart_secondary
      signal: tx
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4A
    - PIO
    - UART1_TX
    - I2C0_SDA
    - SPI1_RX
    gpio: 8
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO8
    number: '11'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -1.27
  expansion_12:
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
    connector: expansion
    default_interface_roles:
    - interface: uart_secondary
      signal: rx
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4B
    - PIO
    - UART1_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 9
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO9
    number: '12'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -3.81
  expansion_13:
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
    number: '13'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: -8.89
    y_mm: -6.35
  expansion_14:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM5A
    - PIO
    - UART1_CTS
    - I2C1_SDA
    - SPI1_SCK
    gpio: 10
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO10
    number: '14'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -8.89
  expansion_15:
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
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM5B
    - PIO
    - UART1_RTS
    - I2C1_SCL
    - SPI1_TX
    gpio: 11
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO11
    number: '15'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -11.43
  expansion_16:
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
    connector: expansion
    default_interface_roles:
    - interface: spi_secondary
      signal: miso
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM6A
    - PIO
    - UART0_TX
    - I2C0_SDA
    - SPI1_RX
    gpio: 12
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO12
    number: '16'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -13.97
  expansion_17:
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
    chip_pin_number: '17'
    connector: expansion
    default_interface_roles:
    - interface: spi_secondary
      signal: ss
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM6B
    - PIO
    - UART0_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 13
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO13
    number: '17'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -16.51
  expansion_18:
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
    number: '18'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: -8.89
    y_mm: -19.05
  expansion_19:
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
    chip_pin_number: '18'
    connector: expansion
    default_interface_roles:
    - interface: spi_secondary
      signal: sck
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM7A
    - PIO
    - UART0_CTS
    - I2C1_SDA
    - SPI1_SCK
    gpio: 14
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO14
    number: '19'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -21.59
  expansion_2:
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
    chip_pin_number: '3'
    connector: expansion
    default_interface_roles:
    - interface: uart
      signal: rx
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM0B
    - PIO
    - UART0_RX
    - I2C0_SCL
    - SPI0_CSn
    gpio: 1
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO1
    number: '2'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 21.59
  expansion_20:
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
    chip_pin_number: '19'
    connector: expansion
    default_interface_roles:
    - interface: spi_secondary
      signal: mosi
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM7B
    - PIO
    - UART0_RTS
    - I2C1_SCL
    - SPI1_TX
    gpio: 15
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO15
    number: '20'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -24.13
  expansion_21:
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
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: miso
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM0A
    - PIO
    - UART0_TX
    - I2C0_SDA
    - SPI0_RX
    gpio: 16
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO16
    number: '21'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -24.13
  expansion_22:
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
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: ss
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM0B
    - PIO
    - UART0_RX
    - I2C0_SCL
    - SPI0_CSn
    gpio: 17
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO17
    number: '22'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -21.59
  expansion_23:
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
    number: '23'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: -19.05
  expansion_24:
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
    chip_pin_number: '29'
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: sck
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM1A
    - PIO
    - UART0_CTS
    - I2C1_SDA
    - SPI0_SCK
    gpio: 18
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO18
    number: '24'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -16.51
  expansion_25:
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
    chip_pin_number: '31'
    connector: expansion
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM1B
    - PIO
    - UART0_RTS
    - I2C1_SCL
    - SPI0_TX
    gpio: 19
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO19
    number: '25'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -13.97
  expansion_26:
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
    chip_pin_number: '32'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM2A
    - PIO
    - UART1_TX
    - I2C0_SDA
    - SPI0_RX
    gpio: 20
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO20
    number: '26'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -11.43
  expansion_27:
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
    chip_pin_number: '33'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM2B
    - PIO
    - UART1_RX
    - I2C0_SCL
    - SPI0_CSn
    gpio: 21
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO21
    number: '27'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -8.89
  expansion_28:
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
    number: '28'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: -6.35
  expansion_29:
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
    chip_pin_number: '34'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM3A
    - PIO
    - UART1_CTS
    - I2C1_SDA
    - SPI0_SCK
    gpio: 22
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO22
    number: '29'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -3.81
  expansion_3:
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
    number: '3'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: -8.89
    y_mm: 19.05
  expansion_30:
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
    - RUN
    gpio: null
    name: RUN
    number: '30'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: control
    x_mm: 8.89
    y_mm: -1.27
  expansion_31:
    adc_channel: 0
    adc_unit: 0
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: expansion
    default_interface_roles:
    - interface: i2c_secondary
      signal: sda
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM5A
    - PIO
    - UART1_CTS
    - I2C1_SDA
    - SPI1_SCK
    gpio: 26
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO26
    number: '31'
    restrictions: []
    signal_types:
    - digital
    - analog
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: 1.27
  expansion_32:
    adc_channel: 1
    adc_unit: 0
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: expansion
    default_interface_roles:
    - interface: i2c_secondary
      signal: scl
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM5B
    - PIO
    - UART1_RTS
    - I2C1_SCL
    - SPI1_TX
    gpio: 27
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO27
    number: '32'
    restrictions: []
    signal_types:
    - digital
    - analog
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: 3.81
  expansion_33:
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
    - AGND
    gpio: null
    name: AGND
    number: '33'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: 6.35
  expansion_34:
    adc_channel: 2
    adc_unit: 0
    aliases: []
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '42'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM6A
    - PIO
    - UART0_TX
    - I2C0_SDA
    - SPI1_RX
    gpio: 28
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: GPIO28
    number: '34'
    restrictions: []
    signal_types:
    - digital
    - analog
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: 8.89
  expansion_35:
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
    - ADC_VREF
    gpio: null
    name: ADC_VREF
    number: '35'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: analog_reference
    x_mm: 8.89
    y_mm: 11.43
  expansion_36:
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
    - 3V3_OUT
    gpio: null
    name: 3V3_OUT
    number: '36'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 13.97
  expansion_37:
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
    - 3V3_EN
    gpio: null
    name: 3V3_EN
    number: '37'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: control
    x_mm: 8.89
    y_mm: 16.51
  expansion_38:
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
    number: '38'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: 19.05
  expansion_39:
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
    - VSYS
    gpio: null
    name: VSYS
    number: '39'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 21.59
  expansion_4:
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
    chip_pin_number: '4'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM1A
    - PIO
    - UART0_CTS
    - I2C1_SDA
    - SPI0_SCK
    gpio: 2
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO2
    number: '4'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 16.51
  expansion_40:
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
    - VBUS
    gpio: null
    name: VBUS
    number: '40'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 24.13
  expansion_5:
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
    chip_pin_number: '5'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM1B
    - PIO
    - UART0_RTS
    - I2C1_SCL
    - SPI0_TX
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO3
    number: '5'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 13.97
  expansion_6:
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
    chip_pin_number: '7'
    connector: expansion
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM2A
    - PIO
    - UART1_TX
    - I2C0_SDA
    - SPI0_RX
    gpio: 4
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO4
    number: '6'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 11.43
  expansion_7:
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
    chip_pin_number: '8'
    connector: expansion
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM2B
    - PIO
    - UART1_RX
    - I2C0_SCL
    - SPI0_CSn
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO5
    number: '7'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 8.89
  expansion_8:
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
    number: '8'
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: -8.89
    y_mm: 6.35
  expansion_9:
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
    chip_pin_number: '9'
    connector: expansion
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM3A
    - PIO
    - UART1_CTS
    - I2C1_SDA
    - SPI0_SCK
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO6
    number: '9'
    restrictions: []
    signal_types:
    - digital
    source_id: datasheet
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 3.81
  swd_GND:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: swd
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    number: GND
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: ground
    x_mm: null
    y_mm: null
  swd_SWCLK:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: swd
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWCLK
    gpio: null
    name: SWCLK
    number: SWCLK
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: debug
    x_mm: null
    y_mm: null
  swd_SWDIO:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: swd
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDIO
    gpio: null
    name: SWDIO
    number: SWDIO
    restrictions: []
    signal_types: []
    source_id: datasheet
    surface: unspecified
    type: debug
    x_mm: null
    y_mm: null
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: datasheet
  scope: 40-pin expansion pinout, PCB dimensions, mounting-hole drawing, memory and
    onboard GPIO
  title: Raspberry Pi Pico 2 W With Headers base board datasheet
  url: https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf
- accessed: '2026-10-20'
  id: drawing
  local_file: reference/mechanical.png
  scope: Rendered mechanical drawing from datasheet
  sha256: 9ee76baa477d0187536097d388b7e53d359291b973d30a776c17a7e8543920c6
  title: Manufacturer mechanical drawing
  url: https://datasheets.raspberrypi.com/picow/pico-2-w-datasheet.pdf
- accessed: '2026-10-20'
  id: variants
  scope: Headered variants and chip families
  title: Raspberry Pi Pico series
  url: https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_rpipico2w.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: a603b2be94a070a1a1c052056a33f7f1102476037a92314635c46370a6630387
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/rpipico2w/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 24576028c2081b248d94dd39cb4a7c038d7d0b099009929c0e620f156ae70d0c
  source_document_sha256: 12fb03a0c15a09f5bd61d32ce1a59e1bca721b6e9aa059494b060623fcb7a26f
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/boards.txt
- id: interface_runtime_uart
  local_file: reference/interface_defaults/rp_SerialUART.cpp
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: 52976eb468d3a8776a685eb3cd9f770023c2b7dc3017c78e79ddb7f0e86c163c
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/cores/rp2040/SerialUART.cpp
- id: interface_runtime_i2c
  local_file: reference/interface_defaults/rp_Wire.cpp
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: a27b11701b99a3d7e1936fc47ebb05d639ca318357bba574800b5bbd40c80075
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/libraries/Wire/src/Wire.cpp
- id: interface_runtime_spi
  local_file: reference/interface_defaults/rp_SPI.cpp
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework API construction/default behavior; USB Serial is separate from
    UART pin aliases
  sha256: 523423a2d53d9cb5ce37ee7c3533850fcaea3c43e50a4e55454e4dc3e81e6029
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/libraries/SPI/src/SPI.cpp
svg_details:
  height: 51
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 21
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: raspberry_pi
taxonomy_14_capital: Raspberry Pi
taxonomy_14_first_letter: r
taxonomy_14_first_letter_upper: R
taxonomy_14_length_1: r
taxonomy_14_length_2: ra
taxonomy_14_length_3: ras
taxonomy_14_length_4: rasp
taxonomy_14_length_5: raspb
taxonomy_14_upper: RASPBERRY_PI
taxonomy_14_upper_length_1: R
taxonomy_14_upper_length_2: RA
taxonomy_14_upper_length_3: RAS
taxonomy_14_upper_length_4: RASP
taxonomy_14_upper_length_5: RASPB
taxonomy_15: pico_2_w_with_headers
taxonomy_15_capital: Pico 2 W With Headers
taxonomy_15_first_letter: p
taxonomy_15_first_letter_upper: P
taxonomy_15_length_1: p
taxonomy_15_length_2: pi
taxonomy_15_length_3: pic
taxonomy_15_length_4: pico
taxonomy_15_length_5: pico_
taxonomy_15_upper: PICO_2_W_WITH_HEADERS
taxonomy_15_upper_length_1: P
taxonomy_15_upper_length_2: PI
taxonomy_15_upper_length_3: PIC
taxonomy_15_upper_length_4: PICO
taxonomy_15_upper_length_5: PICO_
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
taxonomy_4: rp2350a
taxonomy_4_capital: Rp2350A
taxonomy_4_first_letter: r
taxonomy_4_first_letter_upper: R
taxonomy_4_length_1: r
taxonomy_4_length_2: rp
taxonomy_4_length_3: rp2
taxonomy_4_length_4: rp23
taxonomy_4_length_5: rp235
taxonomy_4_upper: RP2350A
taxonomy_4_upper_length_1: R
taxonomy_4_upper_length_2: RP
taxonomy_4_upper_length_3: RP2
taxonomy_4_upper_length_4: RP23
taxonomy_4_upper_length_5: RP235
taxonomy_5: pico
taxonomy_5_capital: Pico
taxonomy_5_first_letter: p
taxonomy_5_first_letter_upper: P
taxonomy_5_length_1: p
taxonomy_5_length_2: pi
taxonomy_5_length_3: pic
taxonomy_5_length_4: pico
taxonomy_5_length_5: pico
taxonomy_5_upper: PICO
taxonomy_5_upper_length_1: P
taxonomy_5_upper_length_2: PI
taxonomy_5_upper_length_3: PIC
taxonomy_5_upper_length_4: PICO
taxonomy_5_upper_length_5: PICO
taxonomy_6: wifi_bluetooth
taxonomy_6_capital: Wifi Bluetooth
taxonomy_6_first_letter: w
taxonomy_6_first_letter_upper: W
taxonomy_6_length_1: w
taxonomy_6_length_2: wi
taxonomy_6_length_3: wif
taxonomy_6_length_4: wifi
taxonomy_6_length_5: wifi_
taxonomy_6_upper: WIFI_BLUETOOTH
taxonomy_6_upper_length_1: W
taxonomy_6_upper_length_2: WI
taxonomy_6_upper_length_3: WIF
taxonomy_6_upper_length_4: WIFI
taxonomy_6_upper_length_5: WIFI_
taxonomy_7: with_headers
taxonomy_7_capital: With Headers
taxonomy_7_first_letter: w
taxonomy_7_first_letter_upper: W
taxonomy_7_length_1: w
taxonomy_7_length_2: wi
taxonomy_7_length_3: wit
taxonomy_7_length_4: with
taxonomy_7_length_5: with_
taxonomy_7_upper: WITH_HEADERS
taxonomy_7_upper_length_1: W
taxonomy_7_upper_length_2: WI
taxonomy_7_upper_length_3: WIT
taxonomy_7_upper_length_4: WITH
taxonomy_7_upper_length_5: WITH_
taxonomy_8: 21_mm_width_51_mm_height
taxonomy_8_capital: 21 mm Width 51 mm Height
taxonomy_8_first_letter: '2'
taxonomy_8_first_letter_upper: '2'
taxonomy_8_length_1: '2'
taxonomy_8_length_2: '21'
taxonomy_8_length_3: '21_'
taxonomy_8_length_4: 21_m
taxonomy_8_length_5: 21_mm
taxonomy_8_upper: 21_MM_WIDTH_51_MM_HEIGHT
taxonomy_8_upper_length_1: '2'
taxonomy_8_upper_length_2: '21'
taxonomy_8_upper_length_3: '21_'
taxonomy_8_upper_length_4: 21_M
taxonomy_8_upper_length_5: 21_MM
taxonomy_9: ''
type_1: microcontroller
type_2: rp2350a
type_3: pico
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
