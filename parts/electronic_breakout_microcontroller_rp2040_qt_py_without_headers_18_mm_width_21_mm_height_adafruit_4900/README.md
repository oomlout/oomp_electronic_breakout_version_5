<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18 Mm Width 21 Mm Height Adafruit 4900

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18 Mm Width 21 Mm Height Adafruit 4900. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900 |
| md5_6 | 177dea |
| md5_6_alpha | wzxm |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2040 |
| taxonomy_5 | qt_py |
| taxonomy_7 | without_headers |
| taxonomy_8 | 18_mm_width_21_mm_height |
| taxonomy_14 | adafruit |
| taxonomy_15 | 4900 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: without_headers
bip_39_2_word_array:
- blast
- urban
bip_39_2_word_no_space: blasturban
bip_39_2_word_space: blast urban
bip_39_2_word_underscore: blast_urban
bip_39_3_word_array:
- blast
- urban
- rescue
bip_39_3_word_no_space: blasturbanrescue
bip_39_3_word_space: blast urban rescue
bip_39_3_word_underscore: blast_urban_rescue
bip_39_full_array:
- blast
- urban
- rescue
- company
- benefit
- tobacco
- potato
- youth
- century
- food
- excite
- elegant
bip_39_full_no_space: blasturbanrescuecompanybenefittobaccopotatoyouthcenturyfoodexciteelegant
bip_39_full_space: blast urban rescue company benefit tobacco potato youth century
  food excite elegant
bip_39_full_underscore: blast_urban_rescue_company_benefit_tobacco_potato_youth_century_food_excite_elegant
breakout_description: 18_mm_width_21_mm_height
breakout_pcb_height: 20.701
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
  CONN1:
    cad_footprint: JST_SH4_SKINNY
    cad_reference: CONN1
    contact_count: 4
    source_id: cad
  JP1:
    cad_footprint: 1X07_CASTEL
    cad_reference: JP1
    contact_count: 14
    source_id: cad
  JP3:
    cad_footprint: 1X07_CASTEL
    cad_reference: JP3
    contact_count: 14
    source_id: cad
  TP3:
    cad_footprint: TESTPOINT_ROUND_1.5MM_NO
    cad_reference: TP3
    contact_count: 1
    source_id: cad
  TP4:
    cad_footprint: TESTPOINT_ROUND_1.5MM_NO
    cad_reference: TP4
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
      - JP1_6
      - JP1_6C
      sda:
      - JP1_5
      - JP1_5C
    protocol: i2c
    scl_gpio: 25
    sda_gpio: 24
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: adafruit_qtpy
    variant_scope: board_variant
  i2c_secondary:
    api: Wire1
    basis: framework_defaults
    framework: arduino-pico
    notes: []
    peripheral: i2c1
    pin_keys:
      scl:
      - CONN1_4
      sda:
      - CONN1_3
    protocol: i2c
    scl_gpio: 23
    sda_gpio: 22
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: adafruit_qtpy
    variant_scope: board_variant
  spi:
    api: SPI
    basis: framework_defaults
    framework: arduino-pico
    miso_gpio: 4
    mosi_gpio: 3
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: spi0
    pin_keys:
      miso:
      - JP3_3
      - JP3_3C
      mosi:
      - JP3_4
      - JP3_4C
      sck:
      - JP3_2
      - JP3_2C
      ss: []
    protocol: spi
    sck_gpio: 6
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: not_defined
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: null
    status: documented
    variant: adafruit_qtpy
    variant_scope: board_variant
  uart:
    api: Serial2
    basis: framework_defaults
    framework: arduino-pico
    notes:
    - On QT Py RP2040, labelled TX/RX use Serial2; Serial1 uses the A1/A0 pads.
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    peripheral: uart1
    pin_keys:
      rx:
      - JP3_1
      - JP3_1C
      tx:
      - JP1_7
      - JP1_7C
    protocol: uart
    rx_gpio: 5
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 20
    variant: adafruit_qtpy
    variant_scope: board_variant
  uart_secondary:
    api: Serial1
    basis: framework_defaults
    framework: arduino-pico
    notes:
    - On QT Py RP2040, labelled TX/RX use Serial2; Serial1 uses the A1/A0 pads.
    - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial depends
      on the core and USB build settings.
    peripheral: uart0
    pin_keys:
      rx:
      - JP1_1
      - JP1_1C
      tx:
      - JP1_2
      - JP1_2C
    protocol: uart
    rx_gpio: 29
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 28
    variant: adafruit_qtpy
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: 2d603004115bc01e3ed9b1af96256444388a7ae23e662e06fd53e67fe9b06648
dimensions_mm:
  assembled_height: null
  height: 20.701
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  width: 17.78
directory: parts/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  usb_connector: usb_c
form_factor: qt_py
gpio_summary:
  analog_candidates:
  - 26
  - 27
  - 28
  - 29
  automatic_firmware_enable: false
  exposed:
  - 3
  - 4
  - 5
  - 6
  - 20
  - 21
  - 22
  - 23
  - 24
  - 25
  - 26
  - 27
  - 28
  - 29
  general_io_candidates:
  - 3
  - 4
  - 5
  - 6
  - 20
  - 21
  - 22
  - 23
  - 24
  - 25
  - 26
  - 27
  - 28
  - 29
