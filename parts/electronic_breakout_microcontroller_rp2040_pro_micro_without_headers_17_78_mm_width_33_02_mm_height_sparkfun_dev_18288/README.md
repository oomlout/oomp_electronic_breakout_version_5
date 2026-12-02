<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers 17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers 17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288 |
| md5_6 | 620806 |
| md5_6_alpha | 3tp8m |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2040 |
| taxonomy_5 | pro_micro |
| taxonomy_7 | without_headers |
| taxonomy_8 | 17_78_mm_width_33_02_mm_height |
| taxonomy_14 | sparkfun |
| taxonomy_15 | dev_18288 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: without_headers
bip_39_2_word_array:
- ginger
- dizzy
bip_39_2_word_no_space: gingerdizzy
bip_39_2_word_space: ginger dizzy
bip_39_2_word_underscore: ginger_dizzy
bip_39_3_word_array:
- ginger
- dizzy
- pact
bip_39_3_word_no_space: gingerdizzypact
bip_39_3_word_space: ginger dizzy pact
bip_39_3_word_underscore: ginger_dizzy_pact
bip_39_full_array:
- ginger
- dizzy
- pact
- detail
- peasant
- clarify
- pole
- poverty
- disease
- barely
- canyon
- dash
bip_39_full_no_space: gingerdizzypactdetailpeasantclarifypolepovertydiseasebarelycanyondash
bip_39_full_space: ginger dizzy pact detail peasant clarify pole poverty disease barely
  canyon dash
bip_39_full_underscore: ginger_dizzy_pact_detail_peasant_clarify_pole_poverty_disease_barely_canyon_dash
breakout_description: 17_78_mm_width_33_02_mm_height
breakout_pcb_height: 33.02
breakout_pcb_width: 17.78
chip:
  family: rp2040
  oomp_id: electronic_ic_qfn_56_microcontroller_rp2_raspberry_pi_rp2040
  part_number: rp2040
  silicon_revision: null
chip_resources:
  clock_max_mhz: 133
  cpu_core_count: 2
  general_purpose_spi_controllers: 2
  hardware_i2c_controllers: 2
  hardware_uart_controllers: 2
  pio_state_machines: 8
  pwm_channels: 16
  scope: silicon resources; board routing and firmware may reduce availability
  source_id: chip_datasheet
connectors:
  J2:
    cad_footprint: JST04_1MM_RA
    cad_reference: J2
    contact_count: 4
    source_id: cad
  J3:
    cad_footprint: 1X12_CASTELLATED
    cad_reference: J3
    contact_count: 24
    source_id: cad
  J4:
    cad_footprint: 1X12_CASTELLATED
    cad_reference: J4
    contact_count: 24
    source_id: cad
  JP14:
    cad_footprint: USB-SOLDER-PADS
    cad_reference: JP14
    contact_count: 4
    source_id: cad
  TP1:
    cad_footprint: PAD.03X.05
    cad_reference: TP1
    contact_count: 1
    source_id: cad
  TP2:
    cad_footprint: PAD.03X.05
    cad_reference: TP2
    contact_count: 1
    source_id: cad
  TP3:
    cad_footprint: PAD.03X.05
    cad_reference: TP3
    contact_count: 1
    source_id: cad
coordinate_system:
  origin: centre_of_pcb_outline
  units: mm
  view: top_with_usb_at_positive_y
  x_positive: right
  y_positive: towards_usb
data_gaps:
- Assembled height and component keepout envelopes have not been captured.
default_interfaces:
  i2c:
    api: Wire
    basis: framework_defaults
    framework: arduino-pico
    notes: []
    peripheral: i2c0
    pin_keys:
      scl:
      - J2_4
      sda:
      - J2_3
    protocol: i2c
    scl_gpio: 17
    sda_gpio: 16
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: sparkfun_promicrorp2040
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-pico
    miso_gpio: 20
    mosi_gpio: 23
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: spi0
    pin_keys:
      miso:
      - J4_10
      - J4_10B
      mosi:
      - J4_11
      - J4_11B
      sck:
      - J4_9
      - J4_9B
      ss:
      - J4_12
      - J4_12B
    protocol: spi
    sck_gpio: 22
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 21
    status: documented
    variant: sparkfun_promicrorp2040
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
      - J3_11
      - J3_11B
      tx:
      - J3_12
      - J3_12B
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
    variant: sparkfun_promicrorp2040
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
      - J3_1
      - J3_1B
      tx:
      - J3_2
      - J3_2B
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
    variant: sparkfun_promicrorp2040
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: b99c037ffe2cb9312adb199eb895f65b2375290a168c10adbe9e009f1885bf40
dimensions_mm:
  assembled_height: null
  height: 33.02
  pcb_thickness: 0.8
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  width: 17.78
directory: parts/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  usb_connector: usb_c
form_factor: pro_micro
gpio_summary:
  analog_candidates:
  - 26
  - 27
  - 28
  - 29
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
  - 16
  - 17
  - 20
  - 21
  - 22
  - 23
  - 26
  - 27
  - 28
  - 29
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
  - 16
  - 17
  - 20
  - 21
  - 22
  - 23
  - 26
  - 27
  - 28
  - 29
id: electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
id_no_class: electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
id_no_size: electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
id_no_type: electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2040_pro_micro_17_78_mm_width_33_02_mm_height_24_pin_sparkfun_dev_18288
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
manufacturer: sparkfun
md5: 6208067a9e2a2253e9e5483f0250871b
md5_10: 6208067a9e
md5_10_upper: 6208067A9E
md5_5: '62080'
md5_5_upper: '62080'
md5_6: '620806'
md5_6_alpha: 3tp8m
md5_6_alpha_upper: 3TP8M
md5_6_upper: '620806'
memory:
  external_flash_bytes: 16777216
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_status: none_shown_in_captured_manufacturer_sources
mounting_holes: []
name: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers 17 78 Mm
  Width 33 02 Mm Height Sparkfun Dev 18288
