<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17 8 Mm Width 21 Mm Height Seeed Studio 102010550

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17 8 Mm Width 21 Mm Height Seeed Studio 102010550. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550 |
| md5_6 | 1024e9 |
| md5_6_alpha | modl |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2350a |
| taxonomy_5 | xiao |
| taxonomy_7 | without_headers |
| taxonomy_8 | 17_8_mm_width_21_mm_height |
| taxonomy_14 | seeed_studio |
| taxonomy_15 | 102010550 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: without_headers
bip_39_2_word_array:
- awake
- chef
bip_39_2_word_no_space: awakechef
bip_39_2_word_space: awake chef
bip_39_2_word_underscore: awake_chef
bip_39_3_word_array:
- awake
- chef
- hill
bip_39_3_word_no_space: awakechefhill
bip_39_3_word_space: awake chef hill
bip_39_3_word_underscore: awake_chef_hill
bip_39_full_array:
- awake
- chef
- hill
- angry
- surface
- barely
- mutual
- work
- great
- dawn
- dirt
- digital
bip_39_full_no_space: awakechefhillangrysurfacebarelymutualworkgreatdawndirtdigital
bip_39_full_space: awake chef hill angry surface barely mutual work great dawn dirt
  digital
bip_39_full_underscore: awake_chef_hill_angry_surface_barely_mutual_work_great_dawn_dirt_digital
breakout_description: 17_8_mm_width_21_mm_height
breakout_pcb_height: 20.955
breakout_pcb_width: 17.78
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
  TP1:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP1
    contact_count: 1
    source_id: cad
  TP10:
    cad_footprint: Misc:TP-80X40MIL
    cad_reference: TP10
    contact_count: 1
    source_id: cad
  TP11:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP11
    contact_count: 1
    source_id: cad
  TP12:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP12
    contact_count: 1
    source_id: cad
  TP13:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP13
    contact_count: 1
    source_id: cad
  TP14:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP14
    contact_count: 1
    source_id: cad
  TP15:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP15
    contact_count: 1
    source_id: cad
  TP16:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP16
    contact_count: 1
    source_id: cad
  TP2:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP2
    contact_count: 1
    source_id: cad
  TP3:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP3
    contact_count: 1
    source_id: cad
  TP4:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP4
    contact_count: 1
    source_id: cad
  TP5:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP5
    contact_count: 1
    source_id: cad
  TP6:
    cad_footprint: Misc:TP-D45MIL
    cad_reference: TP6
    contact_count: 1
    source_id: cad
  TP7:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP7
    contact_count: 1
    source_id: cad
  TP8:
    cad_footprint: Misc:TP-1.6MM-ROUND
    cad_reference: TP8
    contact_count: 1
    source_id: cad
  TP9:
    cad_footprint: Misc:TP-80X40MIL
    cad_reference: TP9
    contact_count: 1
    source_id: cad
  U2:
    cad_footprint: Module:MOUDLE14P-XIAO-HALF-HOLE
    cad_reference: U2
    contact_count: 14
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
      - TP14_1
      sda:
      - TP13_1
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
    variant: seeed_xiao_rp2350
    variant_scope: board_variant
  i2c_secondary:
    api: Wire1
    basis: framework_defaults
    framework: arduino-pico
    notes: []
    peripheral: i2c1
    pin_keys:
      scl:
      - U2_6
      sda:
      - U2_5
    protocol: i2c
    scl_gpio: 7
    sda_gpio: 6
    signal_status:
      scl: mapped
      sda: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_i2c
    status: documented
    variant: seeed_xiao_rp2350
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
      - U2_10
      mosi:
      - U2_11
      sck:
      - U2_9
      ss:
      - U2_4
    protocol: spi
    sck_gpio: 2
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
    variant: seeed_xiao_rp2350
    variant_scope: board_variant
  spi_secondary:
    api: SPI1
    basis: framework_defaults
    framework: arduino-pico
    miso_gpio: 12
    mosi_gpio: 11
    notes:
    - ss is the framework chip-select alias/default, not an automatically asserted
      CS. Select and drive CS as required by the peripheral and library.
    peripheral: spi1
    pin_keys:
      miso:
      - TP8_1
      mosi:
      - TP7_1
      sck:
      - TP11_1
      ss:
      - TP12_1
    protocol: spi
    sck_gpio: 10
    signal_status:
      miso: mapped
      mosi: mapped
      sck: mapped
      ss: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_spi
    ss_gpio: 9
    status: documented
    variant: seeed_xiao_rp2350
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
      - U2_8
      tx:
      - U2_7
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
    variant: seeed_xiao_rp2350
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
      - TP16_1
      tx:
      - TP15_1
    protocol: uart
    rx_gpio: 21
    signal_status:
      rx: mapped
      tx: mapped
    source_ids:
    - interface_variant
    - interface_board_selection
    - interface_runtime_uart
    status: documented
    tx_gpio: 20
    variant: seeed_xiao_rp2350
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: bed8b17bd056ba18fd7b03fa5988dade7bf218c2c2f01d94a42b43be9e059d22
dimensions_mm:
  assembled_height: null
  height: 20.955
  pcb_thickness: 1.6
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  width: 17.78
directory: parts/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
electrical:
  gpio_5v_tolerant: false
  logic_voltage_v: 3.3
  usb_connector: usb_c
form_factor: xiao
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
  - 9
  - 10
  - 11
  - 12
  - 16
  - 17
  - 20
  - 21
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
  - 9
  - 10
  - 11
  - 12
  - 16
  - 17
  - 20
  - 21
  - 26
  - 27
  - 28