id: electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
id_no_class: electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
id_no_size: electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
id_no_type: electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2040_qt_py_18_mm_width_21_mm_height_14_pin_adafruit_4900
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
manufacturer: adafruit
md5: 177deadc974153c66a37fb256b593b23
md5_10: 177deadc97
md5_10_upper: 177DEADC97
md5_5: 177de
md5_5_upper: 177DE
md5_6: 177dea
md5_6_alpha: wzxm
md5_6_alpha_upper: WZXM
md5_6_upper: 177DEA
memory:
  external_flash_bytes: 8388608
mounting_coordinate_system:
  origin: pcb_bounding_box_centre
  units: mm
  view: top
  x_positive: right
  y_positive: up
mounting_geometry_ready: false
mounting_hole_candidates: []
mounting_hole_details: []
mounting_hole_radius_name: m2
mounting_hole_radius_names: []
mounting_hole_status: no_holes
mounting_holes: []
mounting_lift: 3
mounting_research:
  board_revision: Manufacturer EAGLE carrier file at Adafruit-QT-Py-RP2040-PCB commit
    619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced (board-file commit 2021-04-20; sole board-file
    commit in this repository)
  board_size:
  - 17.78
  - 20.701
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'EAGLE layer-20 outline bounds are native x=0..17.78 mm and y=0..20.701
    mm, yielding board_size=[17.78,20.701]. Native-to-canonical top-view transform
    is x_mm=x_native-8.89 and y_mm=y_native-10.3505 (no mirror, no rotation; quarter_turn=0),
    so +x is right and +y is up on the top view. Reviewed all 34 drill candidates:
    JP1 and JP3 drills belong to the castellated electrical-pad footprints; X2:hole:1/2
    are USB-C connector shell anchors and X2:M1..M4 are connector shell pads. None
    is a board mounting feature. No designated mounting holes selected; explicit empty
    extraction from the complete pinned carrier CAD.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: Official Adafruit product page identifies Product ID 4900 as
    Adafruit QT Py RP2040. The pinned manufacturer repository README describes the
    QT Py RP2040 PCB files and links product 4900; its exact board filename is Adafruit
    QT Py RP2040.brd. The archived EAGLE file SHA-256 matches the bytes at the pinned
    board-file URL.
  mounting_holes: []
  record_sha256: 1a3a399c0d553a7f2ec0f3406feac6e6d5618d4220183c38aa8ec2f8662264a0
  research_file: source_file/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 586259
    id: cad
    kind: manufacturer_cad
    local_file: reference/board.brd
    locator: Pinned manufacturer EAGLE carrier file at commit 619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced;
      complete board outline and all drills; inspect every JP1/JP3 castellated signal
      pad and X2 USB-C anchor feature
    registered_at: '2026-11-06T15:39:44+00:00'
    sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
    url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/Adafruit%20QT%20Py%20RP2040.brd
  - bytes: 116021
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/product_4900.html
    locator: Official Adafruit product page title and Product ID 4900
    registered_at: '2026-11-06T15:39:45+00:00'
    sha256: c80f41490443d5341b00e31105f237a0abf8b380211bd64235d9e2fb827cc212
    url: https://www.adafruit.com/product/4900
  - bytes: 6594
    id: repository
    kind: manufacturer_repository
    local_file: mounting_evidence/repository_readme.md
    locator: Pinned manufacturer repository README; identifies repo as QT Py RP2040
      PCB and links product 4900
    registered_at: '2026-11-06T15:39:45+00:00'
    sha256: 669997de48f1d3f074f8a4c6b03fed1b816880a496bceb42e267b485d9b492ff
    url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/README.md
  status: no_holes
name: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18 Mm Width
  21 Mm Height Adafruit 4900
name_no_class: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18
  Mm Width 21 Mm Height Adafruit 4900
name_no_size: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18
  Mm Width 21 Mm Height Adafruit 4900
name_no_type: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18
  Mm Width 21 Mm Height Adafruit 4900
name_proper: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers 18 Mm
  Width 21 Mm Height Adafruit 4900
name_readable: Adafruit QT Py RP2040
name_space: electronic breakout microcontroller rp2040 qt py without headers 18 mm
  width 21 mm height adafruit 4900
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 QT PY WITHOUT HEADERS 18 MM
  WIDTH 21 MM HEIGHT ADAFRUIT 4900
notes:
- Pin numbers and net names follow manufacturer CAD; firmware aliases such as D3 are
  not GPIO numbers. Connector pad coordinates are solder-pad centres, not mating-contact
  positions.
- Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
  Extra castellated Eagle pad numbers remain separate entries.
onboard_gpio_connections:
- gpio: 3
  net_name: MOSI
  source_id: cad
- gpio: 4
  net_name: MISO
  source_id: cad
- gpio: 5
  net_name: RX
  source_id: cad
- gpio: 6
  net_name: SCK
  source_id: cad
- gpio: 11
  net_name: NEO_PWR
  source_id: cad
- gpio: 12
  net_name: NEOPIX
  source_id: cad
- gpio: 20
  net_name: TX
  source_id: cad
- gpio: 21
  net_name: USBBOOT
  source_id: cad
- gpio: 22
  net_name: SDA1
  source_id: cad
- gpio: 23
  net_name: SCL1
  source_id: cad