name_no_class: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers
  17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288
name_no_size: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers
  17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288
name_no_type: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers
  17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288
name_proper: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers
  17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288
name_readable: SparkFun Pro Micro RP2040
name_space: electronic breakout microcontroller rp2040 pro micro without headers 17
  78 mm width 33 02 mm height sparkfun dev 18288
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 PRO MICRO WITHOUT HEADERS 17
  78 MM WIDTH 33 02 MM HEIGHT SPARKFUN DEV 18288
notes:
- Pin numbers and net names follow manufacturer CAD; firmware aliases such as D3 are
  not GPIO numbers. Connector pad coordinates are solder-pad centres, not mating-contact
  positions.
- Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
  Extra castellated Eagle pad numbers remain separate entries.
- DEV-18288 is the replacement listing for retired DEV-17717; the manufacturer's linked
  design repository supplies this board definition.
onboard_gpio_connections:
- gpio: 0
  net_name: 0/TX0
  source_id: cad
- gpio: 1
  net_name: 1/RX0
  source_id: cad
- gpio: 2
  net_name: '2'
  source_id: cad
- gpio: 3
  net_name: '3'
  source_id: cad
- gpio: 4
  net_name: '4'
  source_id: cad
- gpio: 5
  net_name: '5'
  source_id: cad
- gpio: 6
  net_name: '6'
  source_id: cad
- gpio: 7
  net_name: '7'
  source_id: cad
- gpio: 8
  net_name: 8/TX1
  source_id: cad
- gpio: 9
  net_name: 9/RX1
  source_id: cad
- gpio: 16
  net_name: 16/SDA
  source_id: cad
- gpio: 17
  net_name: 17/SCL
  source_id: cad
- gpio: 20
  net_name: 20/SPI_CIPO
  source_id: cad
- gpio: 21
  net_name: 21/SPI_!CS!
  source_id: cad
- gpio: 22
  net_name: 22/SPI_SCK
  source_id: cad
- gpio: 23
  net_name: 23/SPI_COPI
  source_id: cad
- gpio: 25
  net_name: 25/WS2812-DI
  source_id: cad
- gpio: 26
  net_name: A0
  source_id: cad
- gpio: 27
  net_name: A1
  source_id: cad
- gpio: 28
  net_name: A2
  source_id: cad