id: electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
id_no_class: electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
id_no_size: electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
id_no_type: electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2350a_xiao_17_8_mm_width_21_mm_height_14_pin_seeed_studio_102010550
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
manufacturer: seeed_studio
md5: 1024e9ae847da225248fec6626fcfa9e
md5_10: 1024e9ae84
md5_10_upper: 1024E9AE84
md5_5: 1024e
md5_5_upper: 1024E
md5_6: 1024e9
md5_6_alpha: modl
md5_6_alpha_upper: MODL
md5_6_upper: 1024E9
memory:
  external_flash_bytes: 2097152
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
  board_revision: Seeed Studio XIAO RP2350 v1.0 carrier, as supplied in the official
    XIAO_RP2350_v1.0_SCH&PCB_240626.zip archive; the product page links this exact
    CAD archive and the v1.0 dimension DXF.
  board_size:
  - 17.78
  - 20.955
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'Seeed Studio official dimension DXF v1.0 uses $INSUNITS=4 (mm). In
    layer XIAORP2350-EDGE_CUTS_GBR, the complete rounded board perimeter spans raw
    CAD X=92.3966525931..113.3516525931 mm (20.955 mm) and raw CAD Y=-88.5547691833..-70.7747691833
    mm (17.78 mm), corroborated by the DXF dimension entities reading 20.955 and 17.78.
    The drawing puts the USB connector on the +raw-X edge. To match the seeded top-view
    convention (USB at +Y), apply a counter-clockwise quarter-turn: x_canonical=-(Y_raw-(-79.6647691833));
    y_canonical=X_raw-102.8741525931. This maps raw +X to canonical +Y, swaps the
    bounding dimensions to width=17.78 and height=20.955, and centres the PCB bounding
    box. The complete manufacturer KiCad board from the linked v1.0 archive was reviewed
    for every drill definition: the 0.70/0.85/0.889 mm drills belong to U2 castellated/header
    and debug contacts; the two 1.5 x 0.6 mm oval drills and two 0.65 mm NPTH drills
    belong to USB1 shell/connector anchoring. These are electrical/interface/connector
    features, not board mounting holes. The DXF contains no separate mounting-hole
    callout or unassigned mechanical bore. Therefore the manufacturer carrier evidence
    supports an empty board mounting pattern.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: The Seeed Studio product page names XIAO RP2350 and links the
    v1.0 SCH&PCB archive and XIAO RP2350 dimension DXF. The archived project filename
    is XIAO_RP2350_v1.0 PCB, and its SHA-256 matches the seeded archive evidence.
    Product order code is 102010550 per this catalogue record.
  mounting_holes: []
  record_sha256: 30c2e65f494e373fd8db5686ec898560dd1d7987408eb8df25fc18392dcc5cb8
  research_file: source_file/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 79336
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/seeed_product.html
    locator: Seeed Studio XIAO RP2350 product identity and published dimensions; page
      links exact v1.0 SCH&PCB archive and v1.0 dimension DXF
    registered_at: '2026-11-06T16:30:43+00:00'
    sha256: 6687c5051e9bdb3bfa71d20c306d900c2b4b7d307c1f7363b5da134b7fd2f125
    url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
  - bytes: 1145969
    id: archive
    kind: manufacturer_cad
    local_file: reference/design.zip
    locator: Official Seeed archive linked from product page; contains XIAO_RP2350_v1.0
      PCB and schematic; local bytes SHA-256 verified against seeded archive
    registered_at: '2026-11-06T16:30:43+00:00'
    sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
    url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
  - bytes: 3679192
    id: cad
    kind: manufacturer_cad
    local_file: reference/board.kicad_pcb
    locator: Extracted complete XIAO_RP2350_v1.0 KiCad carrier from official archive;
      all footprint drill definitions and Edge.Cuts geometry reviewed
    registered_at: '2026-11-06T16:30:44+00:00'
    sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
    url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
  - bytes: 1418153
    id: drawing
    kind: manufacturer_drawing
    local_file: mounting_evidence/xiao_rp2350_dimension_v1.0.dxf
    locator: Seeed Studio XIAO RP2350 dimension DXF v1.0; mm units; complete XIAORP2350-EDGE_CUTS_GBR
      outline and full mask geometry reviewed; dimension entities show 20.955 and
      17.78 mm
    registered_at: '2026-11-06T16:30:44+00:00'
    sha256: bb0d09ed2c670287d9b4f2909ed8511cf62ffd065d203cf6d749c08f94d67418
    url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO-RP2350-dimension-v1.0.dxf
  status: no_holes
name: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17 8 Mm Width
  21 Mm Height Seeed Studio 102010550
name_no_class: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17
  8 Mm Width 21 Mm Height Seeed Studio 102010550
name_no_size: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17
  8 Mm Width 21 Mm Height Seeed Studio 102010550
name_no_type: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17
  8 Mm Width 21 Mm Height Seeed Studio 102010550
name_proper: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers 17 8
  Mm Width 21 Mm Height Seeed Studio 102010550
name_readable: Seeed Studio XIAO RP2350
name_space: electronic breakout microcontroller rp2350a xiao without headers 17 8
  mm width 21 mm height seeed studio 102010550
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A XIAO WITHOUT HEADERS 17 8
  MM WIDTH 21 MM HEIGHT SEEED STUDIO 102010550
notes:
- Pin numbers and net names follow manufacturer CAD; firmware aliases such as D3 are
  not GPIO numbers. Connector pad coordinates are solder-pad centres, not mating-contact
  positions.
- Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
  Extra castellated Eagle pad numbers remain separate entries.
- Nominal XIAO outline is approximately 21 x 17.8 mm. Exact width/height here follow
  the supplied PCB revision; rounded corners and connector overhang are not bounding-box
  clearance models.
- Connector locator holes and PCB slots are not classified as screw mounting holes.
- D3 is GPIO5 and has no ADC channel; ADC GPIO29 is used internally for battery measurement.
onboard_gpio_connections:
- gpio: 0
  net_name: /04 RP2350/GPIO0{slash}D6{slash}TX0
  source_id: cad
- gpio: 1
  net_name: /04 RP2350/GPIO1{slash}D7{slash}RX0
  source_id: cad
- gpio: 2
  net_name: /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
  source_id: cad
- gpio: 3
  net_name: /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
  source_id: cad
- gpio: 4
  net_name: /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
  source_id: cad
- gpio: 5
  net_name: /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
  source_id: cad
- gpio: 6
  net_name: /04 RP2350/GPIO6{slash}D4{slash}SDA1
  source_id: cad
- gpio: 7
  net_name: /04 RP2350/GPIO7{slash}D5{slash}SCL1
  source_id: cad
- gpio: 8
  net_name: unconnected-(U4-GPIO8-Pad12)
  source_id: cad
- gpio: 9
  net_name: /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
  source_id: cad
- gpio: 10
  net_name: /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
  source_id: cad
- gpio: 11
  net_name: /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
  source_id: cad
- gpio: 12
  net_name: /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
  source_id: cad
- gpio: 13
  net_name: unconnected-(U4-GPIO13-Pad17)
  source_id: cad
- gpio: 14
  net_name: unconnected-(U4-GPIO14-Pad18)
  source_id: cad
- gpio: 15
  net_name: unconnected-(U4-GPIO15-Pad19)
  source_id: cad
- gpio: 16
  net_name: /04 RP2350/GPIO16{slash}D14{slash}SDA0
  source_id: cad
- gpio: 17
  net_name: /04 RP2350/GPIO17{slash}D13{slash}SCL0
  source_id: cad
- gpio: 18
  net_name: unconnected-(U4-GPIO18-Pad29)
  source_id: cad
- gpio: 19
  net_name: GPIO19{slash}D22{slash}BAT_ADC_EN
  source_id: cad
- gpio: 20
  net_name: /04 RP2350/GPIO20{slash}D12{slash}TX1
  source_id: cad
- gpio: 21
  net_name: /04 RP2350/GPIO21{slash}D11{slash}RX1
  source_id: cad
- gpio: 22
  net_name: /04 RP2350/GPIO22{slash}D20{slash}NEOPIX
  source_id: cad
- gpio: 23
  net_name: /04 RP2350/GPIO23{slash}D21{slash}NEO_PWR
  source_id: cad
