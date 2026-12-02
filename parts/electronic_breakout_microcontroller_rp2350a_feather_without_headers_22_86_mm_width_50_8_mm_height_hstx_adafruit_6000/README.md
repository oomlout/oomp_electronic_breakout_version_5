<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2350A Feather Without Headers 22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2350A Feather Without Headers 22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000 |
| md5_6 | 0652ce |
| md5_6_alpha | 8vri |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2350a |
| taxonomy_5 | feather |
| taxonomy_7 | without_headers |
| taxonomy_8 | 22_86_mm_width_50_8_mm_height |
| taxonomy_9 | hstx |
| taxonomy_14 | adafruit |
| taxonomy_15 | 6000 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: without_headers
bip_39_2_word_array:
- alien
- nose
bip_39_2_word_no_space: aliennose
bip_39_2_word_space: alien nose
bip_39_2_word_underscore: alien_nose
bip_39_3_word_array:
- alien
- nose
- physical
bip_39_3_word_no_space: aliennosephysical
bip_39_3_word_space: alien nose physical
bip_39_3_word_underscore: alien_nose_physical
bip_39_full_array:
- alien
- nose
- physical
- tail
- drastic
- reject
- push
- web
- rookie
- anger
- myth
- dress
bip_39_full_no_space: aliennosephysicaltaildrasticrejectpushwebrookieangermythdress
bip_39_full_space: alien nose physical tail drastic reject push web rookie anger myth
  dress
bip_39_full_underscore: alien_nose_physical_tail_drastic_reject_push_web_rookie_anger_myth_dress
breakout_description: 22_86_mm_width_50_8_mm_height
breakout_pcb_height: 50.8
breakout_pcb_width: 22.86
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
  CN2:
    cad_footprint: FPC_22PIN
    cad_reference: CN2
    contact_count: 22
    source_id: cad
  CONN1:
    cad_footprint: JST_SH4_RA
    cad_reference: CONN1
    contact_count: 4
    source_id: cad
  DEBUG:
    cad_footprint: JST_SH3_RA
    cad_reference: DEBUG
    contact_count: 3
    source_id: cad
  JP1:
    cad_footprint: 1X16_ROUND
    cad_reference: JP1
    contact_count: 16
    source_id: cad
  JP3:
    cad_footprint: 1X12_ROUND
    cad_reference: JP3
    contact_count: 12
    source_id: cad
  SWC:
    cad_footprint: TESTPOINT_ROUND_1MM
    cad_reference: SWC
    contact_count: 1
    source_id: cad
  SWD:
    cad_footprint: TESTPOINT_ROUND_1MM
    cad_reference: SWD
    contact_count: 1
    source_id: cad
  TP3:
    cad_footprint: TESTPOINT_ROUND_1.5MM_NO
    cad_reference: TP3
    contact_count: 1
    source_id: cad
  X1:
    cad_footprint: JSTPH2_BATT
    cad_reference: X1
    contact_count: 2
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
    peripheral: i2c1
    pin_keys:
      scl:
      - JP3_11
      - CN2_3
      - CONN1_4
      sda:
      - JP3_12
      - CN2_2
      - CONN1_3
    protocol: i2c
    scl_gpio: 3
    sda_gpio: 2
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: adafruit_feather_rp2350_hstx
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
      - JP1_4
      mosi:
      - JP1_5
      sck:
      - JP1_6
      ss: []
    protocol: spi
    sck_gpio: 22
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: not_in_pinout
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 21
    status: documented
    variant: adafruit_feather_rp2350_hstx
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
      - JP1_3
      tx:
      - JP1_2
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
    variant: adafruit_feather_rp2350_hstx
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: d7a1eff2e21e92a9bbf9f7bf51df17492414c075f3660bc4913af7c31ef557e0
dimensions_mm:
  assembled_height: null
  height: 50.8
  pcb_thickness: null
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  width: 22.86
directory: parts/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  usb_connector: usb_c
form_factor: feather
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
  - 22
  - 23
  - 24
  - 25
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
  - 22
  - 23
  - 24
  - 25
  - 26
  - 27
  - 28
  - 29
id: electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
id_no_class: electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
id_no_size: electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
id_no_type: electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2350a_feather_22_86_mm_width_50_8_mm_height_28_pin_hstx_adafruit_6000
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
manufacturer: adafruit
md5: 0652ce8feea42569ebafc6bbc1164a21
md5_10: 0652ce8fee
md5_10_upper: 0652CE8FEE
md5_5: 0652c
md5_5_upper: 0652C
md5_6: 0652ce
md5_6_alpha: 8vri
md5_6_alpha_upper: 8VRI
md5_6_upper: 0652CE
memory:
  external_flash_bytes: 8388608
  psram_bytes: 0
mounting_coordinate_system:
  origin: pcb_bounding_box_centre
  units: mm
  view: top
  x_positive: right
  y_positive: up
mounting_geometry_ready: true
mounting_hole_candidates: []
mounting_hole_details:
- diameter_mm: 2.54
  id: plain:1
  package: plain
  plated: false
  source_id: mounting_cad
  x_mm: 8.89
  y_mm: -22.86
- diameter_mm: 2.54
  id: plain:2
  package: plain
  plated: false
  source_id: mounting_cad
  x_mm: -8.89
  y_mm: -22.86
- diameter_mm: 2.5
  id: U$31:pad:P$1
  package: MOUNTINGHOLE_2.5_PLATED
  plated: true
  source_id: mounting_cad
  x_mm: 8.89
  y_mm: 22.86
- diameter_mm: 2.5
  id: U$32:pad:P$1
  package: MOUNTINGHOLE_2.5_PLATED
  plated: true
  source_id: mounting_cad
  x_mm: -8.89
  y_mm: 22.86
mounting_hole_radius_name: m2
mounting_hole_radius_names:
- m2
- m2
- m2
- m2
mounting_hole_status: verified
mounting_holes:
- - 8.89
  - -22.86
- - -8.89
  - -22.86
- - 8.89
  - 22.86
- - -8.89
  - 22.86