- gpio: 24
  net_name: SDA
  source_id: cad
- gpio: 25
  net_name: SCL
  source_id: cad
- gpio: 26
  net_name: A3
  source_id: cad
- gpio: 27
  net_name: A2
  source_id: cad
- gpio: 28
  net_name: A1
  source_id: cad
- gpio: 29
  net_name: A0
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
      breakout_description: 18_mm_width_21_mm_height
      breakout_pcb_height: 20.701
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
        CONN1:
          cad_footprint: JST_SH4_SKINNY
          cad_reference: CONN1
          contact_count: 4
          source_id: cad
        JP1:
          cad_footprint: 1X07_CASTEL
          cad_reference: JP1
          contact_count: 14
          source_id: cad
        JP3:
          cad_footprint: 1X07_CASTEL
          cad_reference: JP3
          contact_count: 14
          source_id: cad
        TP3:
          cad_footprint: TESTPOINT_ROUND_1.5MM_NO
          cad_reference: TP3
          contact_count: 1
          source_id: cad
        TP4:
          cad_footprint: TESTPOINT_ROUND_1.5MM_NO
          cad_reference: TP4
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
            - JP1_6
            - JP1_6C
            sda:
            - JP1_5
            - JP1_5C
          protocol: i2c
          scl_gpio: 25
          sda_gpio: 24
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: adafruit_qtpy
          variant_scope: board_variant
        i2c_secondary:
          api: Wire1
          basis: framework_defaults
          framework: arduino-pico
          notes: []
          peripheral: i2c1
          pin_keys:
            scl:
            - CONN1_4
            sda:
            - CONN1_3
          protocol: i2c
          scl_gpio: 23
          sda_gpio: 22
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: adafruit_qtpy
          variant_scope: board_variant
        spi:
          api: SPI
          basis: framework_defaults
          framework: arduino-pico
          miso_gpio: 4
          mosi_gpio: 3
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: spi0
          pin_keys:
            miso:
            - JP3_3
            - JP3_3C
            mosi:
            - JP3_4
            - JP3_4C
            sck:
            - JP3_2
            - JP3_2C
            ss: []
          protocol: spi
          sck_gpio: 6
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: not_defined
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: null
          status: documented
          variant: adafruit_qtpy
          variant_scope: board_variant
        uart:
          api: Serial2
          basis: framework_defaults
          framework: arduino-pico
          notes:
          - On QT Py RP2040, labelled TX/RX use Serial2; Serial1 uses the A1/A0 pads.
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          peripheral: uart1
          pin_keys:
            rx:
            - JP3_1
            - JP3_1C
            tx:
            - JP1_7
            - JP1_7C
          protocol: uart
          rx_gpio: 5
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 20
          variant: adafruit_qtpy
          variant_scope: board_variant
        uart_secondary:
          api: Serial1
          basis: framework_defaults
          framework: arduino-pico
          notes:
          - On QT Py RP2040, labelled TX/RX use Serial2; Serial1 uses the A1/A0 pads.
          - UART GPIOs are distinct from USB CDC/USB Serial. The meaning of Serial
            depends on the core and USB build settings.
          peripheral: uart0
          pin_keys:
            rx:
            - JP1_1
            - JP1_1C
            tx:
            - JP1_2
            - JP1_2C
          protocol: uart
          rx_gpio: 29
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 28
          variant: adafruit_qtpy
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: 2d603004115bc01e3ed9b1af96256444388a7ae23e662e06fd53e67fe9b06648
      dimensions_mm:
        assembled_height: null
        height: 20.701
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        width: 17.78
      directory: parts\electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        usb_connector: usb_c
      form_factor: qt_py
      gpio_summary:
        analog_candidates:
        - 26
        - 27
        - 28
        - 29
        automatic_firmware_enable: false
        exposed:
        - 3
        - 4
        - 5
        - 6
        - 20
        - 21
        - 22
        - 23
        - 24
        - 25
        - 26
        - 27
        - 28
        - 29
        general_io_candidates:
        - 3
        - 4
        - 5
        - 6
        - 20
        - 21
        - 22
        - 23
        - 24
        - 25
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
      - electronic_breakout_microcontroller_rp2040_qt_py_18_mm_width_21_mm_height_14_pin_adafruit_4900
      manufacturer: adafruit
      memory:
        external_flash_bytes: 8388608
      mounting_coordinate_system:
        origin: pcb_bounding_box_centre
        units: mm
        view: top
        x_positive: right
        y_positive: up
      mounting_geometry_ready: false
      mounting_hole_candidates: []
      mounting_hole_details: []
      mounting_hole_radius_name: m2
      mounting_hole_radius_names: []
      mounting_hole_status: no_holes
      mounting_holes: []
      mounting_lift: 3
      mounting_research:
        board_revision: Manufacturer EAGLE carrier file at Adafruit-QT-Py-RP2040-PCB
          commit 619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced (board-file commit 2021-04-20;
          sole board-file commit in this repository)
        board_size:
        - 17.78
        - 20.701
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'EAGLE layer-20 outline bounds are native x=0..17.78 mm and y=0..20.701
          mm, yielding board_size=[17.78,20.701]. Native-to-canonical top-view transform
          is x_mm=x_native-8.89 and y_mm=y_native-10.3505 (no mirror, no rotation;
          quarter_turn=0), so +x is right and +y is up on the top view. Reviewed all
          34 drill candidates: JP1 and JP3 drills belong to the castellated electrical-pad
          footprints; X2:hole:1/2 are USB-C connector shell anchors and X2:M1..M4
          are connector shell pads. None is a board mounting feature. No designated
          mounting holes selected; explicit empty extraction from the complete pinned
          carrier CAD.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: Official Adafruit product page identifies Product ID 4900
          as Adafruit QT Py RP2040. The pinned manufacturer repository README describes
          the QT Py RP2040 PCB files and links product 4900; its exact board filename
          is Adafruit QT Py RP2040.brd. The archived EAGLE file SHA-256 matches the
          bytes at the pinned board-file URL.
        mounting_holes: []
        record_sha256: 1a3a399c0d553a7f2ec0f3406feac6e6d5618d4220183c38aa8ec2f8662264a0
        research_file: source_file/electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 586259
          id: cad
          kind: manufacturer_cad
          local_file: reference/board.brd
          locator: Pinned manufacturer EAGLE carrier file at commit 619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced;
            complete board outline and all drills; inspect every JP1/JP3 castellated
            signal pad and X2 USB-C anchor feature
          registered_at: '2026-11-06T15:39:44+00:00'
          sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
          url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/Adafruit%20QT%20Py%20RP2040.brd
        - bytes: 116021
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/product_4900.html
          locator: Official Adafruit product page title and Product ID 4900
          registered_at: '2026-11-06T15:39:45+00:00'
          sha256: c80f41490443d5341b00e31105f237a0abf8b380211bd64235d9e2fb827cc212
          url: https://www.adafruit.com/product/4900
        - bytes: 6594
          id: repository
          kind: manufacturer_repository
          local_file: mounting_evidence/repository_readme.md
          locator: Pinned manufacturer repository README; identifies repo as QT Py
            RP2040 PCB and links product 4900
          registered_at: '2026-11-06T15:39:45+00:00'
          sha256: 669997de48f1d3f074f8a4c6b03fed1b816880a496bceb42e267b485d9b492ff
          url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/README.md
        status: no_holes
      name: electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
      name_proper: Electronic Breakout Microcontroller Rp2040 Qt Py Without Headers
        18 Mm Width 21 Mm Height Adafruit 4900
      name_readable: Adafruit QT Py RP2040
      name_space: electronic breakout microcontroller rp2040 qt py without headers
        18 mm width 21 mm height adafruit 4900
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 QT PY WITHOUT HEADERS
        18 MM WIDTH 21 MM HEIGHT ADAFRUIT 4900
      notes:
      - Pin numbers and net names follow manufacturer CAD; firmware aliases such as
        D3 are not GPIO numbers. Connector pad coordinates are solder-pad centres,
        not mating-contact positions.
      - Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
        Extra castellated Eagle pad numbers remain separate entries.
      onboard_gpio_connections:
      - gpio: 3
        net_name: MOSI
        source_id: cad
      - gpio: 4
        net_name: MISO
        source_id: cad
      - gpio: 5
        net_name: RX
        source_id: cad
      - gpio: 6
        net_name: SCK
        source_id: cad
      - gpio: 11
        net_name: NEO_PWR
        source_id: cad
      - gpio: 12
        net_name: NEOPIX
        source_id: cad
      - gpio: 20
        net_name: TX
        source_id: cad
      - gpio: 21
        net_name: USBBOOT
        source_id: cad
      - gpio: 22
        net_name: SDA1
        source_id: cad
      - gpio: 23
        net_name: SCL1
        source_id: cad
      - gpio: 24
        net_name: SDA
        source_id: cad
      - gpio: 25
        net_name: SCL
        source_id: cad
      - gpio: 26
        net_name: A3
        source_id: cad
      - gpio: 27
        net_name: A2
        source_id: cad
      - gpio: 28
        net_name: A1
        source_id: cad
      - gpio: 29
        net_name: A0
        source_id: cad
      oobb_details: []
      part_number: '4900'
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
      pinout_status: documented_contact_inventory
      pins:
        CONN1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CONN1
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
            x_mm: -3.3796
            y_mm: -5.4489
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -3.3796
          y_mm: -5.4489
        CONN1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CONN1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +3V3
          gpio: null
          name: +3V3
          net_name: +3V3
          number: '2'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -2.3796
            y_mm: -5.4489
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -2.3796
          y_mm: -5.4489
        CONN1_3:
          adc_channel: null
          adc_unit: null
          aliases:
          - SDA1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '34'
          connector: CONN1
          default_interface_roles:
          - interface: i2c_secondary
            signal: sda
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
          name: SDA1
          net_name: SDA1
          number: '3'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -1.3796
            y_mm: -5.4489
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -1.3796
          y_mm: -5.4489
        CONN1_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - SCL1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '35'
          connector: CONN1
          default_interface_roles:
          - interface: i2c_secondary
            signal: scl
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
          name: SCL1
          net_name: SCL1
          number: '4'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -0.3796
            y_mm: -5.4489
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -0.3796
          y_mm: -5.4489
        JP1_1:
          adc_channel: 3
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
          chip_pin_number: '41'
          connector: JP1
          default_interface_roles:
          - interface: uart_secondary
            signal: rx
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
          name: A0
          net_name: A0
          number: '1'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 7.62
        JP1_1C:
          adc_channel: 3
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
          chip_pin_number: '41'
          connector: JP1
          default_interface_roles:
          - interface: uart_secondary
            signal: rx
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
          name: A0
          net_name: A0
          number: 1C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 7.62
        JP1_2:
          adc_channel: 2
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
          chip_pin_number: '40'
          connector: JP1
          default_interface_roles:
          - interface: uart_secondary
            signal: tx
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
          name: A1
          net_name: A1
          number: '2'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 5.08
        JP1_2C:
          adc_channel: 2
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
          chip_pin_number: '40'
          connector: JP1
          default_interface_roles:
          - interface: uart_secondary
            signal: tx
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
          name: A1
          net_name: A1
          number: 2C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 5.08
        JP1_3:
          adc_channel: 1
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
          chip_pin_number: '39'
          connector: JP1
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
          name: A2
          net_name: A2
          number: '3'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 2.54
        JP1_3C:
          adc_channel: 1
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
          chip_pin_number: '39'
          connector: JP1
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
          name: A2
          net_name: A2
          number: 3C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 2.54
        JP1_4:
          adc_channel: 0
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
          chip_pin_number: '38'
          connector: JP1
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
          name: A3
          net_name: A3
          number: '4'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 0.0
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 0.0
        JP1_4C:
          adc_channel: 0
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
          chip_pin_number: '38'
          connector: JP1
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
          name: A3
          net_name: A3
          number: 4C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 0.0
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 0.0
        JP1_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - SDA
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '36'
          connector: JP1
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4A
          - PIO
          - UART1_TX
          - I2C0_SDA
          - SPI1_RX
          gpio: 24
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          net_name: SDA
          number: '5'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -2.54
        JP1_5C:
          adc_channel: null
          adc_unit: null
          aliases:
          - SDA
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '36'
          connector: JP1
          default_interface_roles:
          - interface: i2c
            signal: sda
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4A
          - PIO
          - UART1_TX
          - I2C0_SDA
          - SPI1_RX
          gpio: 24
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SDA
          net_name: SDA
          number: 5C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -2.54
        JP1_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - SCL
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '37'
          connector: JP1
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4B
          - PIO
          - UART1_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 25
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          net_name: SCL
          number: '6'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -5.08
        JP1_6C:
          adc_channel: null
          adc_unit: null
          aliases:
          - SCL
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '37'
          connector: JP1
          default_interface_roles:
          - interface: i2c
            signal: scl
          direction: bidirectional
          function_mapping_source_id: chip_datasheet
          functions:
          - PWM4B
          - PIO
          - UART1_RX
          - I2C0_SCL
          - SPI1_CSn
          gpio: 25
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCL
          net_name: SCL
          number: 6C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -5.08
        JP1_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - TX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '31'
          connector: JP1
          default_interface_roles:
          - interface: uart
            signal: tx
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
          name: TX
          net_name: TX
          number: '7'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -7.62
        JP1_7C:
          adc_channel: null
          adc_unit: null
          aliases:
          - TX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '31'
          connector: JP1
          default_interface_roles:
          - interface: uart
            signal: tx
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
          name: TX
          net_name: TX
          number: 7C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -7.62
        JP3_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - RX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: JP3
          default_interface_roles:
          - interface: uart
            signal: rx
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
          name: RX
          net_name: RX
          number: '1'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -7.62
        JP3_1C:
          adc_channel: null
          adc_unit: null
          aliases:
          - RX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: JP3
          default_interface_roles:
          - interface: uart
            signal: rx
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
          name: RX
          net_name: RX
          number: 1C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -7.62
        JP3_2:
          adc_channel: null
          adc_unit: null
          aliases:
          - SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: JP3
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
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
          net_name: SCK
          number: '2'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -5.08
        JP3_2C:
          adc_channel: null
          adc_unit: null
          aliases:
          - SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: JP3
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
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: SCK
          net_name: SCK
          number: 2C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -5.08
        JP3_3:
          adc_channel: null
          adc_unit: null
          aliases:
          - MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
          connector: JP3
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
          gpio: 4
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          net_name: MISO
          number: '3'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -2.54
        JP3_3C:
          adc_channel: null
          adc_unit: null
          aliases:
          - MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
          connector: JP3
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
          gpio: 4
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          net_name: MISO
          number: 3C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -2.54
        JP3_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: JP3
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
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
          net_name: MOSI
          number: '4'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 0.0
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: 0.0
        JP3_4C:
          adc_channel: null
          adc_unit: null
          aliases:
          - MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: JP3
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
          gpio: 3
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MOSI
          net_name: MOSI
          number: 4C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 0.0
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: 0.0
        JP3_5:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +3V3
          gpio: null
          name: +3V3
          net_name: +3V3
          number: '5'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 2.54
        JP3_5C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +3V3
          gpio: null
          name: +3V3
          net_name: +3V3
          number: 5C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 2.54
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 2.54
        JP3_6:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '6'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 7.62
          y_mm: 5.08
        JP3_6C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: 6C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 5.08
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: 5.08
        JP3_7:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +5V
          gpio: null
          name: +5V
          net_name: +5V
          number: '7'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 7.62
        JP3_7C:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: JP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +5V
          gpio: null
          name: +5V
          net_name: +5V
          number: 7C
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 7.62
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 7.62
        TP3_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: TP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - '!RESET'
          gpio: null
          name: '!RESET'
          net_name: '!RESET'
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 6.4516
            y_mm: -9.3345
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 6.4516
          y_mm: -9.3345
        TP4_P$1:
          adc_channel: null
          adc_unit: null
          aliases:
          - USBBOOT
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '32'
          connector: TP4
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
          name: USBBOOT
          net_name: USBBOOT
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -5.5499
            y_mm: 6.9596
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -5.5499
          y_mm: 6.9596
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: cad
        local_file: reference/board.brd
        scope: Connector nets and pad centres, PCB outline and mounting holes
        sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
        title: Manufacturer Eagle board
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/main/Adafruit%20QT%20Py%20RP2040.brd
      - accessed: '2026-10-20'
        id: schematic
        local_file: reference/schematic.sch
        scope: Circuit and board net names
        sha256: 85226a2d6b08f1f248f57eb88d787cd565669ec78663fe7864383646ff750ccf
        title: Manufacturer Eagle schematic
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/main/Adafruit%20QT%20Py%20RP2040.sch
      - accessed: '2026-10-20'
        id: product
        scope: Chip, flash capacity, product and assembly identification
        title: Adafruit QT Py RP2040
        url: https://www.adafruit.com/product/4900
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_adafruit_qtpy.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 2dbfd200415c880df63788e1e6f8408b1dd9f2bb744642d39332990bace77071
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/adafruit_qtpy/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: bfb6c4b7add6c2cb5df9b461496113bec7077001d3583e1798a551c28aa47173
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
      - bytes: 586259
        id: mounting_cad
        kind: manufacturer_cad
        local_file: reference/board.brd
        locator: Pinned manufacturer EAGLE carrier file at commit 619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced;
          complete board outline and all drills; inspect every JP1/JP3 castellated
          signal pad and X2 USB-C anchor feature
        registered_at: '2026-11-06T15:39:44+00:00'
        sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/Adafruit%20QT%20Py%20RP2040.brd
      - bytes: 116021
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/product_4900.html
        locator: Official Adafruit product page title and Product ID 4900
        registered_at: '2026-11-06T15:39:45+00:00'
        sha256: c80f41490443d5341b00e31105f237a0abf8b380211bd64235d9e2fb827cc212
        url: https://www.adafruit.com/product/4900
      - bytes: 6594
        id: mounting_repository
        kind: manufacturer_repository
        local_file: mounting_evidence/repository_readme.md
        locator: Pinned manufacturer repository README; identifies repo as QT Py RP2040
          PCB and links product 4900
        registered_at: '2026-11-06T15:39:45+00:00'
        sha256: 669997de48f1d3f074f8a4c6b03fed1b816880a496bceb42e267b485d9b492ff
        url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/README.md
      svg_details:
        height: 20.701
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.78
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: adafruit
      taxonomy_15: '4900'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2040
      taxonomy_5: qt_py
      taxonomy_6: ''
      taxonomy_7: without_headers
      taxonomy_8: 18_mm_width_21_mm_height
      taxonomy_9: ''
      type_1: microcontroller
      type_2: rp2040
      type_3: qt_py
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2040_qt_py_without_headers_18_mm_width_21_mm_height_adafruit_4900
part_number: '4900'
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
pinout_status: documented_contact_inventory
pins:
  CONN1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CONN1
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
      x_mm: -3.3796
      y_mm: -5.4489
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -3.3796
    y_mm: -5.4489
  CONN1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CONN1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +3V3
    gpio: null
    name: +3V3
    net_name: +3V3
    number: '2'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -2.3796
      y_mm: -5.4489
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -2.3796
    y_mm: -5.4489
  CONN1_3:
    adc_channel: null
    adc_unit: null
    aliases:
    - SDA1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '34'
    connector: CONN1
    default_interface_roles:
    - interface: i2c_secondary
      signal: sda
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
    name: SDA1
    net_name: SDA1
    number: '3'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -1.3796
      y_mm: -5.4489
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -1.3796
    y_mm: -5.4489
  CONN1_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - SCL1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '35'
    connector: CONN1
    default_interface_roles:
    - interface: i2c_secondary
      signal: scl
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
    name: SCL1
    net_name: SCL1
    number: '4'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -0.3796
      y_mm: -5.4489
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -0.3796
    y_mm: -5.4489
  JP1_1:
    adc_channel: 3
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
    chip_pin_number: '41'
    connector: JP1
    default_interface_roles:
    - interface: uart_secondary
      signal: rx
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
    name: A0
    net_name: A0
    number: '1'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 7.62
  JP1_1C:
    adc_channel: 3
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
    chip_pin_number: '41'
    connector: JP1
    default_interface_roles:
    - interface: uart_secondary
      signal: rx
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
    name: A0
    net_name: A0
    number: 1C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 7.62
  JP1_2:
    adc_channel: 2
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
    chip_pin_number: '40'
    connector: JP1
    default_interface_roles:
    - interface: uart_secondary
      signal: tx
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
    name: A1
    net_name: A1
    number: '2'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 5.08
  JP1_2C:
    adc_channel: 2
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
    chip_pin_number: '40'
    connector: JP1
    default_interface_roles:
    - interface: uart_secondary
      signal: tx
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
    name: A1
    net_name: A1
    number: 2C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 5.08
  JP1_3:
    adc_channel: 1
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
    chip_pin_number: '39'
    connector: JP1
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
    name: A2
    net_name: A2
    number: '3'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 2.54
  JP1_3C:
    adc_channel: 1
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
    chip_pin_number: '39'
    connector: JP1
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
    name: A2
    net_name: A2
    number: 3C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 2.54
  JP1_4:
    adc_channel: 0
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
    chip_pin_number: '38'
    connector: JP1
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
    name: A3
    net_name: A3
    number: '4'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 0.0
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 0.0
  JP1_4C:
    adc_channel: 0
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
    chip_pin_number: '38'
    connector: JP1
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
    name: A3
    net_name: A3
    number: 4C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 0.0
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 0.0
  JP1_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - SDA
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '36'
    connector: JP1
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4A
    - PIO
    - UART1_TX
    - I2C0_SDA
    - SPI1_RX
    gpio: 24
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    net_name: SDA
    number: '5'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -2.54
  JP1_5C:
    adc_channel: null
    adc_unit: null
    aliases:
    - SDA
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '36'
    connector: JP1
    default_interface_roles:
    - interface: i2c
      signal: sda
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4A
    - PIO
    - UART1_TX
    - I2C0_SDA
    - SPI1_RX
    gpio: 24
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SDA
    net_name: SDA
    number: 5C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -2.54
  JP1_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - SCL
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '37'
    connector: JP1
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4B
    - PIO
    - UART1_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 25
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    net_name: SCL
    number: '6'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -5.08
  JP1_6C:
    adc_channel: null
    adc_unit: null
    aliases:
    - SCL
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '37'
    connector: JP1
    default_interface_roles:
    - interface: i2c
      signal: scl
    direction: bidirectional
    function_mapping_source_id: chip_datasheet
    functions:
    - PWM4B
    - PIO
    - UART1_RX
    - I2C0_SCL
    - SPI1_CSn
    gpio: 25
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCL
    net_name: SCL
    number: 6C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -5.08
  JP1_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - TX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '31'
    connector: JP1
    default_interface_roles:
    - interface: uart
      signal: tx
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
    name: TX
    net_name: TX
    number: '7'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -7.62
  JP1_7C:
    adc_channel: null
    adc_unit: null
    aliases:
    - TX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '31'
    connector: JP1
    default_interface_roles:
    - interface: uart
      signal: tx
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
    name: TX
    net_name: TX
    number: 7C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -7.62
  JP3_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - RX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: JP3
    default_interface_roles:
    - interface: uart
      signal: rx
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
    name: RX
    net_name: RX
    number: '1'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -7.62
  JP3_1C:
    adc_channel: null
    adc_unit: null
    aliases:
    - RX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: JP3
    default_interface_roles:
    - interface: uart
      signal: rx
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
    name: RX
    net_name: RX
    number: 1C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -7.62
  JP3_2:
    adc_channel: null
    adc_unit: null
    aliases:
    - SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: JP3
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
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
    net_name: SCK
    number: '2'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -5.08
  JP3_2C:
    adc_channel: null
    adc_unit: null
    aliases:
    - SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: JP3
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
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: SCK
    net_name: SCK
    number: 2C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -5.08
  JP3_3:
    adc_channel: null
    adc_unit: null
    aliases:
    - MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
    connector: JP3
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
    gpio: 4
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    net_name: MISO
    number: '3'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -2.54
  JP3_3C:
    adc_channel: null
    adc_unit: null
    aliases:
    - MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
    connector: JP3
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
    gpio: 4
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    net_name: MISO
    number: 3C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -2.54
  JP3_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: JP3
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
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
    net_name: MOSI
    number: '4'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 0.0
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: 0.0
  JP3_4C:
    adc_channel: null
    adc_unit: null
    aliases:
    - MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: JP3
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
    gpio: 3
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MOSI
    net_name: MOSI
    number: 4C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 0.0
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: 0.0
  JP3_5:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +3V3
    gpio: null
    name: +3V3
    net_name: +3V3
    number: '5'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 2.54
  JP3_5C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +3V3
    gpio: null
    name: +3V3
    net_name: +3V3
    number: 5C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 2.54
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 2.54
  JP3_6:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '6'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 7.62
    y_mm: 5.08
  JP3_6C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: 6C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 5.08
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: 5.08
  JP3_7:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +5V
    gpio: null
    name: +5V
    net_name: +5V
    number: '7'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 7.62
  JP3_7C:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: JP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +5V
    gpio: null
    name: +5V
    net_name: +5V
    number: 7C
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 7.62
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 7.62
  TP3_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: TP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - '!RESET'
    gpio: null
    name: '!RESET'
    net_name: '!RESET'
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 6.4516
      y_mm: -9.3345
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 6.4516
    y_mm: -9.3345
  TP4_P$1:
    adc_channel: null
    adc_unit: null
    aliases:
    - USBBOOT
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '32'
    connector: TP4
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
    name: USBBOOT
    net_name: USBBOOT
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -5.5499
      y_mm: 6.9596
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -5.5499
    y_mm: 6.9596
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: cad
  local_file: reference/board.brd
  scope: Connector nets and pad centres, PCB outline and mounting holes
  sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
  title: Manufacturer Eagle board
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/main/Adafruit%20QT%20Py%20RP2040.brd
- accessed: '2026-10-20'
  id: schematic
  local_file: reference/schematic.sch
  scope: Circuit and board net names
  sha256: 85226a2d6b08f1f248f57eb88d787cd565669ec78663fe7864383646ff750ccf
  title: Manufacturer Eagle schematic
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/main/Adafruit%20QT%20Py%20RP2040.sch
- accessed: '2026-10-20'
  id: product
  scope: Chip, flash capacity, product and assembly identification
  title: Adafruit QT Py RP2040
  url: https://www.adafruit.com/product/4900
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_adafruit_qtpy.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 2dbfd200415c880df63788e1e6f8408b1dd9f2bb744642d39332990bace77071
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/adafruit_qtpy/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: bfb6c4b7add6c2cb5df9b461496113bec7077001d3583e1798a551c28aa47173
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
- bytes: 586259
  id: mounting_cad
  kind: manufacturer_cad
  local_file: reference/board.brd
  locator: Pinned manufacturer EAGLE carrier file at commit 619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced;
    complete board outline and all drills; inspect every JP1/JP3 castellated signal
    pad and X2 USB-C anchor feature
  registered_at: '2026-11-06T15:39:44+00:00'
  sha256: 37043a6cc669c9ba29413a4c00e33724d1de67b6b3cc9f2759a8b3d5101437e2
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/Adafruit%20QT%20Py%20RP2040.brd
- bytes: 116021
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/product_4900.html
  locator: Official Adafruit product page title and Product ID 4900
  registered_at: '2026-11-06T15:39:45+00:00'
  sha256: c80f41490443d5341b00e31105f237a0abf8b380211bd64235d9e2fb827cc212
  url: https://www.adafruit.com/product/4900