- gpio: 24
  net_name: unconnected-(U4-GPIO24-Pad36)
  source_id: cad
- gpio: 25
  net_name: /04 RP2350/GPIO25{slash}D19{slash}LED_Y
  source_id: cad
- gpio: 26
  net_name: /04 RP2350/GPIO26{slash}D0{slash}ADC0
  source_id: cad
- gpio: 27
  net_name: /04 RP2350/GPIO27{slash}D1{slash}ADC1
  source_id: cad
- gpio: 28
  net_name: /04 RP2350/GPIO28{slash}D2{slash}ADC2
  source_id: cad
- gpio: 29
  net_name: GPIO29_ADC3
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
      breakout_description: 17_8_mm_width_21_mm_height
      breakout_pcb_height: 20.955
      breakout_pcb_width: 17.78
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
        TP1:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP1
          contact_count: 1
          source_id: cad
        TP10:
          cad_footprint: Misc:TP-80X40MIL
          cad_reference: TP10
          contact_count: 1
          source_id: cad
        TP11:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP11
          contact_count: 1
          source_id: cad
        TP12:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP12
          contact_count: 1
          source_id: cad
        TP13:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP13
          contact_count: 1
          source_id: cad
        TP14:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP14
          contact_count: 1
          source_id: cad
        TP15:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP15
          contact_count: 1
          source_id: cad
        TP16:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP16
          contact_count: 1
          source_id: cad
        TP2:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP2
          contact_count: 1
          source_id: cad
        TP3:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP3
          contact_count: 1
          source_id: cad
        TP4:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP4
          contact_count: 1
          source_id: cad
        TP5:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP5
          contact_count: 1
          source_id: cad
        TP6:
          cad_footprint: Misc:TP-D45MIL
          cad_reference: TP6
          contact_count: 1
          source_id: cad
        TP7:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP7
          contact_count: 1
          source_id: cad
        TP8:
          cad_footprint: Misc:TP-1.6MM-ROUND
          cad_reference: TP8
          contact_count: 1
          source_id: cad
        TP9:
          cad_footprint: Misc:TP-80X40MIL
          cad_reference: TP9
          contact_count: 1
          source_id: cad
        U2:
          cad_footprint: Module:MOUDLE14P-XIAO-HALF-HOLE
          cad_reference: U2
          contact_count: 14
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
            - TP14_1
            sda:
            - TP13_1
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
          variant: seeed_xiao_rp2350
          variant_scope: board_variant
        i2c_secondary:
          api: Wire1
          basis: framework_defaults
          framework: arduino-pico
          notes: []
          peripheral: i2c1
          pin_keys:
            scl:
            - U2_6
            sda:
            - U2_5
          protocol: i2c
          scl_gpio: 7
          sda_gpio: 6
          signal_status:
            scl: mapped
            sda: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_i2c
          status: documented
          variant: seeed_xiao_rp2350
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
            - U2_10
            mosi:
            - U2_11
            sck:
            - U2_9
            ss:
            - U2_4
          protocol: spi
          sck_gpio: 2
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
          variant: seeed_xiao_rp2350
          variant_scope: board_variant
        spi_secondary:
          api: SPI1
          basis: framework_defaults
          framework: arduino-pico
          miso_gpio: 12
          mosi_gpio: 11
          notes:
          - ss is the framework chip-select alias/default, not an automatically asserted
            CS. Select and drive CS as required by the peripheral and library.
          peripheral: spi1
          pin_keys:
            miso:
            - TP8_1
            mosi:
            - TP7_1
            sck:
            - TP11_1
            ss:
            - TP12_1
          protocol: spi
          sck_gpio: 10
          signal_status:
            miso: mapped
            mosi: mapped
            sck: mapped
            ss: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_spi
          ss_gpio: 9
          status: documented
          variant: seeed_xiao_rp2350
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
            - U2_8
            tx:
            - U2_7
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
          variant: seeed_xiao_rp2350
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
            - TP16_1
            tx:
            - TP15_1
          protocol: uart
          rx_gpio: 21
          signal_status:
            rx: mapped
            tx: mapped
          source_ids:
          - interface_variant
          - interface_board_selection
          - interface_runtime_uart
          status: documented
          tx_gpio: 20
          variant: seeed_xiao_rp2350
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: bed8b17bd056ba18fd7b03fa5988dade7bf218c2c2f01d94a42b43be9e059d22
      dimensions_mm:
        assembled_height: null
        height: 20.955
        pcb_thickness: 1.6
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        width: 17.78
      directory: parts\electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
      electrical:
        gpio_5v_tolerant: false
        logic_voltage_v: 3.3
        usb_connector: usb_c
      form_factor: xiao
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
        - 9
        - 10
        - 11
        - 12
        - 16
        - 17
        - 20
        - 21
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
        - 9
        - 10
        - 11
        - 12
        - 16
        - 17
        - 20
        - 21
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
      - electronic_breakout_microcontroller_rp2350a_xiao_17_8_mm_width_21_mm_height_14_pin_seeed_studio_102010550
      manufacturer: seeed_studio
      memory:
        external_flash_bytes: 2097152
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
        board_revision: Seeed Studio XIAO RP2350 v1.0 carrier, as supplied in the
          official XIAO_RP2350_v1.0_SCH&PCB_240626.zip archive; the product page links
          this exact CAD archive and the v1.0 dimension DXF.
        board_size:
        - 17.78
        - 20.955
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'Seeed Studio official dimension DXF v1.0 uses $INSUNITS=4 (mm).
          In layer XIAORP2350-EDGE_CUTS_GBR, the complete rounded board perimeter
          spans raw CAD X=92.3966525931..113.3516525931 mm (20.955 mm) and raw CAD
          Y=-88.5547691833..-70.7747691833 mm (17.78 mm), corroborated by the DXF
          dimension entities reading 20.955 and 17.78. The drawing puts the USB connector
          on the +raw-X edge. To match the seeded top-view convention (USB at +Y),
          apply a counter-clockwise quarter-turn: x_canonical=-(Y_raw-(-79.6647691833));
          y_canonical=X_raw-102.8741525931. This maps raw +X to canonical +Y, swaps
          the bounding dimensions to width=17.78 and height=20.955, and centres the
          PCB bounding box. The complete manufacturer KiCad board from the linked
          v1.0 archive was reviewed for every drill definition: the 0.70/0.85/0.889
          mm drills belong to U2 castellated/header and debug contacts; the two 1.5
          x 0.6 mm oval drills and two 0.65 mm NPTH drills belong to USB1 shell/connector
          anchoring. These are electrical/interface/connector features, not board
          mounting holes. The DXF contains no separate mounting-hole callout or unassigned
          mechanical bore. Therefore the manufacturer carrier evidence supports an
          empty board mounting pattern.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: The Seeed Studio product page names XIAO RP2350 and links
          the v1.0 SCH&PCB archive and XIAO RP2350 dimension DXF. The archived project
          filename is XIAO_RP2350_v1.0 PCB, and its SHA-256 matches the seeded archive
          evidence. Product order code is 102010550 per this catalogue record.
        mounting_holes: []
        record_sha256: 30c2e65f494e373fd8db5686ec898560dd1d7987408eb8df25fc18392dcc5cb8
        research_file: source_file/electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 79336
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/seeed_product.html
          locator: Seeed Studio XIAO RP2350 product identity and published dimensions;
            page links exact v1.0 SCH&PCB archive and v1.0 dimension DXF
          registered_at: '2026-11-06T16:30:43+00:00'
          sha256: 6687c5051e9bdb3bfa71d20c306d900c2b4b7d307c1f7363b5da134b7fd2f125
          url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
        - bytes: 1145969
          id: archive
          kind: manufacturer_cad
          local_file: reference/design.zip
          locator: Official Seeed archive linked from product page; contains XIAO_RP2350_v1.0
            PCB and schematic; local bytes SHA-256 verified against seeded archive
          registered_at: '2026-11-06T16:30:43+00:00'
          sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
          url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
        - bytes: 3679192
          id: cad
          kind: manufacturer_cad
          local_file: reference/board.kicad_pcb
          locator: Extracted complete XIAO_RP2350_v1.0 KiCad carrier from official
            archive; all footprint drill definitions and Edge.Cuts geometry reviewed
          registered_at: '2026-11-06T16:30:44+00:00'
          sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
          url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
        - bytes: 1418153
          id: drawing
          kind: manufacturer_drawing
          local_file: mounting_evidence/xiao_rp2350_dimension_v1.0.dxf
          locator: Seeed Studio XIAO RP2350 dimension DXF v1.0; mm units; complete
            XIAORP2350-EDGE_CUTS_GBR outline and full mask geometry reviewed; dimension
            entities show 20.955 and 17.78 mm
          registered_at: '2026-11-06T16:30:44+00:00'
          sha256: bb0d09ed2c670287d9b4f2909ed8511cf62ffd065d203cf6d749c08f94d67418
          url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO-RP2350-dimension-v1.0.dxf
        status: no_holes
      name: electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
      name_proper: Electronic Breakout Microcontroller Rp2350A Xiao Without Headers
        17 8 Mm Width 21 Mm Height Seeed Studio 102010550
      name_readable: Seeed Studio XIAO RP2350
      name_space: electronic breakout microcontroller rp2350a xiao without headers
        17 8 mm width 21 mm height seeed studio 102010550
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2350A XIAO WITHOUT HEADERS
        17 8 MM WIDTH 21 MM HEIGHT SEEED STUDIO 102010550
      notes:
      - Pin numbers and net names follow manufacturer CAD; firmware aliases such as
        D3 are not GPIO numbers. Connector pad coordinates are solder-pad centres,
        not mating-contact positions.
      - Physical contacts sharing a KiCad pad number are grouped under physical_contacts.
        Extra castellated Eagle pad numbers remain separate entries.
      - Nominal XIAO outline is approximately 21 x 17.8 mm. Exact width/height here
        follow the supplied PCB revision; rounded corners and connector overhang are
        not bounding-box clearance models.
      - Connector locator holes and PCB slots are not classified as screw mounting
        holes.
      - D3 is GPIO5 and has no ADC channel; ADC GPIO29 is used internally for battery
        measurement.
      onboard_gpio_connections:
      - gpio: 0
        net_name: /04 RP2350/GPIO0{slash}D6{slash}TX0
        source_id: cad
      - gpio: 1
        net_name: /04 RP2350/GPIO1{slash}D7{slash}RX0
        source_id: cad
      - gpio: 2
        net_name: /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
        source_id: cad
      - gpio: 3
        net_name: /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
        source_id: cad
      - gpio: 4
        net_name: /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
        source_id: cad
      - gpio: 5
        net_name: /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
        source_id: cad
      - gpio: 6
        net_name: /04 RP2350/GPIO6{slash}D4{slash}SDA1
        source_id: cad
      - gpio: 7
        net_name: /04 RP2350/GPIO7{slash}D5{slash}SCL1
        source_id: cad
      - gpio: 8
        net_name: unconnected-(U4-GPIO8-Pad12)
        source_id: cad
      - gpio: 9
        net_name: /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
        source_id: cad
      - gpio: 10
        net_name: /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
        source_id: cad
      - gpio: 11
        net_name: /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
        source_id: cad
      - gpio: 12
        net_name: /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
        source_id: cad
      - gpio: 13
        net_name: unconnected-(U4-GPIO13-Pad17)
        source_id: cad
      - gpio: 14
        net_name: unconnected-(U4-GPIO14-Pad18)
        source_id: cad
      - gpio: 15
        net_name: unconnected-(U4-GPIO15-Pad19)
        source_id: cad
      - gpio: 16
        net_name: /04 RP2350/GPIO16{slash}D14{slash}SDA0
        source_id: cad
      - gpio: 17
        net_name: /04 RP2350/GPIO17{slash}D13{slash}SCL0
        source_id: cad
      - gpio: 18
        net_name: unconnected-(U4-GPIO18-Pad29)
        source_id: cad
      - gpio: 19
        net_name: GPIO19{slash}D22{slash}BAT_ADC_EN
        source_id: cad
      - gpio: 20
        net_name: /04 RP2350/GPIO20{slash}D12{slash}TX1
        source_id: cad
      - gpio: 21
        net_name: /04 RP2350/GPIO21{slash}D11{slash}RX1
        source_id: cad
      - gpio: 22
        net_name: /04 RP2350/GPIO22{slash}D20{slash}NEOPIX
        source_id: cad
      - gpio: 23
        net_name: /04 RP2350/GPIO23{slash}D21{slash}NEO_PWR
        source_id: cad
      - gpio: 24
        net_name: unconnected-(U4-GPIO24-Pad36)
        source_id: cad
      - gpio: 25
        net_name: /04 RP2350/GPIO25{slash}D19{slash}LED_Y
        source_id: cad
      - gpio: 26
        net_name: /04 RP2350/GPIO26{slash}D0{slash}ADC0
        source_id: cad
      - gpio: 27
        net_name: /04 RP2350/GPIO27{slash}D1{slash}ADC1
        source_id: cad
      - gpio: 28
        net_name: /04 RP2350/GPIO28{slash}D2{slash}ADC2
        source_id: cad
      - gpio: 29
        net_name: GPIO29_ADC3
        source_id: cad
      oobb_details: []
      part_number: '102010550'
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
      pinout_status: documented_contact_inventory
      pins:
        TP10_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP10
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
            side: bottom
            source_id: cad
            x_mm: 0.999
            y_mm: -5.0362
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 0.999
          y_mm: -5.0362
        TP11_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '14'
          connector: TP11
          default_interface_roles:
          - interface: spi_secondary
            signal: sck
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
          name: GPIO10/D17/SPI1_SCK
          net_name: /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -5.151
            y_mm: 1.2105
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -5.151
          y_mm: 1.2105
        TP12_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '13'
          connector: TP12
          default_interface_roles:
          - interface: spi_secondary
            signal: ss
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
          name: GPIO9/D18/SPI1_CS
          net_name: /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -5.151
            y_mm: 3.7505
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -5.151
          y_mm: 3.7505
        TP13_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO16{slash}D14{slash}SDA0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '27'
          connector: TP13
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
          name: GPIO16/D14/SDA0
          net_name: /04 RP2350/GPIO16{slash}D14{slash}SDA0
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 5.009
            y_mm: -3.8695
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 5.009
          y_mm: -3.8695
        TP14_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO17{slash}D13{slash}SCL0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '28'
          connector: TP14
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
          name: GPIO17/D13/SCL0
          net_name: /04 RP2350/GPIO17{slash}D13{slash}SCL0
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 5.009
            y_mm: -1.3295
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 5.009
          y_mm: -1.3295
        TP15_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO20{slash}D12{slash}TX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '32'
          connector: TP15
          default_interface_roles:
          - interface: uart_secondary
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
          name: GPIO20/D12/TX1
          net_name: /04 RP2350/GPIO20{slash}D12{slash}TX1
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 5.009
            y_mm: 1.2105
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 5.009
          y_mm: 1.2105
        TP16_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO21{slash}D11{slash}RX1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '33'
          connector: TP16
          default_interface_roles:
          - interface: uart_secondary
            signal: rx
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
          name: GPIO21/D11/RX1
          net_name: /04 RP2350/GPIO21{slash}D11{slash}RX1
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 5.009
            y_mm: 3.7505
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 5.009
          y_mm: 3.7505
        TP1_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +3V3
          gpio: null
          name: +3V3
          net_name: +3V3
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.2666
            y_mm: 3.502
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 1.2666
          y_mm: 3.502
        TP2_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - QSPI_SS
          gpio: null
          name: QSPI_SS
          net_name: /04 RP2350/QSPI_SS
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.2734
            y_mm: 3.502
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -1.2734
          y_mm: 3.502
        TP3_1:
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
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.2666
            y_mm: 6.042
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 1.2666
          y_mm: 6.042
        TP4_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: TP4
          default_interface_roles: []
          direction: not_applicable
          functions:
          - RUN
          gpio: null
          name: RUN
          net_name: /04 RP2350/RUN
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.2734
            y_mm: 6.042
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -1.2734
          y_mm: 6.042
        TP5_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '24'
          connector: TP5
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDCLK
          gpio: null
          name: SWDCLK
          net_name: /04 RP2350/SWDCLK
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.2666
            y_mm: 8.582
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 1.2666
          y_mm: 8.582
        TP6_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '25'
          connector: TP6
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDIO
          gpio: null
          name: SWDIO
          net_name: /04 RP2350/SWDIO
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.2734
            y_mm: 8.582
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -1.2734
          y_mm: 8.582
        TP7_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '15'
          connector: TP7
          default_interface_roles:
          - interface: spi_secondary
            signal: mosi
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
          name: GPIO11/D15/SPI1_MOSI
          net_name: /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -5.151
            y_mm: -3.8695
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -5.151
          y_mm: -3.8695
        TP8_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '16'
          connector: TP8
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
          name: GPIO12/D16/SPI1_MISO
          net_name: /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -5.151
            y_mm: -1.3295
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -5.151
          y_mm: -1.3295
        TP9_1:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP9
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBAT
          gpio: null
          name: VBAT
          net_name: VBAT
          number: '1'
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.001
            y_mm: -5.0362
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: -1.001
          y_mm: -5.0362
        U2_1:
          adc_channel: 0
          adc_unit: 0
          aliases:
          - /04 RP2350/GPIO26{slash}D0{slash}ADC0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: U2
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
          name: GPIO26/D0/ADC0
          net_name: /04 RP2350/GPIO26{slash}D0{slash}ADC0
          number: '1'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 7.5565
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.278
            y_mm: 7.5565
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.278
            y_mm: 7.5565
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 7.5565
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 7.5565
        U2_10:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '7'
          connector: U2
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
          name: GPIO4/D9/SPI0_MISO
          net_name: /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
          number: '10'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -2.6035
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.278
            y_mm: -2.6035
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.278
            y_mm: -2.6035
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -2.6035
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -2.6035
        U2_11:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: U2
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
          name: GPIO3/D10/SPI0_MOSI
          net_name: /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
          number: '11'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -0.0635
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.278
            y_mm: -0.0635
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.278
            y_mm: -0.0635
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -0.0635
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -0.0635
        U2_12:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: U2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - +3V3
          gpio: null
          name: +3V3
          net_name: +3V3
          number: '12'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 2.4765
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.278
            y_mm: 2.4765
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.278
            y_mm: 2.4765
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 2.4765
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 2.4765
        U2_13:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: U2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: '13'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 5.0165
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.337
            y_mm: 5.0165
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.337
            y_mm: 5.0165
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 5.0165
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 7.62
          y_mm: 5.0165
        U2_14:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: U2
          default_interface_roles: []
          direction: not_applicable
          functions:
          - VBUS
          gpio: null
          name: VBUS
          net_name: VBUS
          number: '14'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 7.5565
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.278
            y_mm: 7.5565
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.278
            y_mm: 7.5565
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 7.5565
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 7.5565
        U2_2:
          adc_channel: 1
          adc_unit: 0
          aliases:
          - /04 RP2350/GPIO27{slash}D1{slash}ADC1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: U2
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
          name: GPIO27/D1/ADC1
          net_name: /04 RP2350/GPIO27{slash}D1{slash}ADC1
          number: '2'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 5.0165
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.337
            y_mm: 5.0165
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.337
            y_mm: 5.0165
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 5.0165
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 5.0165
        U2_3:
          adc_channel: 2
          adc_unit: 0
          aliases:
          - /04 RP2350/GPIO28{slash}D2{slash}ADC2
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '42'
          connector: U2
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
          name: GPIO28/D2/ADC2
          net_name: /04 RP2350/GPIO28{slash}D2{slash}ADC2
          number: '3'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 2.4765
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.278
            y_mm: 2.4765
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.278
            y_mm: 2.4765
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 2.4765
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 2.4765
        U2_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: U2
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
          gpio: 5
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO5/D3/SPI0_CS
          net_name: /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
          number: '4'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -0.0635
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.278
            y_mm: -0.0635
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.278
            y_mm: -0.0635
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -0.0635
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -0.0635
        U2_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO6{slash}D4{slash}SDA1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: U2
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
          gpio: 6
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO6/D4/SDA1
          net_name: /04 RP2350/GPIO6{slash}D4{slash}SDA1
          number: '5'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -2.6035
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.278
            y_mm: -2.6035
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.278
            y_mm: -2.6035
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -2.6035
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -2.6035
        U2_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO7{slash}D5{slash}SCL1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '10'
          connector: U2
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
          gpio: 7
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO7/D5/SCL1
          net_name: /04 RP2350/GPIO7{slash}D5{slash}SCL1
          number: '6'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -5.1435
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.337
            y_mm: -5.1435
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.337
            y_mm: -5.1435
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -5.1435
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -5.1435
        U2_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO0{slash}D6{slash}TX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '2'
          connector: U2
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
          name: GPIO0/D6/TX0
          net_name: /04 RP2350/GPIO0{slash}D6{slash}TX0
          number: '7'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -7.6835
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: -8.278
            y_mm: -7.6835
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -8.278
            y_mm: -7.6835
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -7.6835
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -7.6835
        U2_8:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO1{slash}D7{slash}RX0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '3'
          connector: U2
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
          name: GPIO1/D7/RX0
          net_name: /04 RP2350/GPIO1{slash}D7{slash}RX0
          number: '8'
          physical_contacts:
          - drill_mm: 0.889
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -7.6835
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.278
            y_mm: -7.6835
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.278
            y_mm: -7.6835
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -7.6835
          primary_drill_mm: 0.889
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -7.6835
        U2_9:
          adc_channel: null
          adc_unit: null
          aliases:
          - /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '4'
          connector: U2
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
          gpio: 2
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: GPIO2/D8/SPI0_SCK
          net_name: /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
          number: '9'
          physical_contacts:
          - drill_mm: 0.85
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -5.1435
          - drill_mm: null
            kind: smd
            side: top
            source_id: cad
            x_mm: 8.337
            y_mm: -5.1435
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 8.337
            y_mm: -5.1435
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -5.1435
          primary_drill_mm: 0.85
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -5.1435
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: cad
        local_file: reference/board.kicad_pcb
        scope: PCB outline, pad locations and nets; RP2040 v1.3 / RP2350 v1.0
        sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
        title: Seeed Studio XIAO RP2350 KiCad board
        url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH&PCB_240626.zip
      - accessed: '2026-10-20'
        id: archive
        local_file: reference/design.zip
        scope: Original complete manufacturer design including hierarchical schematics
        sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
        title: Seeed Studio XIAO RP2350 original schematic and PCB archive
        url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH&PCB_240626.zip
      - accessed: '2026-10-20'
        id: product
        scope: Chip, flash, published pin aliases and board features
        title: Seeed Studio XIAO RP2350 getting started
        url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_seeed_xiao_rp2350.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: a6d7e1e4e6b476546817eb6d81b4ce78b6188b8eb8d76c4b7f36c6c66aca50da
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/seeed_xiao_rp2350/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: a800a5c1ffc6e7e4714000c82cccf291f3a4983f0b457c2a84b5e7923c451001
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
      - bytes: 79336
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/seeed_product.html
        locator: Seeed Studio XIAO RP2350 product identity and published dimensions;
          page links exact v1.0 SCH&PCB archive and v1.0 dimension DXF
        registered_at: '2026-11-06T16:30:43+00:00'
        sha256: 6687c5051e9bdb3bfa71d20c306d900c2b4b7d307c1f7363b5da134b7fd2f125
        url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
      - bytes: 1145969
        id: mounting_archive
        kind: manufacturer_cad
        local_file: reference/design.zip
        locator: Official Seeed archive linked from product page; contains XIAO_RP2350_v1.0
          PCB and schematic; local bytes SHA-256 verified against seeded archive
        registered_at: '2026-11-06T16:30:43+00:00'
        sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
        url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
      - bytes: 3679192
        id: mounting_cad
        kind: manufacturer_cad
        local_file: reference/board.kicad_pcb
        locator: Extracted complete XIAO_RP2350_v1.0 KiCad carrier from official archive;
          all footprint drill definitions and Edge.Cuts geometry reviewed
        registered_at: '2026-11-06T16:30:44+00:00'
        sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
        url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
      - bytes: 1418153
        id: mounting_drawing
        kind: manufacturer_drawing
        local_file: mounting_evidence/xiao_rp2350_dimension_v1.0.dxf
        locator: Seeed Studio XIAO RP2350 dimension DXF v1.0; mm units; complete XIAORP2350-EDGE_CUTS_GBR
          outline and full mask geometry reviewed; dimension entities show 20.955
          and 17.78 mm
        registered_at: '2026-11-06T16:30:44+00:00'
        sha256: bb0d09ed2c670287d9b4f2909ed8511cf62ffd065d203cf6d749c08f94d67418
        url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO-RP2350-dimension-v1.0.dxf
      svg_details:
        height: 20.955
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.78
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: seeed_studio
      taxonomy_15: '102010550'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2350a
      taxonomy_5: xiao
      taxonomy_6: ''
      taxonomy_7: without_headers
      taxonomy_8: 17_8_mm_width_21_mm_height
      taxonomy_9: ''
      type_1: microcontroller
      type_2: rp2350a
      type_3: xiao
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2350a_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010550
part_number: '102010550'
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
pinout_status: documented_contact_inventory
pins:
  TP10_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP10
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
      side: bottom
      source_id: cad
      x_mm: 0.999
      y_mm: -5.0362
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 0.999
    y_mm: -5.0362
  TP11_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '14'
    connector: TP11
    default_interface_roles:
    - interface: spi_secondary
      signal: sck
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
    name: GPIO10/D17/SPI1_SCK
    net_name: /04 RP2350/GPIO10{slash}D17{slash}SPI1_SCK
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -5.151
      y_mm: 1.2105
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -5.151
    y_mm: 1.2105
  TP12_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '13'
    connector: TP12
    default_interface_roles:
    - interface: spi_secondary
      signal: ss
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
    name: GPIO9/D18/SPI1_CS
    net_name: /04 RP2350/GPIO9{slash}D18{slash}SPI1_CS
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -5.151
      y_mm: 3.7505
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -5.151
    y_mm: 3.7505
  TP13_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO16{slash}D14{slash}SDA0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '27'
    connector: TP13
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
    name: GPIO16/D14/SDA0
    net_name: /04 RP2350/GPIO16{slash}D14{slash}SDA0
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 5.009
      y_mm: -3.8695
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 5.009
    y_mm: -3.8695
  TP14_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO17{slash}D13{slash}SCL0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '28'
    connector: TP14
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
    name: GPIO17/D13/SCL0
    net_name: /04 RP2350/GPIO17{slash}D13{slash}SCL0
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 5.009
      y_mm: -1.3295
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 5.009
    y_mm: -1.3295
  TP15_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO20{slash}D12{slash}TX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '32'
    connector: TP15
    default_interface_roles:
    - interface: uart_secondary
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
    name: GPIO20/D12/TX1
    net_name: /04 RP2350/GPIO20{slash}D12{slash}TX1
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 5.009
      y_mm: 1.2105
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 5.009
    y_mm: 1.2105
  TP16_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO21{slash}D11{slash}RX1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '33'
    connector: TP16
    default_interface_roles:
    - interface: uart_secondary
      signal: rx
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
    name: GPIO21/D11/RX1
    net_name: /04 RP2350/GPIO21{slash}D11{slash}RX1
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 5.009
      y_mm: 3.7505
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 5.009
    y_mm: 3.7505
  TP1_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +3V3
    gpio: null
    name: +3V3
    net_name: +3V3
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.2666
      y_mm: 3.502
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 1.2666
    y_mm: 3.502
  TP2_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - QSPI_SS
    gpio: null
    name: QSPI_SS
    net_name: /04 RP2350/QSPI_SS
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.2734
      y_mm: 3.502
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -1.2734
    y_mm: 3.502
  TP3_1:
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
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.2666
      y_mm: 6.042
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 1.2666
    y_mm: 6.042
  TP4_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: TP4
    default_interface_roles: []
    direction: not_applicable
    functions:
    - RUN
    gpio: null
    name: RUN
    net_name: /04 RP2350/RUN
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.2734
      y_mm: 6.042
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -1.2734
    y_mm: 6.042
  TP5_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '24'
    connector: TP5
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDCLK
    gpio: null
    name: SWDCLK
    net_name: /04 RP2350/SWDCLK
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.2666
      y_mm: 8.582
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 1.2666
    y_mm: 8.582
  TP6_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '25'
    connector: TP6
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDIO
    gpio: null
    name: SWDIO
    net_name: /04 RP2350/SWDIO
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.2734
      y_mm: 8.582
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -1.2734
    y_mm: 8.582
  TP7_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '15'
    connector: TP7
    default_interface_roles:
    - interface: spi_secondary
      signal: mosi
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
    name: GPIO11/D15/SPI1_MOSI
    net_name: /04 RP2350/GPIO11{slash}D15{slash}SPI1_MOSI
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -5.151
      y_mm: -3.8695
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -5.151
    y_mm: -3.8695
  TP8_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '16'
    connector: TP8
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
    name: GPIO12/D16/SPI1_MISO
    net_name: /04 RP2350/GPIO12{slash}D16{slash}SPI1_MISO
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -5.151
      y_mm: -1.3295
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -5.151
    y_mm: -1.3295
  TP9_1:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP9
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBAT
    gpio: null
    name: VBAT
    net_name: VBAT
    number: '1'
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.001
      y_mm: -5.0362
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: -1.001
    y_mm: -5.0362
  U2_1:
    adc_channel: 0
    adc_unit: 0
    aliases:
    - /04 RP2350/GPIO26{slash}D0{slash}ADC0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: U2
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
    name: GPIO26/D0/ADC0
    net_name: /04 RP2350/GPIO26{slash}D0{slash}ADC0
    number: '1'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 7.5565
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.278
      y_mm: 7.5565
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.278
      y_mm: 7.5565
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 7.5565
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 7.5565
  U2_10:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '7'
    connector: U2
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
    name: GPIO4/D9/SPI0_MISO
    net_name: /04 RP2350/GPIO4{slash}D9{slash}SPI0_MISO
    number: '10'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -2.6035
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.278
      y_mm: -2.6035
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.278
      y_mm: -2.6035
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -2.6035
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -2.6035
  U2_11:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: U2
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
    name: GPIO3/D10/SPI0_MOSI
    net_name: /04 RP2350/GPIO3{slash}D10{slash}SPI0_MOSI
    number: '11'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -0.0635
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.278
      y_mm: -0.0635
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.278
      y_mm: -0.0635
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -0.0635
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -0.0635
  U2_12:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: U2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - +3V3
    gpio: null
    name: +3V3
    net_name: +3V3
    number: '12'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 2.4765
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.278
      y_mm: 2.4765
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.278
      y_mm: 2.4765
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 2.4765
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 2.4765
  U2_13:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: U2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: '13'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 5.0165
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.337
      y_mm: 5.0165
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.337
      y_mm: 5.0165
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 5.0165
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 7.62
    y_mm: 5.0165
  U2_14:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: U2
    default_interface_roles: []
    direction: not_applicable
    functions:
    - VBUS
    gpio: null
    name: VBUS
    net_name: VBUS
    number: '14'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 7.5565
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.278
      y_mm: 7.5565
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.278
      y_mm: 7.5565
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 7.5565
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 7.5565
  U2_2:
    adc_channel: 1
    adc_unit: 0
    aliases:
    - /04 RP2350/GPIO27{slash}D1{slash}ADC1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: U2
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
    name: GPIO27/D1/ADC1
    net_name: /04 RP2350/GPIO27{slash}D1{slash}ADC1
    number: '2'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 5.0165
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.337
      y_mm: 5.0165
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.337
      y_mm: 5.0165
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 5.0165
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 5.0165
  U2_3:
    adc_channel: 2
    adc_unit: 0
    aliases:
    - /04 RP2350/GPIO28{slash}D2{slash}ADC2
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '42'
    connector: U2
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
    name: GPIO28/D2/ADC2
    net_name: /04 RP2350/GPIO28{slash}D2{slash}ADC2
    number: '3'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 2.4765
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.278
      y_mm: 2.4765
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.278
      y_mm: 2.4765
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 2.4765
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 2.4765
  U2_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: U2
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
    gpio: 5
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO5/D3/SPI0_CS
    net_name: /04 RP2350/GPIO5{slash}D3{slash}SPI0_CS
    number: '4'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -0.0635
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.278
      y_mm: -0.0635
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.278
      y_mm: -0.0635
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -0.0635
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -0.0635
  U2_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO6{slash}D4{slash}SDA1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: U2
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
    gpio: 6
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO6/D4/SDA1
    net_name: /04 RP2350/GPIO6{slash}D4{slash}SDA1
    number: '5'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -2.6035
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.278
      y_mm: -2.6035
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.278
      y_mm: -2.6035
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -2.6035
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -2.6035
  U2_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO7{slash}D5{slash}SCL1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '10'
    connector: U2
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
    gpio: 7
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO7/D5/SCL1
    net_name: /04 RP2350/GPIO7{slash}D5{slash}SCL1
    number: '6'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -5.1435
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.337
      y_mm: -5.1435
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.337
      y_mm: -5.1435
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -5.1435
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -5.1435
  U2_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO0{slash}D6{slash}TX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '2'
    connector: U2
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
    name: GPIO0/D6/TX0
    net_name: /04 RP2350/GPIO0{slash}D6{slash}TX0
    number: '7'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -7.6835
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: -8.278
      y_mm: -7.6835
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -8.278
      y_mm: -7.6835
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -7.6835
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -7.6835
  U2_8:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO1{slash}D7{slash}RX0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '3'
    connector: U2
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
    name: GPIO1/D7/RX0
    net_name: /04 RP2350/GPIO1{slash}D7{slash}RX0
    number: '8'
    physical_contacts:
    - drill_mm: 0.889
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -7.6835
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.278
      y_mm: -7.6835
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.278
      y_mm: -7.6835
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -7.6835
    primary_drill_mm: 0.889
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -7.6835
  U2_9:
    adc_channel: null
    adc_unit: null
    aliases:
    - /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '4'
    connector: U2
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
    gpio: 2
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: GPIO2/D8/SPI0_SCK
    net_name: /04 RP2350/GPIO2{slash}D8{slash}SPI0_SCK
    number: '9'
    physical_contacts:
    - drill_mm: 0.85
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -5.1435
    - drill_mm: null
      kind: smd
      side: top
      source_id: cad
      x_mm: 8.337
      y_mm: -5.1435
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 8.337
      y_mm: -5.1435
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -5.1435
    primary_drill_mm: 0.85
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -5.1435
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: cad
  local_file: reference/board.kicad_pcb
  scope: PCB outline, pad locations and nets; RP2040 v1.3 / RP2350 v1.0
  sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
  title: Seeed Studio XIAO RP2350 KiCad board
  url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH&PCB_240626.zip