- gpio: 29
  net_name: A3
  source_id: cad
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
        header_scope: main_expansion_headers_only
        headers: without_headers
      breakout_description: 17_78_mm_width_33_02_mm_height
      breakout_pcb_height: 33.02
      breakout_pcb_width: 17.78
      chip:
        family: rp2040
        oomp_id: electronic_ic_qfn_56_microcontroller_rp2_raspberry_pi_rp2040
        part_number: rp2040
        silicon_revision: null
      chip_resources:
        clock_max_mhz: 133
        cpu_core_count: 2
        general_purpose_spi_controllers: 2
        hardware_i2c_controllers: 2
        hardware_uart_controllers: 2
        pio_state_machines: 8
        pwm_channels: 16
        scope: silicon resources; board routing and firmware may reduce availability
        source_id: chip_datasheet
      connectors:
        J2:
          cad_footprint: JST04_1MM_RA
          cad_reference: J2
          contact_count: 4
          source_id: cad
        J3:
          cad_footprint: 1X12_CASTELLATED
          cad_reference: J3
          contact_count: 24
          source_id: cad
        J4:
          cad_footprint: 1X12_CASTELLATED
          cad_reference: J4
          contact_count: 24
          source_id: cad
        JP14:
          cad_footprint: USB-SOLDER-PADS
          cad_reference: JP14
          contact_count: 4
          source_id: cad
        TP1:
          cad_footprint: PAD.03X.05
          cad_reference: TP1
          contact_count: 1
          source_id: cad
        TP2:
          cad_footprint: PAD.03X.05
          cad_reference: TP2
          contact_count: 1
          source_id: cad
        TP3:
          cad_footprint: PAD.03X.05
          cad_reference: TP3
          contact_count: 1
          source_id: cad
      coordinate_system:
        origin: centre_of_pcb_outline
        units: mm
        view: top_with_usb_at_positive_y
        x_positive: right
        y_positive: towards_usb
      data_gaps:
      - Assembled height and component keepout envelopes have not been captured.
      default_interfaces:
        i2c:
          api: Wire
          basis: framework_defaults
          framework: arduino-pico
          notes: []
          peripheral: i2c0
          pin_keys:
            scl:
            - J2_4
            sda:
            - J2_3
          protocol: i2c
          scl_gpio: 17
          sda_gpio: 16
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: sparkfun_promicrorp2040
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-pico
          miso_gpio: 20
          mosi_gpio: 23
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: spi0
          pin_keys:
            miso:
            - J4_10
            - J4_10B
            mosi:
            - J4_11
            - J4_11B
            sck:
            - J4_9
            - J4_9B
            ss:
            - J4_12
            - J4_12B
          protocol: spi
          sck_gpio: 22
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 21
          status: documented
          variant: sparkfun_promicrorp2040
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
            - J3_11
            - J3_11B
            tx:
            - J3_12
            - J3_12B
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
          variant: sparkfun_promicrorp2040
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
            - J3_1
            - J3_1B
            tx:
            - J3_2
            - J3_2B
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
          variant: sparkfun_promicrorp2040
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: b99c037ffe2cb9312adb199eb895f65b2375290a168c10adbe9e009f1885bf40
      dimensions_mm:
        assembled_height: null
        height: 33.02
        pcb_thickness: 0.8
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        width: 17.78
      directory: parts\electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        usb_connector: usb_c
      form_factor: pro_micro
      gpio_summary:
        analog_candidates:
        - 26
        - 27
        - 28
        - 29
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
        - 16
        - 17
        - 20
        - 21
        - 22
        - 23
        - 26
        - 27
        - 28
        - 29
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
        - 16
        - 17
        - 20
        - 21
        - 22
        - 23
        - 26
        - 27
        - 28
        - 29
      interface_defaults_version: 1
      item_kind: breakout
      lab_support:
        automatic_firmware_enable: false
        gpio_matrix_routing: false
        requires_reviewed_board_profile: true
        status: catalogue_reference_only
      legacy_ids:
      - electronic_breakout_microcontroller_rp2040_pro_micro_17_78_mm_width_33_02_mm_height_24_pin_sparkfun_dev_18288
      manufacturer: sparkfun
      memory:
        external_flash_bytes: 16777216
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_status: none_shown_in_captured_manufacturer_sources
      mounting_holes: []
      name: electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
      name_proper: Electronic Breakout Microcontroller Rp2040 Pro Micro Without Headers
        17 78 Mm Width 33 02 Mm Height Sparkfun Dev 18288
      name_readable: SparkFun Pro Micro RP2040
      name_space: electronic breakout microcontroller rp2040 pro micro without headers
        17 78 mm width 33 02 mm height sparkfun dev 18288
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 PRO MICRO WITHOUT HEADERS
        17 78 MM WIDTH 33 02 MM HEIGHT SPARKFUN DEV 18288
      notes:
      - Pin numbers and net names follow manufacturer CAD; firmware aliases such as
        D3 are not GPIO numbers. Connector pad coordinates are solder-pad centres,
        not mating-contact positions.
      - Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
        Extra castellated Eagle pad numbers remain separate entries.
      - DEV-18288 is the replacement listing for retired DEV-17717; the manufacturer's
        linked design repository supplies this board definition.
      onboard_gpio_connections:
      - gpio: 0
        net_name: 0/TX0
        source_id: cad
      - gpio: 1
        net_name: 1/RX0
        source_id: cad
      - gpio: 2
        net_name: '2'
        source_id: cad
      - gpio: 3
        net_name: '3'
        source_id: cad
      - gpio: 4
        net_name: '4'
        source_id: cad
      - gpio: 5
        net_name: '5'
        source_id: cad
      - gpio: 6
        net_name: '6'
        source_id: cad
      - gpio: 7
        net_name: '7'
        source_id: cad
      - gpio: 8
        net_name: 8/TX1
        source_id: cad
      - gpio: 9
        net_name: 9/RX1
        source_id: cad
      - gpio: 16
        net_name: 16/SDA
        source_id: cad
      - gpio: 17
        net_name: 17/SCL
        source_id: cad
      - gpio: 20
        net_name: 20/SPI_CIPO
        source_id: cad
      - gpio: 21
        net_name: 21/SPI_!CS!
        source_id: cad
      - gpio: 22
        net_name: 22/SPI_SCK
        source_id: cad
      - gpio: 23
        net_name: 23/SPI_COPI
        source_id: cad
      - gpio: 25
        net_name: 25/WS2812-DI
        source_id: cad
      - gpio: 26
        net_name: A0
        source_id: cad
      - gpio: 27
        net_name: A1
        source_id: cad
      - gpio: 28
        net_name: A2
        source_id: cad
      - gpio: 29
        net_name: A3
        source_id: cad
      oobb_details: []
      part_number: dev_18288
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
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
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -1.5
            y_mm: -11.43
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -1.5
          y_mm: -11.43
        J2_2:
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
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: '2'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -0.5
            y_mm: -11.43
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -0.5
          y_mm: -11.43
        J2_3:
          adc_channel: null
          adc_unit: null
          aliases:
          - 16/SDA
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '27'
          connector: J2
          default_interface_roles:
          - interface: i2c
            signal: sda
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
          name: SDA
          net_name: 16/SDA
          number: '3'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 0.5
            y_mm: -11.43
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 0.5
          y_mm: -11.43
        J2_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - 17/SCL
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '28'
          connector: J2
          default_interface_roles:
          - interface: i2c
            signal: scl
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
          name: SCL
          net_name: 17/SCL
          number: '4'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 1.5
            y_mm: -11.43
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 1.5
          y_mm: -11.43
        J3_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - 9/RX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '12'
          connector: J3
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
          name: RX1
          net_name: 9/RX1
          number: '1'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -15.24
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -15.24
        J3_10:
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
          net_name: GND
          number: '10'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 7.62
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -7.62
          y_mm: 7.62
        J3_10B:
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
          net_name: GND
          number: 10B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 7.62
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -9.19
          y_mm: 7.62
        J3_11:
          adc_channel: null
          adc_unit: null
          aliases:
          - 1/RX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '3'
          connector: J3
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
          name: RX0
          net_name: 1/RX0
          number: '11'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 10.16
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 10.16
        J3_11B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 1/RX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '3'
          connector: J3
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
          name: RX0
          net_name: 1/RX0
          number: 11B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 10.16
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: 10.16
        J3_12:
          adc_channel: null
          adc_unit: null
          aliases:
          - 0/TX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '2'
          connector: J3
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
          name: TX0
          net_name: 0/TX0
          number: '12'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 12.7
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 12.7
        J3_12B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 0/TX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '2'
          connector: J3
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
          name: TX0
          net_name: 0/TX0
          number: 12B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 12.7
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: 12.7
        J3_1B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 9/RX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '12'
          connector: J3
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
          name: RX1
          net_name: 9/RX1
          number: 1B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -15.24
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -15.24
        J3_2:
          adc_channel: null
          adc_unit: null
          aliases:
          - 8/TX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '11'
          connector: J3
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
          name: TX1
          net_name: 8/TX1
          number: '2'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -12.7
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -12.7
        J3_2B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 8/TX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '11'
          connector: J3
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
          name: TX1
          net_name: 8/TX1
          number: 2B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -12.7
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -12.7
        J3_3:
          adc_channel: null
          adc_unit: null
          aliases:
          - '7'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: J3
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
          name: '7'
          net_name: '7'
          number: '3'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -10.16
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -10.16
        J3_3B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '7'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: J3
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
          name: '7'
          net_name: '7'
          number: 3B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -10.16
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -10.16
        J3_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - '6'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: J3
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
          name: '6'
          net_name: '6'
          number: '4'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -7.62
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -7.62
        J3_4B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '6'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: J3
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
          name: '6'
          net_name: '6'
          number: 4B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -7.62
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -7.62
        J3_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - '5'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: J3
          default_interface_roles: []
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
          name: '5'
          net_name: '5'
          number: '5'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -5.08
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -5.08
        J3_5B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '5'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: J3
          default_interface_roles: []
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
          name: '5'
          net_name: '5'
          number: 5B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -5.08
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -5.08
        J3_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - '4'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
          connector: J3
          default_interface_roles: []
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
          name: '4'
          net_name: '4'
          number: '6'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -2.54
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -2.54
        J3_6B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '4'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
          connector: J3
          default_interface_roles: []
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
          name: '4'
          net_name: '4'
          number: 6B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: -2.54
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: -2.54
        J3_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - '3'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: J3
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
          name: '3'
          net_name: '3'
          number: '7'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 0.0
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 0.0
        J3_7B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '3'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: J3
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
          name: '3'
          net_name: '3'
          number: 7B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 0.0
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: 0.0
        J3_8:
          adc_channel: null
          adc_unit: null
          aliases:
          - '2'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '4'
          connector: J3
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
          name: '2'
          net_name: '2'
          number: '8'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 2.54
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 2.54
        J3_8B:
          adc_channel: null
          adc_unit: null
          aliases:
          - '2'
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '4'
          connector: J3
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
          name: '2'
          net_name: '2'
          number: 8B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 2.54
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -9.19
          y_mm: 2.54
        J3_9:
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
          net_name: GND
          number: '9'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 5.08
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -7.62
          y_mm: 5.08
        J3_9B:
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
          net_name: GND
          number: 9B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: -9.19
            y_mm: 5.08
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -9.19
          y_mm: 5.08
        J4_1:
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
          - RAW
          gpio: null
          name: RAW
          net_name: RAW
          number: '1'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 12.7
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 7.62
          y_mm: 12.7
        J4_10:
          adc_channel: null
          adc_unit: null
          aliases:
          - 20/SPI_CIPO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '31'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: miso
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
          name: SPI_CIPO
          net_name: 20/SPI_CIPO
          number: '10'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -10.16
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -10.16
        J4_10B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 20/SPI_CIPO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '31'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: miso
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
          name: SPI_CIPO
          net_name: 20/SPI_CIPO
          number: 10B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -10.16
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -10.16
        J4_11:
          adc_channel: null
          adc_unit: null
          aliases:
          - 23/SPI_COPI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '35'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM3B
          - PIO
          - UART1_RTS
          - I2C1_SCL
          - SPI0_TX
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SPI_COPI
          net_name: 23/SPI_COPI
          number: '11'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -12.7
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -12.7
        J4_11B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 23/SPI_COPI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '35'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: mosi
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM3B
          - PIO
          - UART1_RTS
          - I2C1_SCL
          - SPI0_TX
          gpio: 23
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SPI_COPI
          net_name: 23/SPI_COPI
          number: 11B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -12.7
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -12.7
        J4_12:
          adc_channel: null
          adc_unit: null
          aliases:
          - 21/SPI_!CS!
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '32'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: ss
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
          name: SPI_!CS!
          net_name: 21/SPI_!CS!
          number: '12'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -15.24
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -15.24
        J4_12B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 21/SPI_!CS!
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '32'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: ss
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
          name: SPI_!CS!
          net_name: 21/SPI_!CS!
          number: 12B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -15.24
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -15.24
        J4_1B:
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
          - RAW
          gpio: null
          name: RAW
          net_name: RAW
          number: 1B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 12.7
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 9.19
          y_mm: 12.7
        J4_2:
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
          net_name: GND
          number: '2'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 10.16
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 7.62
          y_mm: 10.16
        J4_2B:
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
          net_name: GND
          number: 2B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 10.16
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 9.19
          y_mm: 10.16
        J4_3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: J4
          default_interface_roles: []
          direction: not_applicable
          functions:
          - '!RESET!'
          gpio: null
          name: '!RESET!'
          net_name: '!RESET!'
          number: '3'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 7.62
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 7.62
          y_mm: 7.62
        J4_3B:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: J4
          default_interface_roles: []
          direction: not_applicable
          functions:
          - '!RESET!'
          gpio: null
          name: '!RESET!'
          net_name: '!RESET!'
          number: 3B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 7.62
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 9.19
          y_mm: 7.62
        J4_4:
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
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: '4'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 5.08
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 5.08
        J4_4B:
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
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: 4B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 5.08
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 9.19
          y_mm: 5.08
        J4_5:
          adc_channel: 3
          adc_unit: 0
          aliases:
          - A3
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM6B
          - PIO
          - UART0_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 29
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3
          net_name: A3
          number: '5'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 2.54
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: 2.54
        J4_5B:
          adc_channel: 3
          adc_unit: 0
          aliases:
          - A3
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: J4
          default_interface_roles: []
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM6B
          - PIO
          - UART0_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 29
          input_only: false
          lab_analog_eligible: true
          logic_voltage_v: 3.3
          name: A3
          net_name: A3
          number: 5B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 2.54
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: 2.54
        J4_6:
          adc_channel: 2
          adc_unit: 0
          aliases:
          - A2
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: J4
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
          name: A2
          net_name: A2
          number: '6'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 0.0
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: 0.0
        J4_6B:
          adc_channel: 2
          adc_unit: 0
          aliases:
          - A2
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: J4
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
          name: A2
          net_name: A2
          number: 6B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: 0.0
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: 0.0
        J4_7:
          adc_channel: 1
          adc_unit: 0
          aliases:
          - A1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '39'
          connector: J4
          default_interface_roles: []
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
          name: A1
          net_name: A1
          number: '7'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -2.54
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -2.54
        J4_7B:
          adc_channel: 1
          adc_unit: 0
          aliases:
          - A1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '39'
          connector: J4
          default_interface_roles: []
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
          name: A1
          net_name: A1
          number: 7B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -2.54
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -2.54
        J4_8:
          adc_channel: 0
          adc_unit: 0
          aliases:
          - A0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '38'
          connector: J4
          default_interface_roles: []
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
          name: A0
          net_name: A0
          number: '8'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -5.08
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -5.08
        J4_8B:
          adc_channel: 0
          adc_unit: 0
          aliases:
          - A0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '38'
          connector: J4
          default_interface_roles: []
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
          name: A0
          net_name: A0
          number: 8B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -5.08
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -5.08
        J4_9:
          adc_channel: null
          adc_unit: null
          aliases:
          - 22/SPI_SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '34'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: sck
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
          name: SPI_SCK
          net_name: 22/SPI_SCK
          number: '9'
          physical_contacts:
          - drill_mm: 0.85
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -7.62
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -7.62
        J4_9B:
          adc_channel: null
          adc_unit: null
          aliases:
          - 22/SPI_SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '34'
          connector: J4
          default_interface_roles:
          - interface: spi
            signal: sck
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
          name: SPI_SCK
          net_name: 22/SPI_SCK
          number: 9B
          physical_contacts:
          - drill_mm: 1.7
            kind: pad
            side: both
            source_id: cad
            x_mm: 9.19
            y_mm: -7.62
          primary_drill_mm: 1.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 9.19
          y_mm: -7.62
        JP14_D+:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP14
          default_interface_roles: []
          direction: not_applicable
          functions:
          - RP_D+
          gpio: null
          name: RP_D+
          net_name: RP_D+
          number: D+
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 0.889
            y_mm: 14.859
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 0.889
          y_mm: 14.859
        JP14_D-:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP14
          default_interface_roles: []
          direction: not_applicable
          functions:
          - RP_D-
          gpio: null
          name: RP_D-
          net_name: RP_D-
          number: D-
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -0.889
            y_mm: 14.859
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -0.889
          y_mm: 14.859
        JP14_GND:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP14
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: GND
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 2.667
            y_mm: 14.859
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 2.667
          y_mm: 14.859
        JP14_VBUS:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP14
          default_interface_roles: []
          direction: not_applicable
          functions:
          - V_USB
          gpio: null
          name: V_USB
          net_name: V_USB
          number: VBUS
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -2.667
            y_mm: 14.859
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -2.667
          y_mm: 14.859
        TP1_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '24'
          connector: TP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDCK
          gpio: null
          name: SWDCK
          net_name: SWDCK
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.27
            y_mm: -10.16
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -1.27
          y_mm: -10.16
        TP2_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '25'
          connector: TP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDIO
          gpio: null
          name: SWDIO
          net_name: SWDIO
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.27
            y_mm: -10.16
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: 1.27
          y_mm: -10.16
        TP3_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - N$1
          gpio: null
          name: N$1
          net_name: N$1
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 7.62
            y_mm: 15.24
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 7.62
          y_mm: 15.24
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: cad
        local_file: reference/board.brd
        scope: Connector nets and pad centres, PCB outline and mounting holes
        sha256: e33679100b1a6a64c3360ce01fe8a3daa806951bc8a5e32529c87b9d51daee7c
        title: Manufacturer Eagle board
        url: https://raw.githubusercontent.com/sparkfun/SparkFun_Pro_Micro-RP2040/main/Hardware/SparkFun_ProMicro-RP2040.brd
      - accessed: '2026-10-20'
        id: schematic
        local_file: reference/schematic.sch
        scope: Circuit and board net names
        sha256: c7b9d6064cf55b1693699b5aa6a4eb9515af8ba98d02f92dcc73b0305162b150
        title: Manufacturer Eagle schematic
        url: https://raw.githubusercontent.com/sparkfun/SparkFun_Pro_Micro-RP2040/main/Hardware/SparkFun_ProMicro-RP2040.sch
      - accessed: '2026-10-20'
        id: product
        scope: Chip, flash capacity, product and assembly identification
        title: SparkFun Pro Micro RP2040
        url: https://www.sparkfun.com/sparkfun-pro-micro-rp2040.html
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_sparkfun_promicrorp2040.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 5e9bdb739f8802d398ffe415ffe8decd2ecd8038fe9b8aed9870a92862c987de
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/sparkfun_promicrorp2040/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 91da3674e52f111645a280f0a3ebfd9a4cf2580ab69837c72439305888d56c8e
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
        height: 33.02
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.78
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: sparkfun
      taxonomy_15: dev_18288
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2040
      taxonomy_5: pro_micro
      taxonomy_6: ''
      taxonomy_7: without_headers
      taxonomy_8: 17_78_mm_width_33_02_mm_height
      taxonomy_9: ''
      type_1: microcontroller
      type_2: rp2040
      type_3: pro_micro
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2040_pro_micro_without_headers_17_78_mm_width_33_02_mm_height_sparkfun_dev_18288
part_number: dev_18288
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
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
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -1.5
      y_mm: -11.43
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -1.5
    y_mm: -11.43
  J2_2:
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
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: '2'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -0.5
      y_mm: -11.43
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -0.5
    y_mm: -11.43
  J2_3:
    adc_channel: null
    adc_unit: null
    aliases:
    - 16/SDA
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '27'
    connector: J2
    default_interface_roles:
    - interface: i2c
      signal: sda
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
    name: SDA
    net_name: 16/SDA
    number: '3'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 0.5
      y_mm: -11.43
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 0.5
    y_mm: -11.43
  J2_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - 17/SCL
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '28'
    connector: J2
    default_interface_roles:
    - interface: i2c
      signal: scl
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
    name: SCL
    net_name: 17/SCL
    number: '4'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 1.5
      y_mm: -11.43
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 1.5
    y_mm: -11.43
  J3_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - 9/RX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '12'
    connector: J3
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
    name: RX1
    net_name: 9/RX1
    number: '1'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -15.24
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -15.24
  J3_10:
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
    net_name: GND
    number: '10'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 7.62
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -7.62
    y_mm: 7.62
  J3_10B:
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
    net_name: GND
    number: 10B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 7.62
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -9.19
    y_mm: 7.62
  J3_11:
    adc_channel: null
    adc_unit: null
    aliases:
    - 1/RX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '3'
    connector: J3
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
    name: RX0
    net_name: 1/RX0
    number: '11'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 10.16
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 10.16
  J3_11B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 1/RX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '3'
    connector: J3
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
    name: RX0
    net_name: 1/RX0
    number: 11B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 10.16
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: 10.16
  J3_12:
    adc_channel: null
    adc_unit: null
    aliases:
    - 0/TX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '2'
    connector: J3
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
    name: TX0
    net_name: 0/TX0
    number: '12'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 12.7
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 12.7
  J3_12B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 0/TX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '2'
    connector: J3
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
    name: TX0
    net_name: 0/TX0
    number: 12B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 12.7
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: 12.7
  J3_1B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 9/RX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '12'
    connector: J3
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
    name: RX1
    net_name: 9/RX1
    number: 1B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -15.24
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -15.24
  J3_2:
    adc_channel: null
    adc_unit: null
    aliases:
    - 8/TX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '11'
    connector: J3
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
    name: TX1
    net_name: 8/TX1
    number: '2'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -12.7
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -12.7
  J3_2B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 8/TX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '11'
    connector: J3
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
    name: TX1
    net_name: 8/TX1
    number: 2B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -12.7
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -12.7
  J3_3:
    adc_channel: null
    adc_unit: null
    aliases:
    - '7'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: J3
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
    name: '7'
    net_name: '7'
    number: '3'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -10.16
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -10.16
  J3_3B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '7'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: J3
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
    name: '7'
    net_name: '7'
    number: 3B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -10.16
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -10.16
  J3_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - '6'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: J3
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
    name: '6'
    net_name: '6'
    number: '4'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -7.62
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -7.62
  J3_4B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '6'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: J3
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
    name: '6'
    net_name: '6'
    number: 4B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -7.62
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -7.62
  J3_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - '5'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: J3
    default_interface_roles: []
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
    name: '5'
    net_name: '5'
    number: '5'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -5.08
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -5.08
  J3_5B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '5'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: J3
    default_interface_roles: []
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
    name: '5'
    net_name: '5'
    number: 5B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -5.08
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -5.08
  J3_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - '4'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
    connector: J3
    default_interface_roles: []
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
    name: '4'
    net_name: '4'
    number: '6'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -2.54
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -2.54
  J3_6B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '4'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
    connector: J3
    default_interface_roles: []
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
    name: '4'
    net_name: '4'
    number: 6B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: -2.54
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: -2.54
  J3_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - '3'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: J3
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
    name: '3'
    net_name: '3'
    number: '7'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 0.0
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 0.0
  J3_7B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '3'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: J3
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
    name: '3'
    net_name: '3'
    number: 7B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 0.0
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: 0.0
  J3_8:
    adc_channel: null
    adc_unit: null
    aliases:
    - '2'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '4'
    connector: J3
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
    name: '2'
    net_name: '2'
    number: '8'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 2.54
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 2.54
  J3_8B:
    adc_channel: null
    adc_unit: null
    aliases:
    - '2'
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '4'
    connector: J3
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
    name: '2'
    net_name: '2'
    number: 8B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 2.54
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -9.19
    y_mm: 2.54
  J3_9:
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
    net_name: GND
    number: '9'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 5.08
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -7.62
    y_mm: 5.08
  J3_9B:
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
    net_name: GND
    number: 9B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: -9.19
      y_mm: 5.08
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -9.19
    y_mm: 5.08
  J4_1:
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
    - RAW
    gpio: null
    name: RAW
    net_name: RAW
    number: '1'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 12.7
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 7.62
    y_mm: 12.7
  J4_10:
    adc_channel: null
    adc_unit: null
    aliases:
    - 20/SPI_CIPO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '31'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: miso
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
    name: SPI_CIPO
    net_name: 20/SPI_CIPO
    number: '10'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -10.16
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -10.16
  J4_10B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 20/SPI_CIPO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '31'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: miso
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
    name: SPI_CIPO
    net_name: 20/SPI_CIPO
    number: 10B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -10.16
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -10.16
  J4_11:
    adc_channel: null
    adc_unit: null
    aliases:
    - 23/SPI_COPI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '35'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM3B
    - PIO
    - UART1_RTS
    - I2C1_SCL
    - SPI0_TX
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SPI_COPI
    net_name: 23/SPI_COPI
    number: '11'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -12.7
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -12.7
  J4_11B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 23/SPI_COPI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '35'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: mosi
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM3B
    - PIO
    - UART1_RTS
    - I2C1_SCL
    - SPI0_TX
    gpio: 23
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SPI_COPI
    net_name: 23/SPI_COPI
    number: 11B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -12.7
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -12.7
  J4_12:
    adc_channel: null
    adc_unit: null
    aliases:
    - 21/SPI_!CS!
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '32'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: ss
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
    name: SPI_!CS!
    net_name: 21/SPI_!CS!
    number: '12'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -15.24
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -15.24
  J4_12B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 21/SPI_!CS!
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '32'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: ss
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
    name: SPI_!CS!
    net_name: 21/SPI_!CS!
    number: 12B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -15.24
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -15.24
  J4_1B:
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
    - RAW
    gpio: null
    name: RAW
    net_name: RAW
    number: 1B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 12.7
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 9.19
    y_mm: 12.7
  J4_2:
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
    net_name: GND
    number: '2'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 10.16
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 7.62
    y_mm: 10.16
  J4_2B:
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
    net_name: GND
    number: 2B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 10.16
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 9.19
    y_mm: 10.16
  J4_3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: J4
    default_interface_roles: []
    direction: not_applicable
    functions:
    - '!RESET!'
    gpio: null
    name: '!RESET!'
    net_name: '!RESET!'
    number: '3'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 7.62
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 7.62
    y_mm: 7.62
  J4_3B:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: J4
    default_interface_roles: []
    direction: not_applicable
    functions:
    - '!RESET!'
    gpio: null
    name: '!RESET!'
    net_name: '!RESET!'
    number: 3B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 7.62
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 9.19
    y_mm: 7.62
  J4_4:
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
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: '4'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 5.08
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 5.08
  J4_4B:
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
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: 4B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 5.08
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 9.19
    y_mm: 5.08
  J4_5:
    adc_channel: 3
    adc_unit: 0
    aliases:
    - A3
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM6B
    - PIO
    - UART0_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 29
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3
    net_name: A3
    number: '5'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 2.54
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: 2.54
  J4_5B:
    adc_channel: 3
    adc_unit: 0
    aliases:
    - A3
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: J4
    default_interface_roles: []
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM6B
    - PIO
    - UART0_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 29
    input_only: false
    lab_analog_eligible: true
    logic_voltage_v: 3.3
    name: A3
    net_name: A3
    number: 5B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 2.54
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: 2.54
  J4_6:
    adc_channel: 2
    adc_unit: 0
    aliases:
    - A2
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: J4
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
    name: A2
    net_name: A2
    number: '6'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 0.0
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: 0.0
  J4_6B:
    adc_channel: 2
    adc_unit: 0
    aliases:
    - A2
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: J4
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
    name: A2
    net_name: A2
    number: 6B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: 0.0
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: 0.0
  J4_7:
    adc_channel: 1
    adc_unit: 0
    aliases:
    - A1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '39'
    connector: J4
    default_interface_roles: []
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
    name: A1
    net_name: A1
    number: '7'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -2.54
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -2.54
  J4_7B:
    adc_channel: 1
    adc_unit: 0
    aliases:
    - A1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '39'
    connector: J4
    default_interface_roles: []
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
    name: A1
    net_name: A1
    number: 7B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -2.54
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -2.54
  J4_8:
    adc_channel: 0
    adc_unit: 0
    aliases:
    - A0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '38'
    connector: J4
    default_interface_roles: []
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
    name: A0
    net_name: A0
    number: '8'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -5.08
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -5.08
  J4_8B:
    adc_channel: 0
    adc_unit: 0
    aliases:
    - A0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '38'
    connector: J4
    default_interface_roles: []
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
    name: A0
    net_name: A0
    number: 8B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -5.08
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -5.08
  J4_9:
    adc_channel: null
    adc_unit: null
    aliases:
    - 22/SPI_SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '34'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: sck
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
    name: SPI_SCK
    net_name: 22/SPI_SCK
    number: '9'
    physical_contacts:
    - drill_mm: 0.85
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -7.62
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -7.62
  J4_9B:
    adc_channel: null
    adc_unit: null
    aliases:
    - 22/SPI_SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '34'
    connector: J4
    default_interface_roles:
    - interface: spi
      signal: sck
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
    name: SPI_SCK
    net_name: 22/SPI_SCK
    number: 9B
    physical_contacts:
    - drill_mm: 1.7
      kind: pad
      side: both
      source_id: cad
      x_mm: 9.19
      y_mm: -7.62
    primary_drill_mm: 1.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 9.19
    y_mm: -7.62
  JP14_D+:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP14
    default_interface_roles: []
    direction: not_applicable
    functions:
    - RP_D+
    gpio: null
    name: RP_D+
    net_name: RP_D+
    number: D+
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 0.889
      y_mm: 14.859
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 0.889
    y_mm: 14.859
  JP14_D-:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP14
    default_interface_roles: []
    direction: not_applicable
    functions:
    - RP_D-
    gpio: null
    name: RP_D-
    net_name: RP_D-
    number: D-
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -0.889
      y_mm: 14.859
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -0.889
    y_mm: 14.859
  JP14_GND:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP14
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: GND
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 2.667
      y_mm: 14.859
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 2.667
    y_mm: 14.859
  JP14_VBUS:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP14
    default_interface_roles: []
    direction: not_applicable
    functions:
    - V_USB
    gpio: null
    name: V_USB
    net_name: V_USB
    number: VBUS
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -2.667
      y_mm: 14.859
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -2.667
    y_mm: 14.859
  TP1_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '24'
    connector: TP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDCK
    gpio: null
    name: SWDCK
    net_name: SWDCK
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.27
      y_mm: -10.16
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -1.27
    y_mm: -10.16
  TP2_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '25'
    connector: TP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDIO
    gpio: null
    name: SWDIO
    net_name: SWDIO
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.27
      y_mm: -10.16
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: 1.27
    y_mm: -10.16
  TP3_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - N$1
    gpio: null
    name: N$1
    net_name: N$1
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 7.62
      y_mm: 15.24
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 7.62
    y_mm: 15.24
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: cad
  local_file: reference/board.brd
  scope: Connector nets and pad centres, PCB outline and mounting holes
  sha256: e33679100b1a6a64c3360ce01fe8a3daa806951bc8a5e32529c87b9d51daee7c
  title: Manufacturer Eagle board
  url: https://raw.githubusercontent.com/sparkfun/SparkFun_Pro_Micro-RP2040/main/Hardware/SparkFun_ProMicro-RP2040.brd