mounting_lift: 3
mounting_research:
  board_revision: Adafruit Feather RP2350 HSTX carrier design in the official Adafruit-Feather-RP2350-PCB
    repository at pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41 (2025-09-24).
    The official product page identifies this as product 6000 and lists four mounting
    holes.
  board_size:
  - 22.86
  - 50.8
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'EAGLE layer-20 bounds; explicit package/plain drills; centred then
    rotated clockwise 90 degrees to place USB at positive Y. Native EAGLE bounds are
    50.8 x 22.86 mm with centre (25.4, 11.43). For each native point (X,Y), first
    centre it, then apply quarter-turn 3: x = Y - 11.43 and y = -(X - 25.4). The resulting
    canonical outline is 22.86 x 50.8 mm. Explicitly selected only the two plain board
    holes and two pads in MOUNTINGHOLE_2.5_PLATED packages; all header pads, USB connector
    holes and tabs, and other drilled candidates were reviewed and excluded.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: The official Adafruit product 6000 page identifies the Feather
    RP2350 with HSTX and states it has four mounting holes. The pinned official repository
    README links product 6000 and identifies the repository as PCB files for the Adafruit
    Feather RP2350 in EAGLE format. The pinned Adafruit Feather RP2350.brd was inspected
    and its SHA256 exactly matches the previously archived board file.
  mounting_holes:
  - diameter_mm: 2.54
    id: plain:1
    package: plain
    plated: false
    source_id: cad
    x_mm: 8.89
    y_mm: -22.86
  - diameter_mm: 2.54
    id: plain:2
    package: plain
    plated: false
    source_id: cad
    x_mm: -8.89
    y_mm: -22.86
  - diameter_mm: 2.5
    id: U$31:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    id: U$32:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: cad
    x_mm: -8.89
    y_mm: 22.86
  record_sha256: cbdff2697ecf5171347bb0cd29c2c61868bc1dd2ff27c1c4ac22cc6aceb16236
  research_file: source_file/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 2149359
    id: cad
    kind: manufacturer_cad
    local_file: mounting_evidence/Adafruit_Feather_RP2350.brd
    locator: Adafruit exact product 6000 Feather RP2350 HSTX; board source filename;
      native Eagle outline and all drill/feature records; pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41
    registered_at: '2026-11-06T16:04:28+00:00'
    sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
    url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/Adafruit%20Feather%20RP2350.brd
  - bytes: 104593
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/product_6000.html
    locator: Official product 6000 identity, Feather RP2350 with HSTX port, four mounting
      holes
    registered_at: '2026-11-06T16:04:28+00:00'
    sha256: 504fbcfb76bf12069280b8f5a9687de970fd78a93956ac0815f190bd20c61e38
    url: https://www.adafruit.com/product/6000
  - bytes: 1370
    id: repository
    kind: manufacturer_repository
    local_file: mounting_evidence/README.md
    locator: Pinned official Adafruit repository README links product 6000, identifies
      official PCB files as Eagle CAD, names Feather RP2350
    registered_at: '2026-11-06T16:05:08+00:00'
    sha256: d7885678760fdc0e89c85dfcc3aa6f1bc1ce11a13bbb1ade0ffe18dc1102dd93
    url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/README.md
  status: verified
name: Electronic Breakout Microcontroller Rp2350A Feather Without Headers 22 86 Mm
  Width 50 8 Mm Height Hstx Adafruit 6000
name_no_class: Electronic Breakout Microcontroller Rp2350A Feather Without Headers
  22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000
name_no_size: Electronic Breakout Microcontroller Rp2350A Feather Without Headers
  22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000
name_no_type: Electronic Breakout Microcontroller Rp2350A Feather Without Headers
  22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000
name_proper: Electronic Breakout Microcontroller Rp2350A Feather Without Headers 22
  86 Mm Width 50 8 Mm Height Hstx Adafruit 6000
name_readable: Adafruit Feather RP2350 HSTX
name_space: electronic breakout microcontroller rp2350a feather without headers 22
  86 mm width 50 8 mm height hstx adafruit 6000
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A FEATHER WITHOUT HEADERS 22
  86 MM WIDTH 50 8 MM HEIGHT HSTX ADAFRUIT 6000
notes:
- Pin numbers and net names follow manufacturer CAD; firmware aliases such as D3 are
  not GPIO numbers. Connector pad coordinates are solder-pad centres, not mating-contact
  positions.
- Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
  Extra castellated Eagle pad numbers remain separate entries.
- CAD specifies 2.50 mm plated mounting holes at the USB end and 2.54 mm non-plated
  holes at the far end.
- 'Product 6000: PSRAM footprint is unpopulated. Product 6130 with fitted PSRAM needs
  its own definition.'
onboard_gpio_connections:
- gpio: 0
  net_name: TX
  source_id: cad
- gpio: 1
  net_name: RX
  source_id: cad
- gpio: 2
  net_name: SDA
  source_id: cad
- gpio: 3
  net_name: SCL
  source_id: cad
- gpio: 4
  net_name: D4
  source_id: cad
- gpio: 5
  net_name: D5
  source_id: cad
- gpio: 6
  net_name: D6
  source_id: cad
- gpio: 7
  net_name: D7
  source_id: cad
- gpio: 8
  net_name: PSRAM_CS
  source_id: cad
- gpio: 9
  net_name: D9
  source_id: cad
- gpio: 10
  net_name: D10
  source_id: cad
- gpio: 11
  net_name: D11
  source_id: cad
- gpio: 12
  net_name: HSTX12
  source_id: cad
- gpio: 13
  net_name: HSTX13
  source_id: cad
- gpio: 14
  net_name: HSTX14
  source_id: cad
- gpio: 15
  net_name: HSTX15
  source_id: cad
- gpio: 16
  net_name: HSTX16
  source_id: cad
- gpio: 17
  net_name: HSTX17
  source_id: cad
- gpio: 18
  net_name: HSTX18
  source_id: cad
- gpio: 19
  net_name: HSTX19
  source_id: cad
- gpio: 20
  net_name: MISO
  source_id: cad
- gpio: 21
  net_name: NEOPIX
  source_id: cad
- gpio: 22
  net_name: SCK
  source_id: cad
- gpio: 23
  net_name: MOSI
  source_id: cad
- gpio: 24
  net_name: D24
  source_id: cad
- gpio: 25
  net_name: D25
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
oobb_details:
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.54
    id: plain:1
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: -22.86
  - diameter_mm: 2.54
    id: plain:2
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: -22.86
  - diameter_mm: 2.5
    id: U$31:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    id: U$32:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_hole_radius_names:
  - m2
  - m2
  - m2
  - m2
  mounting_holes:
  - - 8.89
    - -22.86
  - - -8.89
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: full_wrap
  mounting_lift: 3
  oobb_name: mounting_plate_default
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.54
    id: plain:1
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: -22.86
  - diameter_mm: 2.54
    id: plain:2
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: -22.86
  - diameter_mm: 2.5
    id: U$31:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    id: U$32:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_hole_radius_names:
  - m2
  - m2
  - m2
  - m2
  mounting_holes:
  - - 8.89
    - -22.86
  - - -8.89
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: short_sides
  mounting_lift: 3
  oobb_name: mounting_plate_default
  scad_output: 3dpr_short_sides