- accessed: '2026-10-20'
  id: archive
  local_file: reference/design.zip
  scope: Original complete manufacturer design including hierarchical schematics
  sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
  title: Seeed Studio XIAO RP2350 original schematic and PCB archive
  url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH&PCB_240626.zip
- accessed: '2026-10-20'
  id: product
  scope: Chip, flash, published pin aliases and board features
  title: Seeed Studio XIAO RP2350 getting started
  url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_seeed_xiao_rp2350.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: a6d7e1e4e6b476546817eb6d81b4ce78b6188b8eb8d76c4b7f36c6c66aca50da
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/seeed_xiao_rp2350/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: a800a5c1ffc6e7e4714000c82cccf291f3a4983f0b457c2a84b5e7923c451001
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
- bytes: 79336
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/seeed_product.html
  locator: Seeed Studio XIAO RP2350 product identity and published dimensions; page
    links exact v1.0 SCH&PCB archive and v1.0 dimension DXF
  registered_at: '2026-11-06T16:30:43+00:00'
  sha256: 6687c5051e9bdb3bfa71d20c306d900c2b4b7d307c1f7363b5da134b7fd2f125
  url: https://wiki.seeedstudio.com/xiao_rp2350_arduino/
- bytes: 1145969
  id: mounting_archive
  kind: manufacturer_cad
  local_file: reference/design.zip
  locator: Official Seeed archive linked from product page; contains XIAO_RP2350_v1.0
    PCB and schematic; local bytes SHA-256 verified against seeded archive
  registered_at: '2026-11-06T16:30:43+00:00'
  sha256: a4e379f4ff3e31bfea1d53506241a86a171d7f36bbe65b142329ef09bf821d3c
  url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