- bytes: 6594
  id: mounting_repository
  kind: manufacturer_repository
  local_file: mounting_evidence/repository_readme.md
  locator: Pinned manufacturer repository README; identifies repo as QT Py RP2040
    PCB and links product 4900
  registered_at: '2026-11-06T15:39:45+00:00'
  sha256: 669997de48f1d3f074f8a4c6b03fed1b816880a496bceb42e267b485d9b492ff
  url: https://raw.githubusercontent.com/adafruit/Adafruit-QT-Py-RP2040-PCB/619b543b7f2c7f0dbd7fd5cbe14f768b8b75cced/README.md
svg_details:
  height: 20.701
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 17.78
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: adafruit
taxonomy_14_capital: Adafruit
taxonomy_14_first_letter: a
taxonomy_14_first_letter_upper: A
taxonomy_14_length_1: a
taxonomy_14_length_2: ad
taxonomy_14_length_3: ada
taxonomy_14_length_4: adaf
taxonomy_14_length_5: adafr
taxonomy_14_upper: ADAFRUIT
taxonomy_14_upper_length_1: A
taxonomy_14_upper_length_2: AD
taxonomy_14_upper_length_3: ADA
taxonomy_14_upper_length_4: ADAF
taxonomy_14_upper_length_5: ADAFR
taxonomy_15: '4900'
taxonomy_15_capital: '4900'
taxonomy_15_first_letter: '4'
taxonomy_15_first_letter_upper: '4'
taxonomy_15_length_1: '4'
taxonomy_15_length_2: '49'
taxonomy_15_length_3: '490'
taxonomy_15_length_4: '4900'
taxonomy_15_length_5: '4900'
taxonomy_15_upper: '4900'
taxonomy_15_upper_length_1: '4'
taxonomy_15_upper_length_2: '49'
taxonomy_15_upper_length_3: '490'
taxonomy_15_upper_length_4: '4900'
taxonomy_15_upper_length_5: '4900'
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
taxonomy_5: qt_py
taxonomy_5_capital: Qt Py
taxonomy_5_first_letter: q
taxonomy_5_first_letter_upper: Q
taxonomy_5_length_1: q
taxonomy_5_length_2: qt
taxonomy_5_length_3: qt_
taxonomy_5_length_4: qt_p
taxonomy_5_length_5: qt_py
taxonomy_5_upper: QT_PY
taxonomy_5_upper_length_1: Q
taxonomy_5_upper_length_2: QT
taxonomy_5_upper_length_3: QT_
taxonomy_5_upper_length_4: QT_P
taxonomy_5_upper_length_5: QT_PY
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
taxonomy_8: 18_mm_width_21_mm_height
taxonomy_8_capital: 18 mm Width 21 mm Height
taxonomy_8_first_letter: '1'
taxonomy_8_first_letter_upper: '1'
taxonomy_8_length_1: '1'
taxonomy_8_length_2: '18'
taxonomy_8_length_3: '18_'
taxonomy_8_length_4: 18_m
taxonomy_8_length_5: 18_mm
taxonomy_8_upper: 18_MM_WIDTH_21_MM_HEIGHT
taxonomy_8_upper_length_1: '1'
taxonomy_8_upper_length_2: '18'
taxonomy_8_upper_length_3: '18_'
taxonomy_8_upper_length_4: 18_M
taxonomy_8_upper_length_5: 18_MM
taxonomy_9: ''
type_1: microcontroller
type_2: rp2040
type_3: qt_py
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