- breakout_pcb_height: 50.8
  breakout_pcb_width: 22.86
  mounting_hole_details:
  - diameter_mm: 2.54
    id: plain:1
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: -22.86
  - diameter_mm: 2.54
    id: plain:2
    package: plain
    plated: false
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: -22.86
  - diameter_mm: 2.5
    id: U$31:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: 8.89
    y_mm: 22.86
  - diameter_mm: 2.5
    id: U$32:pad:P$1
    package: MOUNTINGHOLE_2.5_PLATED
    plated: true
    source_id: mounting_cad
    x_mm: -8.89
    y_mm: 22.86
  mounting_hole_radius_name: m2
  mounting_hole_radius_names:
  - m2
  - m2
  - m2
  - m2
  mounting_holes:
  - - 8.89
    - -22.86
  - - -8.89
    - -22.86
  - - 8.89
    - 22.86
  - - -8.89
    - 22.86
  mounting_layout: long_side
  mounting_lift: 3
  oobb_name: mounting_plate_default
  scad_output: 3dpr_long_side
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
      breakout_description: 22_86_mm_width_50_8_mm_height
      breakout_pcb_height: 50.8
      breakout_pcb_width: 22.86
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
        CN2:
          cad_footprint: FPC_22PIN
          cad_reference: CN2
          contact_count: 22
          source_id: cad
        CONN1:
          cad_footprint: JST_SH4_RA
          cad_reference: CONN1
          contact_count: 4
          source_id: cad
        DEBUG:
          cad_footprint: JST_SH3_RA
          cad_reference: DEBUG
          contact_count: 3
          source_id: cad
        JP1:
          cad_footprint: 1X16_ROUND
          cad_reference: JP1
          contact_count: 16
          source_id: cad
        JP3:
          cad_footprint: 1X12_ROUND
          cad_reference: JP3
          contact_count: 12
          source_id: cad
        SWC:
          cad_footprint: TESTPOINT_ROUND_1MM
          cad_reference: SWC
          contact_count: 1
          source_id: cad
        SWD:
          cad_footprint: TESTPOINT_ROUND_1MM
          cad_reference: SWD
          contact_count: 1
          source_id: cad
        TP3:
          cad_footprint: TESTPOINT_ROUND_1.5MM_NO
          cad_reference: TP3
          contact_count: 1
          source_id: cad
        X1:
          cad_footprint: JSTPH2_BATT
          cad_reference: X1
          contact_count: 2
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
          peripheral: i2c1
          pin_keys:
            scl:
            - JP3_11
            - CN2_3
            - CONN1_4
            sda:
            - JP3_12
            - CN2_2
            - CONN1_3
          protocol: i2c
          scl_gpio: 3
          sda_gpio: 2
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: adafruit_feather_rp2350_hstx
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
            - JP1_4
            mosi:
            - JP1_5
            sck:
            - JP1_6
            ss: []
          protocol: spi
          sck_gpio: 22
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: not_in_pinout
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 21
          status: documented
          variant: adafruit_feather_rp2350_hstx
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
            - JP1_3
            tx:
            - JP1_2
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
          variant: adafruit_feather_rp2350_hstx
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: d7a1eff2e21e92a9bbf9f7bf51df17492414c075f3660bc4913af7c31ef557e0
      dimensions_mm:
        assembled_height: null
        height: 50.8
        pcb_thickness: null
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        width: 22.86
      directory: parts\electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        usb_connector: usb_c
      form_factor: feather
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
        - 22
        - 23
        - 24
        - 25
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
      - electronic_breakout_microcontroller_rp2350a_feather_22_86_mm_width_50_8_mm_height_28_pin_hstx_adafruit_6000
      manufacturer: adafruit
      memory:
        external_flash_bytes: 8388608
        psram_bytes: 0
      mounting_coordinate_system:
        origin: pcb_bounding_box_centre
        units: mm
        view: top
        x_positive: right
        y_positive: up
      mounting_geometry_ready: true
      mounting_hole_candidates: []
      mounting_hole_details:
      - diameter_mm: 2.54
        id: plain:1
        package: plain
        plated: false
        source_id: mounting_cad
        x_mm: 8.89
        y_mm: -22.86
      - diameter_mm: 2.54
        id: plain:2
        package: plain
        plated: false
        source_id: mounting_cad
        x_mm: -8.89
        y_mm: -22.86
      - diameter_mm: 2.5
        id: U$31:pad:P$1
        package: MOUNTINGHOLE_2.5_PLATED
        plated: true
        source_id: mounting_cad
        x_mm: 8.89
        y_mm: 22.86
      - diameter_mm: 2.5
        id: U$32:pad:P$1
        package: MOUNTINGHOLE_2.5_PLATED
        plated: true
        source_id: mounting_cad
        x_mm: -8.89
        y_mm: 22.86
      mounting_hole_radius_name: m2
      mounting_hole_radius_names:
      - m2
      - m2
      - m2
      - m2
      mounting_hole_status: verified
      mounting_holes:
      - - 8.89
        - -22.86
      - - -8.89
        - -22.86
      - - 8.89
        - 22.86
      - - -8.89
        - 22.86
      mounting_lift: 3
      mounting_research:
        board_revision: Adafruit Feather RP2350 HSTX carrier design in the official
          Adafruit-Feather-RP2350-PCB repository at pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41
          (2025-09-24). The official product page identifies this as product 6000
          and lists four mounting holes.
        board_size:
        - 22.86
        - 50.8
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'EAGLE layer-20 bounds; explicit package/plain drills; centred
          then rotated clockwise 90 degrees to place USB at positive Y. Native EAGLE
          bounds are 50.8 x 22.86 mm with centre (25.4, 11.43). For each native point
          (X,Y), first centre it, then apply quarter-turn 3: x = Y - 11.43 and y =
          -(X - 25.4). The resulting canonical outline is 22.86 x 50.8 mm. Explicitly
          selected only the two plain board holes and two pads in MOUNTINGHOLE_2.5_PLATED
          packages; all header pads, USB connector holes and tabs, and other drilled
          candidates were reviewed and excluded.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: The official Adafruit product 6000 page identifies the
          Feather RP2350 with HSTX and states it has four mounting holes. The pinned
          official repository README links product 6000 and identifies the repository
          as PCB files for the Adafruit Feather RP2350 in EAGLE format. The pinned
          Adafruit Feather RP2350.brd was inspected and its SHA256 exactly matches
          the previously archived board file.
        mounting_holes:
        - diameter_mm: 2.54
          id: plain:1
          package: plain
          plated: false
          source_id: cad
          x_mm: 8.89
          y_mm: -22.86
        - diameter_mm: 2.54
          id: plain:2
          package: plain
          plated: false
          source_id: cad
          x_mm: -8.89
          y_mm: -22.86
        - diameter_mm: 2.5
          id: U$31:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          id: U$32:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: cad
          x_mm: -8.89
          y_mm: 22.86
        record_sha256: cbdff2697ecf5171347bb0cd29c2c61868bc1dd2ff27c1c4ac22cc6aceb16236
        research_file: source_file/electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 2149359
          id: cad
          kind: manufacturer_cad
          local_file: mounting_evidence/Adafruit_Feather_RP2350.brd
          locator: Adafruit exact product 6000 Feather RP2350 HSTX; board source filename;
            native Eagle outline and all drill/feature records; pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41
          registered_at: '2026-11-06T16:04:28+00:00'
          sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
          url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/Adafruit%20Feather%20RP2350.brd
        - bytes: 104593
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/product_6000.html
          locator: Official product 6000 identity, Feather RP2350 with HSTX port,
            four mounting holes
          registered_at: '2026-11-06T16:04:28+00:00'
          sha256: 504fbcfb76bf12069280b8f5a9687de970fd78a93956ac0815f190bd20c61e38
          url: https://www.adafruit.com/product/6000
        - bytes: 1370
          id: repository
          kind: manufacturer_repository
          local_file: mounting_evidence/README.md
          locator: Pinned official Adafruit repository README links product 6000,
            identifies official PCB files as Eagle CAD, names Feather RP2350
          registered_at: '2026-11-06T16:05:08+00:00'
          sha256: d7885678760fdc0e89c85dfcc3aa6f1bc1ce11a13bbb1ade0ffe18dc1102dd93
          url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/README.md
        status: verified
      name: electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
      name_proper: Electronic Breakout Microcontroller Rp2350A Feather Without Headers
        22 86 Mm Width 50 8 Mm Height Hstx Adafruit 6000
      name_readable: Adafruit Feather RP2350 HSTX
      name_space: electronic breakout microcontroller rp2350a feather without headers
        22 86 mm width 50 8 mm height hstx adafruit 6000
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A FEATHER WITHOUT HEADERS
        22 86 MM WIDTH 50 8 MM HEIGHT HSTX ADAFRUIT 6000
      notes:
      - Pin numbers and net names follow manufacturer CAD; firmware aliases such as
        D3 are not GPIO numbers. Connector pad coordinates are solder-pad centres,
        not mating-contact positions.
      - Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
        Extra castellated Eagle pad numbers remain separate entries.
      - CAD specifies 2.50 mm plated mounting holes at the USB end and 2.54 mm non-plated
        holes at the far end.
      - 'Product 6000: PSRAM footprint is unpopulated. Product 6130 with fitted PSRAM
        needs its own definition.'
      onboard_gpio_connections:
      - gpio: 0
        net_name: TX
        source_id: cad
      - gpio: 1
        net_name: RX
        source_id: cad
      - gpio: 2
        net_name: SDA
        source_id: cad
      - gpio: 3
        net_name: SCL
        source_id: cad
      - gpio: 4
        net_name: D4
        source_id: cad
      - gpio: 5
        net_name: D5
        source_id: cad
      - gpio: 6
        net_name: D6
        source_id: cad
      - gpio: 7
        net_name: D7
        source_id: cad
      - gpio: 8
        net_name: PSRAM_CS
        source_id: cad
      - gpio: 9
        net_name: D9
        source_id: cad
      - gpio: 10
        net_name: D10
        source_id: cad
      - gpio: 11
        net_name: D11
        source_id: cad
      - gpio: 12
        net_name: HSTX12
        source_id: cad
      - gpio: 13
        net_name: HSTX13
        source_id: cad
      - gpio: 14
        net_name: HSTX14
        source_id: cad
      - gpio: 15
        net_name: HSTX15
        source_id: cad
      - gpio: 16
        net_name: HSTX16
        source_id: cad
      - gpio: 17
        net_name: HSTX17
        source_id: cad
      - gpio: 18
        net_name: HSTX18
        source_id: cad
      - gpio: 19
        net_name: HSTX19
        source_id: cad
      - gpio: 20
        net_name: MISO
        source_id: cad
      - gpio: 21
        net_name: NEOPIX
        source_id: cad
      - gpio: 22
        net_name: SCK
        source_id: cad
      - gpio: 23
        net_name: MOSI
        source_id: cad
      - gpio: 24
        net_name: D24
        source_id: cad
      - gpio: 25
        net_name: D25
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
      oobb_details:
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.54
          id: plain:1
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: -22.86
        - diameter_mm: 2.54
          id: plain:2
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: -22.86
        - diameter_mm: 2.5
          id: U$31:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          id: U$32:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_hole_radius_names:
        - m2
        - m2
        - m2
        - m2
        mounting_holes:
        - - 8.89
          - -22.86
        - - -8.89
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: full_wrap
        mounting_lift: 3
        oobb_name: mounting_plate_default
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.54
          id: plain:1
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: -22.86
        - diameter_mm: 2.54
          id: plain:2
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: -22.86
        - diameter_mm: 2.5
          id: U$31:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          id: U$32:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_hole_radius_names:
        - m2
        - m2
        - m2
        - m2
        mounting_holes:
        - - 8.89
          - -22.86
        - - -8.89
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: short_sides
        mounting_lift: 3
        oobb_name: mounting_plate_default
        scad_output: 3dpr_short_sides
      - breakout_pcb_height: 50.8
        breakout_pcb_width: 22.86
        mounting_hole_details:
        - diameter_mm: 2.54
          id: plain:1
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: -22.86
        - diameter_mm: 2.54
          id: plain:2
          package: plain
          plated: false
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: -22.86
        - diameter_mm: 2.5
          id: U$31:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: 8.89
          y_mm: 22.86
        - diameter_mm: 2.5
          id: U$32:pad:P$1
          package: MOUNTINGHOLE_2.5_PLATED
          plated: true
          source_id: mounting_cad
          x_mm: -8.89
          y_mm: 22.86
        mounting_hole_radius_name: m2
        mounting_hole_radius_names:
        - m2
        - m2
        - m2
        - m2
        mounting_holes:
        - - 8.89
          - -22.86
        - - -8.89
          - -22.86
        - - 8.89
          - 22.86
        - - -8.89
          - 22.86
        mounting_layout: long_side
        mounting_lift: 3
        oobb_name: mounting_plate_default
        scad_output: 3dpr_long_side
      part_number: '6000'
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
      pinout_status: documented_contact_inventory
      pins:
        CN2_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 5.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 5.123
          y_mm: -16.626
        CN2_10:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '10'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 0.623
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 0.623
          y_mm: -16.626
        CN2_11:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX12
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '16'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX12
          net_name: HSTX12
          number: '11'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 0.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 0.123
          y_mm: -16.626
        CN2_12:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX13
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '17'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX13
          net_name: HSTX13
          number: '12'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -0.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -0.377
          y_mm: -16.626
        CN2_13:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '13'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -0.877
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -0.877
          y_mm: -16.626
        CN2_14:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX14
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '18'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX14
          net_name: HSTX14
          number: '14'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -1.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -1.377
          y_mm: -16.626
        CN2_15:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX15
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '19'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX15
          net_name: HSTX15
          number: '15'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -1.877
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -1.877
          y_mm: -16.626
        CN2_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '16'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -2.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -2.377
          y_mm: -16.626
        CN2_17:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX16
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '27'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX16
          net_name: HSTX16
          number: '17'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -2.877
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -2.877
          y_mm: -16.626
        CN2_18:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX17
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '28'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX17
          net_name: HSTX17
          number: '18'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -3.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -3.377
          y_mm: -16.626
        CN2_19:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '19'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -3.877
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -3.877
          y_mm: -16.626
        CN2_2:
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
          chip_pin_number: '4'
          connector: CN2
          default_interface_roles:
          - interface: i2c
            signal: sda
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
          name: SDA
          net_name: SDA
          number: '2'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 4.623
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 4.623
          y_mm: -16.626
        CN2_20:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX18
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '29'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX18
          net_name: HSTX18
          number: '20'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -4.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -4.377
          y_mm: -16.626
        CN2_21:
          adc_channel: null
          adc_unit: null
          aliases:
          - HSTX19
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '31'
          connector: CN2
          default_interface_roles: []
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
          name: HSTX19
          net_name: HSTX19
          number: '21'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -4.877
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -4.877
          y_mm: -16.626
        CN2_22:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '22'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -5.377
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -5.377
          y_mm: -16.626
        CN2_3:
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
          chip_pin_number: '5'
          connector: CN2
          default_interface_roles:
          - interface: i2c
            signal: scl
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
          name: SCL
          net_name: SCL
          number: '3'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 4.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 4.123
          y_mm: -16.626
        CN2_4:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '4'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 3.623
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 3.623
          y_mm: -16.626
        CN2_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - D10
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '14'
          connector: CN2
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
          name: D10
          net_name: D10
          number: '5'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 3.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 3.123
          y_mm: -16.626
        CN2_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - D11
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '15'
          connector: CN2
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
          name: D11
          net_name: D11
          number: '6'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 2.623
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 2.623
          y_mm: -16.626
        CN2_7:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '7'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 2.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 2.123
          y_mm: -16.626
        CN2_8:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - NC
          gpio: null
          name: NC
          net_name: ''
          number: '8'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 1.623
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: not_connected
          x_mm: 1.623
          y_mm: -16.626
        CN2_9:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: CN2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - NC
          gpio: null
          name: NC
          net_name: ''
          number: '9'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 1.123
            y_mm: -16.626
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: not_connected
          x_mm: 1.123
          y_mm: -16.626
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
            x_mm: -2.0035
            y_mm: -10.3745
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -2.0035
          y_mm: -10.3745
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
            x_mm: -2.0035
            y_mm: -11.3745
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -2.0035
          y_mm: -11.3745
        CONN1_3:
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
          chip_pin_number: '4'
          connector: CONN1
          default_interface_roles:
          - interface: i2c
            signal: sda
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
          name: SDA
          net_name: SDA
          number: '3'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -2.0035
            y_mm: -12.3745
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -2.0035
          y_mm: -12.3745
        CONN1_4:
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
          chip_pin_number: '5'
          connector: CONN1
          default_interface_roles:
          - interface: i2c
            signal: scl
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
          name: SCL
          net_name: SCL
          number: '4'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -2.0035
            y_mm: -13.3745
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -2.0035
          y_mm: -13.3745
        DEBUG_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '24'
          connector: DEBUG
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWCLK
          gpio: null
          name: SWCLK
          net_name: SWCLK
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -7.3375
            y_mm: -11.065
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -7.3375
          y_mm: -11.065
        DEBUG_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: DEBUG
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '2'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -7.3375
            y_mm: -12.065
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -7.3375
          y_mm: -12.065
        DEBUG_3:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '25'
          connector: DEBUG
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDIO
          gpio: null
          name: SWDIO
          net_name: SWDIO
          number: '3'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -7.3375
            y_mm: -13.065
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -7.3375
          y_mm: -13.065
        JP1_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - PSRAM_CS
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '12'
          connector: JP1
          default_interface_roles: []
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
          name: PSRAM_CS
          net_name: PSRAM_CS
          number: '1'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -19.05
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -19.05
        JP1_10:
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
          chip_pin_number: '42'
          connector: JP1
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
          number: '10'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 3.81
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: 3.81
        JP1_11:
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
          chip_pin_number: '41'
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
          name: A1
          net_name: A1
          number: '11'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 6.35
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: 6.35
        JP1_12:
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
          chip_pin_number: '40'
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
          name: A0
          net_name: A0
          number: '12'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 8.89
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: 8.89
        JP1_13:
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
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '13'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 11.43
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: -10.16
          y_mm: 11.43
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
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: '14'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 13.97
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -10.16
          y_mm: 13.97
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
          - 3.3V
          gpio: null
          name: 3.3V
          net_name: 3.3V
          number: '15'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 16.51
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -10.16
          y_mm: 16.51
        JP1_16:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: JP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - '!RESET'
          gpio: null
          name: '!RESET'
          net_name: '!RESET'
          number: '16'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 19.05
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -10.16
          y_mm: 19.05
        JP1_2:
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
          chip_pin_number: '2'
          connector: JP1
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
          name: TX
          net_name: TX
          number: '2'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -16.51
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -16.51
        JP1_3:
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
          chip_pin_number: '3'
          connector: JP1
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
          name: RX
          net_name: RX
          number: '3'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -13.97
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -13.97
        JP1_4:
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
          chip_pin_number: '32'
          connector: JP1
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
          name: MISO
          net_name: MISO
          number: '4'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -11.43
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -11.43
        JP1_5:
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
          chip_pin_number: '35'
          connector: JP1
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
          name: MOSI
          net_name: MOSI
          number: '5'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -8.89
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -8.89
        JP1_6:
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
          chip_pin_number: '34'
          connector: JP1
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
          name: SCK
          net_name: SCK
          number: '6'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -6.35
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -6.35
        JP1_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - D25
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '37'
          connector: JP1
          default_interface_roles: []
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
          name: D25
          net_name: D25
          number: '7'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -3.81
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -3.81
        JP1_8:
          adc_channel: null
          adc_unit: null
          aliases:
          - D24
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '36'
          connector: JP1
          default_interface_roles: []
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
          name: D24
          net_name: D24
          number: '8'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: -1.27
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: -1.27
        JP1_9:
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
          chip_pin_number: '43'
          connector: JP1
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
          number: '9'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: -10.16
            y_mm: 1.27
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -10.16
          y_mm: 1.27
        JP3_1:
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
          - VBAT
          gpio: null
          name: VBAT
          net_name: VBAT
          number: '1'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: 8.89
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 10.2235
          y_mm: 8.89
        JP3_10:
          adc_channel: null
          adc_unit: null
          aliases:
          - D5
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: JP3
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
          name: D5
          net_name: D5
          number: '10'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -13.97
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -13.97
        JP3_11:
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
          chip_pin_number: '5'
          connector: JP3
          default_interface_roles:
          - interface: i2c
            signal: scl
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
          name: SCL
          net_name: SCL
          number: '11'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -16.51
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -16.51
        JP3_12:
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
          chip_pin_number: '4'
          connector: JP3
          default_interface_roles:
          - interface: i2c
            signal: sda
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
          name: SDA
          net_name: SDA
          number: '12'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -19.05
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -19.05
        JP3_2:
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
          - EN
          gpio: null
          name: EN
          net_name: EN
          number: '2'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: 6.35
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 10.2235
          y_mm: 6.35
        JP3_3:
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
          - VBUS
          gpio: null
          name: VBUS
          net_name: VBUS
          number: '3'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: 3.81
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 10.2235
          y_mm: 3.81
        JP3_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - D7
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '10'
          connector: JP3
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
          name: D7
          net_name: D7
          number: '4'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: 1.27
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: 1.27
        JP3_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - D4
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: JP3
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
          name: D4
          net_name: D4
          number: '5'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -1.27
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -1.27
        JP3_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - D11
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '15'
          connector: JP3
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
          name: D11
          net_name: D11
          number: '6'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -3.81
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -3.81
        JP3_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - D10
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '14'
          connector: JP3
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
          name: D10
          net_name: D10
          number: '7'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -6.35
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -6.35
        JP3_8:
          adc_channel: null
          adc_unit: null
          aliases:
          - D9
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '13'
          connector: JP3
          default_interface_roles: []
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
          name: D9
          net_name: D9
          number: '8'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -8.89
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -8.89
        JP3_9:
          adc_channel: null
          adc_unit: null
          aliases:
          - D6
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: JP3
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
          name: D6
          net_name: D6
          number: '9'
          physical_contacts:
          - drill_mm: 1.0
            kind: pad
            side: both
            source_id: cad
            x_mm: 10.2235
            y_mm: -11.43
          primary_drill_mm: 1.0
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 10.2235
          y_mm: -11.43
        SWC_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '24'
          connector: SWC
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWCLK
          gpio: null
          name: SWCLK
          net_name: SWCLK
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -2.0955
            y_mm: 8.509
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -2.0955
          y_mm: 8.509
        SWD_P$1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '25'
          connector: SWD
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
            x_mm: -2.0955
            y_mm: 5.969
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -2.0955
          y_mm: 5.969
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
          - USBBOOT
          gpio: null
          name: USBBOOT
          net_name: USBBOOT
          number: P$1
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -6.985
            y_mm: 12.954
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -6.985
          y_mm: 12.954
        X1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: X1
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
            x_mm: 4.174
            y_mm: 15.478
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 4.174
          y_mm: 15.478
        X1_2:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: X1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBAT
          gpio: null
          name: VBAT
          net_name: VBAT
          number: '2'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 4.174
            y_mm: 13.478
          primary_drill_mm: 0
          restrictions: []
          side: top
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 4.174
          y_mm: 13.478
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: cad
        local_file: reference/board.brd
        scope: Connector nets and pad centres, PCB outline and mounting holes
        sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
        title: Manufacturer Eagle board
        url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/main/Adafruit%20Feather%20RP2350.brd
      - accessed: '2026-10-20'
        id: schematic
        local_file: reference/schematic.sch
        scope: Circuit and board net names
        sha256: 457c42c30fbdf3cab59c757cf3bc42a03ef838c455438c5ad684d24ee2019788
        title: Manufacturer Eagle schematic
        url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/main/Adafruit%20Feather%20RP2350.sch
      - accessed: '2026-10-20'
        id: product
        scope: Chip, flash capacity, product and assembly identification
        title: Adafruit Feather RP2350 HSTX
        url: https://www.adafruit.com/product/6000
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_adafruit_feather_rp2350_hstx.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 3de313cda300035cb9c2e8c544ad56d3b83b39f7cbf4393ddf005baf0ed2e615
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/adafruit_feather_rp2350_hstx/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: 8b4a95ba674134be5dd74e362c963629ba495da623970007de6626dbaad76090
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
      - bytes: 2149359
        id: mounting_cad
        kind: manufacturer_cad
        local_file: mounting_evidence/Adafruit_Feather_RP2350.brd
        locator: Adafruit exact product 6000 Feather RP2350 HSTX; board source filename;
          native Eagle outline and all drill/feature records; pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41
        registered_at: '2026-11-06T16:04:28+00:00'
        sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
        url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/Adafruit%20Feather%20RP2350.brd
      - bytes: 104593
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/product_6000.html
        locator: Official product 6000 identity, Feather RP2350 with HSTX port, four
          mounting holes
        registered_at: '2026-11-06T16:04:28+00:00'
        sha256: 504fbcfb76bf12069280b8f5a9687de970fd78a93956ac0815f190bd20c61e38
        url: https://www.adafruit.com/product/6000
      - bytes: 1370
        id: mounting_repository
        kind: manufacturer_repository
        local_file: mounting_evidence/README.md
        locator: Pinned official Adafruit repository README links product 6000, identifies
          official PCB files as Eagle CAD, names Feather RP2350
        registered_at: '2026-11-06T16:05:08+00:00'
        sha256: d7885678760fdc0e89c85dfcc3aa6f1bc1ce11a13bbb1ade0ffe18dc1102dd93
        url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/README.md
      svg_details:
        height: 50.8
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 22.86
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: adafruit
      taxonomy_15: '6000'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2350a
      taxonomy_5: feather
      taxonomy_6: ''
      taxonomy_7: without_headers
      taxonomy_8: 22_86_mm_width_50_8_mm_height
      taxonomy_9: hstx
      type_1: microcontroller
      type_2: rp2350a
      type_3: feather
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2350a_feather_without_headers_22_86_mm_width_50_8_mm_height_hstx_adafruit_6000
part_number: '6000'
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
pinout_status: documented_contact_inventory
pins:
  CN2_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 5.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 5.123
    y_mm: -16.626
  CN2_10:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '10'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 0.623
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 0.623
    y_mm: -16.626
  CN2_11:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX12
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '16'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX12
    net_name: HSTX12
    number: '11'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 0.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 0.123
    y_mm: -16.626
  CN2_12:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX13
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '17'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX13
    net_name: HSTX13
    number: '12'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -0.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -0.377
    y_mm: -16.626
  CN2_13:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '13'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -0.877
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -0.877
    y_mm: -16.626
  CN2_14:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX14
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '18'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX14
    net_name: HSTX14
    number: '14'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -1.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -1.377
    y_mm: -16.626
  CN2_15:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX15
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '19'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX15
    net_name: HSTX15
    number: '15'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -1.877
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -1.877
    y_mm: -16.626
  CN2_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '16'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -2.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -2.377
    y_mm: -16.626
  CN2_17:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX16
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '27'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX16
    net_name: HSTX16
    number: '17'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -2.877
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -2.877
    y_mm: -16.626
  CN2_18:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX17
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '28'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX17
    net_name: HSTX17
    number: '18'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -3.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -3.377
    y_mm: -16.626
  CN2_19:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '19'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -3.877
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -3.877
    y_mm: -16.626
  CN2_2:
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
    chip_pin_number: '4'
    connector: CN2
    default_interface_roles:
    - interface: i2c
      signal: sda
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
    name: SDA
    net_name: SDA
    number: '2'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 4.623
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 4.623
    y_mm: -16.626
  CN2_20:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX18
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '29'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX18
    net_name: HSTX18
    number: '20'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -4.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -4.377
    y_mm: -16.626
  CN2_21:
    adc_channel: null
    adc_unit: null
    aliases:
    - HSTX19
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '31'
    connector: CN2
    default_interface_roles: []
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
    name: HSTX19
    net_name: HSTX19
    number: '21'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -4.877
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -4.877
    y_mm: -16.626
  CN2_22:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '22'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -5.377
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -5.377
    y_mm: -16.626
  CN2_3:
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
    chip_pin_number: '5'
    connector: CN2
    default_interface_roles:
    - interface: i2c
      signal: scl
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
    name: SCL
    net_name: SCL
    number: '3'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 4.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 4.123
    y_mm: -16.626
  CN2_4:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '4'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 3.623
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 3.623
    y_mm: -16.626
  CN2_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - D10
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '14'
    connector: CN2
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
    name: D10
    net_name: D10
    number: '5'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 3.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 3.123
    y_mm: -16.626
  CN2_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - D11
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '15'
    connector: CN2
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
    name: D11
    net_name: D11
    number: '6'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 2.623
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 2.623
    y_mm: -16.626
  CN2_7:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '7'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 2.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 2.123
    y_mm: -16.626
  CN2_8:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - NC
    gpio: null
    name: NC
    net_name: ''
    number: '8'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 1.623
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: not_connected
    x_mm: 1.623
    y_mm: -16.626
  CN2_9:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: CN2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - NC
    gpio: null
    name: NC
    net_name: ''
    number: '9'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 1.123
      y_mm: -16.626
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: not_connected
    x_mm: 1.123
    y_mm: -16.626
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
      x_mm: -2.0035
      y_mm: -10.3745
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -2.0035
    y_mm: -10.3745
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
      x_mm: -2.0035
      y_mm: -11.3745
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -2.0035
    y_mm: -11.3745
  CONN1_3:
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
    chip_pin_number: '4'
    connector: CONN1
    default_interface_roles:
    - interface: i2c
      signal: sda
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
    name: SDA
    net_name: SDA
    number: '3'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -2.0035
      y_mm: -12.3745
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -2.0035
    y_mm: -12.3745
  CONN1_4:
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
    chip_pin_number: '5'
    connector: CONN1
    default_interface_roles:
    - interface: i2c
      signal: scl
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
    name: SCL
    net_name: SCL
    number: '4'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -2.0035
      y_mm: -13.3745
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -2.0035
    y_mm: -13.3745
  DEBUG_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '24'
    connector: DEBUG
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWCLK
    gpio: null
    name: SWCLK
    net_name: SWCLK
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -7.3375
      y_mm: -11.065
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -7.3375
    y_mm: -11.065
  DEBUG_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: DEBUG
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '2'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -7.3375
      y_mm: -12.065
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -7.3375
    y_mm: -12.065
  DEBUG_3:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '25'
    connector: DEBUG
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDIO
    gpio: null
    name: SWDIO
    net_name: SWDIO
    number: '3'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -7.3375
      y_mm: -13.065
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -7.3375
    y_mm: -13.065
  JP1_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - PSRAM_CS
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '12'
    connector: JP1
    default_interface_roles: []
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
    name: PSRAM_CS
    net_name: PSRAM_CS
    number: '1'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -19.05
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -19.05
  JP1_10:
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
    chip_pin_number: '42'
    connector: JP1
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
    number: '10'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 3.81
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: 3.81
  JP1_11:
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
    chip_pin_number: '41'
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
    name: A1
    net_name: A1
    number: '11'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 6.35
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: 6.35
  JP1_12:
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
    chip_pin_number: '40'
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
    name: A0
    net_name: A0
    number: '12'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 8.89
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: 8.89
  JP1_13:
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
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '13'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 11.43
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: -10.16
    y_mm: 11.43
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
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: '14'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 13.97
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -10.16
    y_mm: 13.97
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
    - 3.3V
    gpio: null
    name: 3.3V
    net_name: 3.3V
    number: '15'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 16.51
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -10.16
    y_mm: 16.51
  JP1_16:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: JP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - '!RESET'
    gpio: null
    name: '!RESET'
    net_name: '!RESET'
    number: '16'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 19.05
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -10.16
    y_mm: 19.05
  JP1_2:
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
    chip_pin_number: '2'
    connector: JP1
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
    name: TX
    net_name: TX
    number: '2'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -16.51
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -16.51
  JP1_3:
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
    chip_pin_number: '3'
    connector: JP1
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
    name: RX
    net_name: RX
    number: '3'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -13.97
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -13.97
  JP1_4:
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
    chip_pin_number: '32'
    connector: JP1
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
    name: MISO
    net_name: MISO
    number: '4'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -11.43
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -11.43
  JP1_5:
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
    chip_pin_number: '35'
    connector: JP1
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
    name: MOSI
    net_name: MOSI
    number: '5'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -8.89
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -8.89
  JP1_6:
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
    chip_pin_number: '34'
    connector: JP1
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
    name: SCK
    net_name: SCK
    number: '6'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -6.35
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -6.35
  JP1_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - D25
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '37'
    connector: JP1
    default_interface_roles: []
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
    name: D25
    net_name: D25
    number: '7'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -3.81
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -3.81
  JP1_8:
    adc_channel: null
    adc_unit: null
    aliases:
    - D24
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '36'
    connector: JP1
    default_interface_roles: []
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
    name: D24
    net_name: D24
    number: '8'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: -1.27
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: -1.27
  JP1_9:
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
    chip_pin_number: '43'
    connector: JP1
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
    number: '9'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: -10.16
      y_mm: 1.27
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -10.16
    y_mm: 1.27
  JP3_1:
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
    - VBAT
    gpio: null
    name: VBAT
    net_name: VBAT
    number: '1'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: 8.89
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 10.2235
    y_mm: 8.89
  JP3_10:
    adc_channel: null
    adc_unit: null
    aliases:
    - D5
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: JP3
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
    name: D5
    net_name: D5
    number: '10'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -13.97
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -13.97
  JP3_11:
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
    chip_pin_number: '5'
    connector: JP3
    default_interface_roles:
    - interface: i2c
      signal: scl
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
    name: SCL
    net_name: SCL
    number: '11'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -16.51
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -16.51
  JP3_12:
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
    chip_pin_number: '4'
    connector: JP3
    default_interface_roles:
    - interface: i2c
      signal: sda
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
    name: SDA
    net_name: SDA
    number: '12'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -19.05
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -19.05
  JP3_2:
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
    - EN
    gpio: null
    name: EN
    net_name: EN
    number: '2'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: 6.35
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 10.2235
    y_mm: 6.35
  JP3_3:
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
    - VBUS
    gpio: null
    name: VBUS
    net_name: VBUS
    number: '3'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: 3.81
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 10.2235
    y_mm: 3.81
  JP3_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - D7
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '10'
    connector: JP3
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
    name: D7
    net_name: D7
    number: '4'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: 1.27
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: 1.27
  JP3_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - D4
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: JP3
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
    name: D4
    net_name: D4
    number: '5'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -1.27
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -1.27
  JP3_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - D11
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '15'
    connector: JP3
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
    name: D11
    net_name: D11
    number: '6'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -3.81
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -3.81
  JP3_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - D10
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '14'
    connector: JP3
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
    name: D10
    net_name: D10
    number: '7'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -6.35
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -6.35
  JP3_8:
    adc_channel: null
    adc_unit: null
    aliases:
    - D9
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '13'
    connector: JP3
    default_interface_roles: []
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
    name: D9
    net_name: D9
    number: '8'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -8.89
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -8.89
  JP3_9:
    adc_channel: null
    adc_unit: null
    aliases:
    - D6
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: JP3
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
    name: D6
    net_name: D6
    number: '9'
    physical_contacts:
    - drill_mm: 1.0
      kind: pad
      side: both
      source_id: cad
      x_mm: 10.2235
      y_mm: -11.43
    primary_drill_mm: 1.0
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 10.2235
    y_mm: -11.43
  SWC_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '24'
    connector: SWC
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWCLK
    gpio: null
    name: SWCLK
    net_name: SWCLK
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -2.0955
      y_mm: 8.509
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -2.0955
    y_mm: 8.509
  SWD_P$1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '25'
    connector: SWD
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
      x_mm: -2.0955
      y_mm: 5.969
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -2.0955
    y_mm: 5.969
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
    - USBBOOT
    gpio: null
    name: USBBOOT
    net_name: USBBOOT
    number: P$1
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -6.985
      y_mm: 12.954
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -6.985
    y_mm: 12.954
  X1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: X1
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
      x_mm: 4.174
      y_mm: 15.478
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 4.174
    y_mm: 15.478
  X1_2:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: X1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBAT
    gpio: null
    name: VBAT
    net_name: VBAT
    number: '2'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 4.174
      y_mm: 13.478
    primary_drill_mm: 0
    restrictions: []
    side: top
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 4.174
    y_mm: 13.478
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: cad
  local_file: reference/board.brd
  scope: Connector nets and pad centres, PCB outline and mounting holes
  sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
  title: Manufacturer Eagle board
  url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/main/Adafruit%20Feather%20RP2350.brd