- bytes: 3679192
  id: mounting_cad
  kind: manufacturer_cad
  local_file: reference/board.kicad_pcb
  locator: Extracted complete XIAO_RP2350_v1.0 KiCad carrier from official archive;
    all footprint drill definitions and Edge.Cuts geometry reviewed
  registered_at: '2026-11-06T16:30:44+00:00'
  sha256: f74481ce0381f8b160e49450b7bb138aa79b1182cfd1c794c790c034279de909
  url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO_RP2350_v1.0_SCH%26PCB_240626.zip
- bytes: 1418153
  id: mounting_drawing
  kind: manufacturer_drawing
  local_file: mounting_evidence/xiao_rp2350_dimension_v1.0.dxf
  locator: Seeed Studio XIAO RP2350 dimension DXF v1.0; mm units; complete XIAORP2350-EDGE_CUTS_GBR
    outline and full mask geometry reviewed; dimension entities show 20.955 and 17.78
    mm
  registered_at: '2026-11-06T16:30:44+00:00'
  sha256: bb0d09ed2c670287d9b4f2909ed8511cf62ffd065d203cf6d749c08f94d67418
  url: https://files.seeedstudio.com/wiki/XIAO-RP2350/res/XIAO-RP2350-dimension-v1.0.dxf
svg_details:
  height: 20.955
  stylesheet: microcontroller
  svg_name: microcontroller
  width: 17.78