- accessed: '2026-10-20'
  id: schematic
  local_file: reference/schematic.sch
  scope: Circuit and board net names
  sha256: c7b9d6064cf55b1693699b5aa6a4eb9515af8ba98d02f92dcc73b0305162b150
  title: Manufacturer Eagle schematic
  url: https://raw.githubusercontent.com/sparkfun/SparkFun_Pro_Micro-RP2040/main/Hardware/SparkFun_ProMicro-RP2040.sch
- accessed: '2026-10-20'
  id: product
  scope: Chip, flash capacity, product and assembly identification
  title: SparkFun Pro Micro RP2040
  url: https://www.sparkfun.com/sparkfun-pro-micro-rp2040.html
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_sparkfun_promicrorp2040.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 5e9bdb739f8802d398ffe415ffe8decd2ecd8038fe9b8aed9870a92862c987de
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/sparkfun_promicrorp2040/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 91da3674e52f111645a280f0a3ebfd9a4cf2580ab69837c72439305888d56c8e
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
  height: 33.02
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 17.78
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: sparkfun
taxonomy_14_capital: Sparkfun
taxonomy_14_first_letter: s
taxonomy_14_first_letter_upper: S
taxonomy_14_length_1: s
taxonomy_14_length_2: sp
taxonomy_14_length_3: spa
taxonomy_14_length_4: spar
taxonomy_14_length_5: spark
taxonomy_14_upper: SPARKFUN
taxonomy_14_upper_length_1: S
taxonomy_14_upper_length_2: SP
taxonomy_14_upper_length_3: SPA
taxonomy_14_upper_length_4: SPAR
taxonomy_14_upper_length_5: SPARK
taxonomy_15: dev_18288
taxonomy_15_capital: Dev 18288
taxonomy_15_first_letter: d
taxonomy_15_first_letter_upper: D
taxonomy_15_length_1: d
taxonomy_15_length_2: de
taxonomy_15_length_3: dev
taxonomy_15_length_4: dev_
taxonomy_15_length_5: dev_1
taxonomy_15_upper: DEV_18288
taxonomy_15_upper_length_1: D
taxonomy_15_upper_length_2: DE
taxonomy_15_upper_length_3: DEV
taxonomy_15_upper_length_4: DEV_
taxonomy_15_upper_length_5: DEV_1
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
taxonomy_4: rp2040
taxonomy_4_capital: Rp2040
taxonomy_4_first_letter: r
taxonomy_4_first_letter_upper: R
taxonomy_4_length_1: r
taxonomy_4_length_2: rp
taxonomy_4_length_3: rp2
taxonomy_4_length_4: rp20
taxonomy_4_length_5: rp204
taxonomy_4_upper: RP2040
taxonomy_4_upper_length_1: R
taxonomy_4_upper_length_2: RP
taxonomy_4_upper_length_3: RP2
taxonomy_4_upper_length_4: RP20
taxonomy_4_upper_length_5: RP204
taxonomy_5: pro_micro
taxonomy_5_capital: Pro Micro
taxonomy_5_first_letter: p
taxonomy_5_first_letter_upper: P
taxonomy_5_length_1: p
taxonomy_5_length_2: pr
taxonomy_5_length_3: pro
taxonomy_5_length_4: pro_
taxonomy_5_length_5: pro_m
taxonomy_5_upper: PRO_MICRO
taxonomy_5_upper_length_1: P
taxonomy_5_upper_length_2: PR
taxonomy_5_upper_length_3: PRO
taxonomy_5_upper_length_4: PRO_
taxonomy_5_upper_length_5: PRO_M
taxonomy_6: ''
taxonomy_7: without_headers
taxonomy_7_capital: Without Headers
taxonomy_7_first_letter: w
taxonomy_7_first_letter_upper: W
taxonomy_7_length_1: w
taxonomy_7_length_2: wi
taxonomy_7_length_3: wit
taxonomy_7_length_4: with
taxonomy_7_length_5: witho
taxonomy_7_upper: WITHOUT_HEADERS
taxonomy_7_upper_length_1: W
taxonomy_7_upper_length_2: WI
taxonomy_7_upper_length_3: WIT
taxonomy_7_upper_length_4: WITH
taxonomy_7_upper_length_5: WITHO
taxonomy_8: 17_78_mm_width_33_02_mm_height
taxonomy_8_capital: 17.78 mm Width 33 02 mm Height
taxonomy_8_first_letter: '1'
taxonomy_8_first_letter_upper: '1'
taxonomy_8_length_1: '1'
taxonomy_8_length_2: '17'
taxonomy_8_length_3: '17_'
taxonomy_8_length_4: '17_7'
taxonomy_8_length_5: '17_78'
taxonomy_8_upper: 17_78_MM_WIDTH_33_02_MM_HEIGHT
taxonomy_8_upper_length_1: '1'
taxonomy_8_upper_length_2: '17'
taxonomy_8_upper_length_3: '17_'
taxonomy_8_upper_length_4: '17_7'
taxonomy_8_upper_length_5: '17_78'
taxonomy_9: ''
type_1: microcontroller
type_2: rp2040
type_3: pro_micro
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