- accessed: '2026-10-20'
  id: schematic
  local_file: reference/schematic.sch
  scope: Circuit and board net names
  sha256: 457c42c30fbdf3cab59c757cf3bc42a03ef838c455438c5ad684d24ee2019788
  title: Manufacturer Eagle schematic
  url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/main/Adafruit%20Feather%20RP2350.sch
- accessed: '2026-10-20'
  id: product
  scope: Chip, flash capacity, product and assembly identification
  title: Adafruit Feather RP2350 HSTX
  url: https://www.adafruit.com/product/6000
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_adafruit_feather_rp2350_hstx.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 3de313cda300035cb9c2e8c544ad56d3b83b39f7cbf4393ddf005baf0ed2e615
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/adafruit_feather_rp2350_hstx/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: 8b4a95ba674134be5dd74e362c963629ba495da623970007de6626dbaad76090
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
- bytes: 2149359
  id: mounting_cad
  kind: manufacturer_cad
  local_file: mounting_evidence/Adafruit_Feather_RP2350.brd
  locator: Adafruit exact product 6000 Feather RP2350 HSTX; board source filename;
    native Eagle outline and all drill/feature records; pinned commit d7bc5cb6c16f071e01ae1cf790ee2142d376ee41
  registered_at: '2026-11-06T16:04:28+00:00'
  sha256: 5e25817a1add376be8b04192b4367b8cf9d7516f3e32f964120ed369d9a16ec4
  url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/Adafruit%20Feather%20RP2350.brd