taxonomy_1: electronic
taxonomy_10: ''
taxonomy_11: ''
taxonomy_12: ''
taxonomy_13: ''
taxonomy_14: seeed_studio
taxonomy_14_capital: Seeed Studio
taxonomy_14_first_letter: s
taxonomy_14_first_letter_upper: S
taxonomy_14_length_1: s
taxonomy_14_length_2: se
taxonomy_14_length_3: see
taxonomy_14_length_4: seee
taxonomy_14_length_5: seeed
taxonomy_14_upper: SEEED_STUDIO
taxonomy_14_upper_length_1: S
taxonomy_14_upper_length_2: SE
taxonomy_14_upper_length_3: SEE
taxonomy_14_upper_length_4: SEEE
taxonomy_14_upper_length_5: SEEED
taxonomy_15: '102010550'
taxonomy_15_capital: '102010550'
taxonomy_15_first_letter: '1'
taxonomy_15_first_letter_upper: '1'
taxonomy_15_length_1: '1'
taxonomy_15_length_2: '10'
taxonomy_15_length_3: '102'
taxonomy_15_length_4: '1020'
taxonomy_15_length_5: '10201'
taxonomy_15_upper: '102010550'
taxonomy_15_upper_length_1: '1'
taxonomy_15_upper_length_2: '10'
taxonomy_15_upper_length_3: '102'
taxonomy_15_upper_length_4: '1020'
taxonomy_15_upper_length_5: '10201'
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
taxonomy_5: xiao
taxonomy_5_capital: Xiao
taxonomy_5_first_letter: x
taxonomy_5_first_letter_upper: X
taxonomy_5_length_1: x
taxonomy_5_length_2: xi
taxonomy_5_length_3: xia
taxonomy_5_length_4: xiao
taxonomy_5_length_5: xiao
taxonomy_5_upper: XIAO
taxonomy_5_upper_length_1: X
taxonomy_5_upper_length_2: XI
taxonomy_5_upper_length_3: XIA
taxonomy_5_upper_length_4: XIAO
taxonomy_5_upper_length_5: XIAO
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
taxonomy_8: 17_8_mm_width_21_mm_height
taxonomy_8_capital: 17.8 mm Width 21 mm Height
taxonomy_8_first_letter: '1'
taxonomy_8_first_letter_upper: '1'
taxonomy_8_length_1: '1'
taxonomy_8_length_2: '17'
taxonomy_8_length_3: '17_'
taxonomy_8_length_4: '17_8'
taxonomy_8_length_5: '17_8_'
taxonomy_8_upper: 17_8_MM_WIDTH_21_MM_HEIGHT
taxonomy_8_upper_length_1: '1'
taxonomy_8_upper_length_2: '17'
taxonomy_8_upper_length_3: '17_'
taxonomy_8_upper_length_4: '17_8'
taxonomy_8_upper_length_5: '17_8_'
taxonomy_9: ''
type_1: microcontroller
type_2: rp2350a
type_3: xiao
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