- bytes: 104593
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/product_6000.html
  locator: Official product 6000 identity, Feather RP2350 with HSTX port, four mounting
    holes
  registered_at: '2026-11-06T16:04:28+00:00'
  sha256: 504fbcfb76bf12069280b8f5a9687de970fd78a93956ac0815f190bd20c61e38
  url: https://www.adafruit.com/product/6000
- bytes: 1370
  id: mounting_repository
  kind: manufacturer_repository
  local_file: mounting_evidence/README.md
  locator: Pinned official Adafruit repository README links product 6000, identifies
    official PCB files as Eagle CAD, names Feather RP2350
  registered_at: '2026-11-06T16:05:08+00:00'
  sha256: d7885678760fdc0e89c85dfcc3aa6f1bc1ce11a13bbb1ade0ffe18dc1102dd93
  url: https://raw.githubusercontent.com/adafruit/Adafruit-Feather-RP2350-PCB/d7bc5cb6c16f071e01ae1cf790ee2142d376ee41/README.md
svg_details:
  height: 50.8
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 22.86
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
taxonomy_15: '6000'
taxonomy_15_capital: '6000'
taxonomy_15_first_letter: '6'
taxonomy_15_first_letter_upper: '6'
taxonomy_15_length_1: '6'
taxonomy_15_length_2: '60'
taxonomy_15_length_3: '600'
taxonomy_15_length_4: '6000'
taxonomy_15_length_5: '6000'
taxonomy_15_upper: '6000'
taxonomy_15_upper_length_1: '6'
taxonomy_15_upper_length_2: '60'
taxonomy_15_upper_length_3: '600'
taxonomy_15_upper_length_4: '6000'
taxonomy_15_upper_length_5: '6000'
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
taxonomy_5: feather
taxonomy_5_capital: Feather
taxonomy_5_first_letter: f
taxonomy_5_first_letter_upper: F
taxonomy_5_length_1: f
taxonomy_5_length_2: fe
taxonomy_5_length_3: fea
taxonomy_5_length_4: feat
taxonomy_5_length_5: feath
taxonomy_5_upper: FEATHER
taxonomy_5_upper_length_1: F
taxonomy_5_upper_length_2: FE
taxonomy_5_upper_length_3: FEA
taxonomy_5_upper_length_4: FEAT
taxonomy_5_upper_length_5: FEATH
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
taxonomy_8: 22_86_mm_width_50_8_mm_height
taxonomy_8_capital: 22.86 mm Width 50 8 mm Height
taxonomy_8_first_letter: '2'
taxonomy_8_first_letter_upper: '2'
taxonomy_8_length_1: '2'
taxonomy_8_length_2: '22'
taxonomy_8_length_3: '22_'
taxonomy_8_length_4: '22_8'
taxonomy_8_length_5: '22_86'
taxonomy_8_upper: 22_86_MM_WIDTH_50_8_MM_HEIGHT
taxonomy_8_upper_length_1: '2'
taxonomy_8_upper_length_2: '22'
taxonomy_8_upper_length_3: '22_'
taxonomy_8_upper_length_4: '22_8'
taxonomy_8_upper_length_5: '22_86'
taxonomy_9: hstx
taxonomy_9_capital: Hstx
taxonomy_9_first_letter: h
taxonomy_9_first_letter_upper: H
taxonomy_9_length_1: h
taxonomy_9_length_2: hs
taxonomy_9_length_3: hst
taxonomy_9_length_4: hstx
taxonomy_9_length_5: hstx
taxonomy_9_upper: HSTX
taxonomy_9_upper_length_1: H
taxonomy_9_upper_length_2: HS
taxonomy_9_upper_length_3: HST
taxonomy_9_upper_length_4: HSTX
taxonomy_9_upper_length_5: HSTX
type_1: microcontroller
type_2: rp2350a
type_3: feather
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
