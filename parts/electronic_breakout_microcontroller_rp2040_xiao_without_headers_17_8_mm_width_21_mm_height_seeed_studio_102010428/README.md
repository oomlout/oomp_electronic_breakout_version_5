<!-- oomp-documentation:start -->
# Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8 Mm Width 21 Mm Height Seeed Studio 102010428

## Summary

OOMP catalogue record for Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8 Mm Width 21 Mm Height Seeed Studio 102010428. Use the metadata to identify this variant and the part folder to inspect its available assets.

## Details

**OOMP folder ID:** `electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428`

[Catalogue](../../README.md) · [Part metadata](working.yaml)

| Field | Value |
| --- | --- |
| id | electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428 |
| md5_6 | 6547ea |
| md5_6_alpha | 3y9ka |
| oomp_key | oomp_electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428 |
| taxonomy_1 | electronic |
| taxonomy_2 | breakout |
| taxonomy_3 | microcontroller |
| taxonomy_4 | rp2040 |
| taxonomy_5 | xiao |
| taxonomy_7 | without_headers |
| taxonomy_8 | 17_8_mm_width_21_mm_height |
| taxonomy_14 | seeed_studio |
| taxonomy_15 | 102010428 |

<details>
<summary>Full part metadata</summary>

```yaml
assembly:
  header_pitch_mm: 2.54
  header_scope: main_expansion_headers_only
  headers: without_headers
bip_39_2_word_array:
- grab
- dismiss
bip_39_2_word_no_space: grabdismiss
bip_39_2_word_space: grab dismiss
bip_39_2_word_underscore: grab_dismiss
bip_39_3_word_array:
- grab
- dismiss
- room
bip_39_3_word_no_space: grabdismissroom
bip_39_3_word_space: grab dismiss room
bip_39_3_word_underscore: grab_dismiss_room
bip_39_full_array:
- grab
- dismiss
- room
- pupil
- hold
- record
- book
- satoshi
- broccoli
- worth
- sauce
- enjoy
bip_39_full_no_space: grabdismissroompupilholdrecordbooksatoshibroccoliworthsauceenjoy
bip_39_full_space: grab dismiss room pupil hold record book satoshi broccoli worth
  sauce enjoy
bip_39_full_underscore: grab_dismiss_room_pupil_hold_record_book_satoshi_broccoli_worth_sauce_enjoy
breakout_description: 17_8_mm_width_21_mm_height
breakout_pcb_height: 21.1016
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
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:H7-HALF-HOLE-2.54
    cad_reference: J2
    contact_count: 14
    source_id: cad
  J4:
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:H7-HALF-HOLE-2.54
    cad_reference: J4
    contact_count: 14
    source_id: cad
  TP1:
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
    cad_reference: TP1
    contact_count: 1
    source_id: cad
  TP3:
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
    cad_reference: TP3
    contact_count: 1
    source_id: cad
  TP5:
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
    cad_reference: TP5
    contact_count: 1
    source_id: cad
  TP6:
    cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
    cad_reference: TP6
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
    peripheral: i2c1
    pin_keys:
      scl:
      - J2_6
      - J2_18
      sda:
      - J2_5
      - J2_17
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
    variant: seeed_xiao_rp2040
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
      - J4_3
      - J4_15
      mosi:
      - J4_4
      - J4_16
      sck:
      - J4_2
      - J4_14
      ss: []
    protocol: spi
    sck_gpio: 2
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
    variant: seeed_xiao_rp2040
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
      - J4_1
      - J4_13
      tx:
      - J2_7
      - J2_19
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
    variant: seeed_xiao_rp2040
    variant_scope: board_variant
definition_import:
  date: '2026-10-22'
  path: source_file/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428/definition.yaml
  project: oobb_electronic_microcontroller_web_based_lab
  sha256: 102d5bc5204c38c70416e38ee06b1f89597f06648965c38a22ed3953368b921a
dimensions_mm:
  assembled_height: null
  height: 21.1016
  pcb_thickness: 1.6
  scope: pcb_outline_excludes_usb_overhang
  source_id: cad
  width: 17.78
directory: parts/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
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
  - 29
  automatic_firmware_enable: false
  exposed:
  - 0
  - 1
  - 2
  - 3
  - 4
  - 6
  - 7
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
  - 6
  - 7
  - 26
  - 27
  - 28
  - 29
id: electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
id_no_class: electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
id_no_size: electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
id_no_type: electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
interface_defaults_version: 1
item_kind: breakout
lab_support:
  automatic_firmware_enable: false
  gpio_matrix_routing: false
  requires_reviewed_board_profile: true
  status: catalogue_reference_only
legacy_ids:
- electronic_breakout_microcontroller_rp2040_xiao_17_8_mm_width_21_mm_height_14_pin_seeed_studio_102010428
link_github: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
link_main: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
link_redirect: https://github.com/oomlout/oomlout_oomp_version_1_messy/tree/main/parts/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
manufacturer: seeed_studio
md5: 6547eaefd6f6c9678665fb1c7fbefe25
md5_10: 6547eaefd6
md5_10_upper: 6547EAEFD6
md5_5: 6547e
md5_5_upper: 6547E
md5_6: 6547ea
md5_6_alpha: 3y9ka
md5_6_alpha_upper: 3Y9KA
md5_6_upper: 6547EA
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
  board_revision: Seeed Studio XIAO RP2040, SKU 102010428; current manufacturer-linked
    Eagle project is v1.22. Cross-checked against the archived Seeed KiCad v1.3 project
    dated 2026-03-04; both agree on the mechanical outline and component-drill roles.
  board_size:
  - 17.78
  - 21.1016
  coordinate_system:
    origin: pcb_bounding_box_centre
    units: mm
    view: top
    x_positive: right
    y_positive: up
  derivation: 'Drawing fallback: Seeed manufacturer PDF page 3 identifies SKU 102010428
    and gives nominal board dimensions 17.8 mm wide x 21 mm high, with the USB connector
    at the top. The current official Eagle v1.22 board layer 20 gives the complete
    outline bounds x=[-10.1016, 11] mm, y=[-8.89, 8.89] mm, hence native dimensions
    21.1016 x 17.78 mm. Center native CAD origin at (0.4492, 0) mm and rotate CCW
    90 degrees: (x_top,y_top)=(-(y_native-0), x_native-0.4492); this yields canonical
    width=17.78 mm, height=21.1016 mm, top view with USB at +Y. The PDF rounds these
    to 17.8 x 21 mm. Full Eagle board has no board-level plain holes. Reviewed every
    drilled package feature: J2/J4 are 14-pin half-hole connector/header pads; USB1
    has connector retention/shell anchors; RESET and BOOT have switch retention holes;
    J1 holes are shielding-cover retention anchors. These component/connector features
    are not board mounting holes. The complete v1.3 KiCad board archive is byte-verified
    against its extracted board and agrees on dimensions and feature roles. Eagle
    helper extraction was attempted but rejects the J1 footprint because it includes
    layer-20 geometry; dimensions and all candidates were therefore reviewed from
    the registered exact CAD plus the manufacturer dimension drawing.'
  fit_status: generic_holder_not_physical_fit_tested
  identity_evidence: The official Seeed XIAO RP2040 product page distinguishes the
    standard RP2040 from the RP2040 Plus and publishes the 21 x 17.8 mm dimensions.
    Seeed SKU 102010428 is explicit on drawing page 3. The official Wiki links the
    v1.22 Eagle project, whose board file identifies XIAO RP2040 v1.22; the archived
    manufacturer KiCad project names XIAO RP2040 v1.3. Both complete CAD files describe
    this carrier and agree on the board outline.
  mounting_holes: []
  record_sha256: 72f01893fbd10c15207f9389f433d33fce11ac7e922d2f6f50d2943556da0d77
  research_file: source_file/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428/mounting.yaml
  reviewed_by: gpt-6-luna
  sources:
  - bytes: 116838
    id: cad_v1_22
    kind: manufacturer_cad
    local_file: mounting_evidence/seeed-v1.22-cad.zip
    locator: Official Seeed Wiki Open-Source Materials link; ZIP member Seeed Studio
      XIAO RP2040 v1.22.brd, complete design layer 20 Dimension and all hole/board
      objects
    registered_at: '2026-11-06T15:45:29+00:00'
    sha256: 99e7a276289315c34081080a52ad3dfbbbb7b4f2479807944d9532c6fea49824
    url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
  - bytes: 629257
    id: drawing
    kind: manufacturer_drawing
    local_file: mounting_evidence/seeed_xiao_series.pdf
    locator: 'Page 3: Seeed Studio XIAO RP2040, SKU 102010428; recommended board/land
      pattern drawing with 17.8 mm width and 21 mm height'
    registered_at: '2026-11-06T15:45:29+00:00'
    sha256: 25e9dc961719df965c81c3424111b70d127c8e8255147fad16634c8e8cdd4267
    url: https://www.seeedstudio.com/blog/wp-content/uploads/2022/08/Seeed-Studio-XIAO-Series-Package-and-PCB-Design.pdf
  - bytes: 107255
    id: product
    kind: manufacturer_product
    local_file: mounting_evidence/product.html
    locator: 'Official product page: XIAO RP2040 SKU, dimensions, RP2040 vs RP2040
      Plus identity and project resource links'
    registered_at: '2026-11-06T15:45:30+00:00'
    sha256: 08bc3920d07ea878d3d5c6684d2591c5fd24d56148079de79030f29cfcea020a
    url: https://wiki.seeedstudio.com/XIAO-RP2040/
  - bytes: 703529
    id: dxf
    kind: manufacturer_cad
    local_file: mounting_evidence/xiao-rp2040-dxf.zip
    locator: Official dimension DXF package, top.dxf and bottom.dxf full layer content;
      layers identify XIAO RP2040 v1.22; board dimensional reference and copper-pad
      context
    registered_at: '2026-11-06T15:45:30+00:00'
    sha256: e8f685ac332c8e9cbcb73623026a684bed80b46964995d7837cba6414e630306
    url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO-RP2040-DXF.zip
  - bytes: 424419
    id: cad
    kind: manufacturer_cad
    local_file: mounting_evidence/cad-v1.22/Seeed Studio XIAO RP2040 v1.22.brd
    locator: ZIP member Seeed Studio XIAO RP2040 v1.22.brd; complete board outline,
      layer 20 and full plain/component drill selection
    registered_at: '2026-11-06T15:47:46+00:00'
    sha256: b1334a00decebf82da78533b43b182102fafd587054b8cd3fada968be1cb801e
    url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
  - bytes: 481339
    id: cad_archive_v1_3
    kind: manufacturer_cad
    local_file: reference/design.zip
    locator: Archived manufacturer package; complete 202003370_XIAO_RP2040_v1.3_SCH&PCB_20260304
      KiCad project; original archive verified against extracted board bytes
    registered_at: '2026-11-06T15:48:19+00:00'
    sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
    url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
  - bytes: 1526919
    id: kicad_v1_3
    kind: manufacturer_cad
    local_file: reference/board.kicad_pcb
    locator: Archived ZIP member Seeed Studio XIAO RP2040 v1.3; full board with all
      layer and pad definitions; member bytes match extracted local board and archived
      ZIP
    registered_at: '2026-11-06T15:48:19+00:00'
    sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
    url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
  status: no_holes
name: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8 Mm Width
  21 Mm Height Seeed Studio 102010428
name_no_class: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17
  8 Mm Width 21 Mm Height Seeed Studio 102010428
name_no_size: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8
  Mm Width 21 Mm Height Seeed Studio 102010428
name_no_type: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8
  Mm Width 21 Mm Height Seeed Studio 102010428
name_proper: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers 17 8
  Mm Width 21 Mm Height Seeed Studio 102010428
name_readable: Seeed Studio XIAO RP2040
name_space: electronic breakout microcontroller rp2040 xiao without headers 17 8 mm
  width 21 mm height seeed studio 102010428
name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 XIAO WITHOUT HEADERS 17 8 MM
  WIDTH 21 MM HEIGHT SEEED STUDIO 102010428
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
onboard_gpio_connections:
- gpio: 0
  net_name: /02 SAMD21/TX
  source_id: cad
- gpio: 1
  net_name: /02 SAMD21/RX
  source_id: cad
- gpio: 2
  net_name: /02 SAMD21/SCK
  source_id: cad
- gpio: 3
  net_name: /02 SAMD21/MOSI
  source_id: cad
- gpio: 4
  net_name: /02 SAMD21/MISO
  source_id: cad
- gpio: 5
  net_name: unconnected-(U6-GPIO5-Pad7)
  source_id: cad
- gpio: 6
  net_name: /02 SAMD21/SDA
  source_id: cad
- gpio: 7
  net_name: /02 SAMD21/SCL
  source_id: cad
- gpio: 8
  net_name: unconnected-(U6-GPIO8-Pad11)
  source_id: cad
- gpio: 9
  net_name: unconnected-(U6-GPIO9-Pad12)
  source_id: cad
- gpio: 10
  net_name: unconnected-(U6-GPIO10-Pad13)
  source_id: cad
- gpio: 11
  net_name: /02 SAMD21/NEO_PWR
  source_id: cad
- gpio: 12
  net_name: /02 SAMD21/NEOPIX
  source_id: cad
- gpio: 13
  net_name: unconnected-(U6-GPIO13-Pad16)
  source_id: cad
- gpio: 14
  net_name: unconnected-(U6-GPIO14-Pad17)
  source_id: cad
- gpio: 15
  net_name: unconnected-(U6-GPIO15-Pad18)
  source_id: cad
- gpio: 16
  net_name: /02 SAMD21/IO16_RGB-G
  source_id: cad
- gpio: 17
  net_name: /02 SAMD21/IO17_RGB-R
  source_id: cad
- gpio: 18
  net_name: unconnected-(U6-GPIO18-Pad29)
  source_id: cad
- gpio: 19
  net_name: unconnected-(U6-GPIO19-Pad30)
  source_id: cad
- gpio: 20
  net_name: unconnected-(U6-GPIO20-Pad31)
  source_id: cad
- gpio: 21
  net_name: unconnected-(U6-GPIO21-Pad32)
  source_id: cad
- gpio: 22
  net_name: unconnected-(U6-GPIO22-Pad34)
  source_id: cad
- gpio: 23
  net_name: unconnected-(U6-GPIO23-Pad35)
  source_id: cad
- gpio: 24
  net_name: unconnected-(U6-GPIO24-Pad36)
  source_id: cad
- gpio: 25
  net_name: /02 SAMD21/IO25_RGB-B
  source_id: cad
- gpio: 26
  net_name: /02 SAMD21/A0
  source_id: cad
- gpio: 27
  net_name: /02 SAMD21/A1
  source_id: cad
- gpio: 28
  net_name: /02 SAMD21/A2
  source_id: cad
- gpio: 29
  net_name: /02 SAMD21/A3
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
      breakout_pcb_height: 21.1016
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
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:H7-HALF-HOLE-2.54
          cad_reference: J2
          contact_count: 14
          source_id: cad
        J4:
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:H7-HALF-HOLE-2.54
          cad_reference: J4
          contact_count: 14
          source_id: cad
        TP1:
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
          cad_reference: TP1
          contact_count: 1
          source_id: cad
        TP3:
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
          cad_reference: TP3
          contact_count: 1
          source_id: cad
        TP5:
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
          cad_reference: TP5
          contact_count: 1
          source_id: cad
        TP6:
          cad_footprint: Seeed Studio XIAO RP2040 v1.3:TP-D45MIL
          cad_reference: TP6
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
          peripheral: i2c1
          pin_keys:
            scl:
            - J2_6
            - J2_18
            sda:
            - J2_5
            - J2_17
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
          variant: seeed_xiao_rp2040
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
            - J4_3
            - J4_15
            mosi:
            - J4_4
            - J4_16
            sck:
            - J4_2
            - J4_14
            ss: []
          protocol: spi
          sck_gpio: 2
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
          variant: seeed_xiao_rp2040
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
            - J4_1
            - J4_13
            tx:
            - J2_7
            - J2_19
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
          variant: seeed_xiao_rp2040
          variant_scope: board_variant
      definition_import:
        date: '2026-10-22'
        path: source_file/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428/definition.yaml
        project: oobb_electronic_microcontroller_web_based_lab
        sha256: 102d5bc5204c38c70416e38ee06b1f89597f06648965c38a22ed3953368b921a
      dimensions_mm:
        assembled_height: null
        height: 21.1016
        pcb_thickness: 1.6
        scope: pcb_outline_excludes_usb_overhang
        source_id: cad
        width: 17.78
      directory: parts\electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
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
        - 29
        automatic_firmware_enable: false
        exposed:
        - 0
        - 1
        - 2
        - 3
        - 4
        - 6
        - 7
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
        - 6
        - 7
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
      - electronic_breakout_microcontroller_rp2040_xiao_17_8_mm_width_21_mm_height_14_pin_seeed_studio_102010428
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
        board_revision: Seeed Studio XIAO RP2040, SKU 102010428; current manufacturer-linked
          Eagle project is v1.22. Cross-checked against the archived Seeed KiCad v1.3
          project dated 2026-03-04; both agree on the mechanical outline and component-drill
          roles.
        board_size:
        - 17.78
        - 21.1016
        coordinate_system:
          origin: pcb_bounding_box_centre
          units: mm
          view: top
          x_positive: right
          y_positive: up
        derivation: 'Drawing fallback: Seeed manufacturer PDF page 3 identifies SKU
          102010428 and gives nominal board dimensions 17.8 mm wide x 21 mm high,
          with the USB connector at the top. The current official Eagle v1.22 board
          layer 20 gives the complete outline bounds x=[-10.1016, 11] mm, y=[-8.89,
          8.89] mm, hence native dimensions 21.1016 x 17.78 mm. Center native CAD
          origin at (0.4492, 0) mm and rotate CCW 90 degrees: (x_top,y_top)=(-(y_native-0),
          x_native-0.4492); this yields canonical width=17.78 mm, height=21.1016 mm,
          top view with USB at +Y. The PDF rounds these to 17.8 x 21 mm. Full Eagle
          board has no board-level plain holes. Reviewed every drilled package feature:
          J2/J4 are 14-pin half-hole connector/header pads; USB1 has connector retention/shell
          anchors; RESET and BOOT have switch retention holes; J1 holes are shielding-cover
          retention anchors. These component/connector features are not board mounting
          holes. The complete v1.3 KiCad board archive is byte-verified against its
          extracted board and agrees on dimensions and feature roles. Eagle helper
          extraction was attempted but rejects the J1 footprint because it includes
          layer-20 geometry; dimensions and all candidates were therefore reviewed
          from the registered exact CAD plus the manufacturer dimension drawing.'
        fit_status: generic_holder_not_physical_fit_tested
        identity_evidence: The official Seeed XIAO RP2040 product page distinguishes
          the standard RP2040 from the RP2040 Plus and publishes the 21 x 17.8 mm
          dimensions. Seeed SKU 102010428 is explicit on drawing page 3. The official
          Wiki links the v1.22 Eagle project, whose board file identifies XIAO RP2040
          v1.22; the archived manufacturer KiCad project names XIAO RP2040 v1.3. Both
          complete CAD files describe this carrier and agree on the board outline.
        mounting_holes: []
        record_sha256: 72f01893fbd10c15207f9389f433d33fce11ac7e922d2f6f50d2943556da0d77
        research_file: source_file/electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428/mounting.yaml
        reviewed_by: gpt-6-luna
        sources:
        - bytes: 116838
          id: cad_v1_22
          kind: manufacturer_cad
          local_file: mounting_evidence/seeed-v1.22-cad.zip
          locator: Official Seeed Wiki Open-Source Materials link; ZIP member Seeed
            Studio XIAO RP2040 v1.22.brd, complete design layer 20 Dimension and all
            hole/board objects
          registered_at: '2026-11-06T15:45:29+00:00'
          sha256: 99e7a276289315c34081080a52ad3dfbbbb7b4f2479807944d9532c6fea49824
          url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
        - bytes: 629257
          id: drawing
          kind: manufacturer_drawing
          local_file: mounting_evidence/seeed_xiao_series.pdf
          locator: 'Page 3: Seeed Studio XIAO RP2040, SKU 102010428; recommended board/land
            pattern drawing with 17.8 mm width and 21 mm height'
          registered_at: '2026-11-06T15:45:29+00:00'
          sha256: 25e9dc961719df965c81c3424111b70d127c8e8255147fad16634c8e8cdd4267
          url: https://www.seeedstudio.com/blog/wp-content/uploads/2022/08/Seeed-Studio-XIAO-Series-Package-and-PCB-Design.pdf
        - bytes: 107255
          id: product
          kind: manufacturer_product
          local_file: mounting_evidence/product.html
          locator: 'Official product page: XIAO RP2040 SKU, dimensions, RP2040 vs
            RP2040 Plus identity and project resource links'
          registered_at: '2026-11-06T15:45:30+00:00'
          sha256: 08bc3920d07ea878d3d5c6684d2591c5fd24d56148079de79030f29cfcea020a
          url: https://wiki.seeedstudio.com/XIAO-RP2040/
        - bytes: 703529
          id: dxf
          kind: manufacturer_cad
          local_file: mounting_evidence/xiao-rp2040-dxf.zip
          locator: Official dimension DXF package, top.dxf and bottom.dxf full layer
            content; layers identify XIAO RP2040 v1.22; board dimensional reference
            and copper-pad context
          registered_at: '2026-11-06T15:45:30+00:00'
          sha256: e8f685ac332c8e9cbcb73623026a684bed80b46964995d7837cba6414e630306
          url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO-RP2040-DXF.zip
        - bytes: 424419
          id: cad
          kind: manufacturer_cad
          local_file: mounting_evidence/cad-v1.22/Seeed Studio XIAO RP2040 v1.22.brd
          locator: ZIP member Seeed Studio XIAO RP2040 v1.22.brd; complete board outline,
            layer 20 and full plain/component drill selection
          registered_at: '2026-11-06T15:47:46+00:00'
          sha256: b1334a00decebf82da78533b43b182102fafd587054b8cd3fada968be1cb801e
          url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
        - bytes: 481339
          id: cad_archive_v1_3
          kind: manufacturer_cad
          local_file: reference/design.zip
          locator: Archived manufacturer package; complete 202003370_XIAO_RP2040_v1.3_SCH&PCB_20260304
            KiCad project; original archive verified against extracted board bytes
          registered_at: '2026-11-06T15:48:19+00:00'
          sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
          url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
        - bytes: 1526919
          id: kicad_v1_3
          kind: manufacturer_cad
          local_file: reference/board.kicad_pcb
          locator: Archived ZIP member Seeed Studio XIAO RP2040 v1.3; full board with
            all layer and pad definitions; member bytes match extracted local board
            and archived ZIP
          registered_at: '2026-11-06T15:48:19+00:00'
          sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
          url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
        status: no_holes
      name: electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
      name_proper: Electronic Breakout Microcontroller Rp2040 Xiao Without Headers
        17 8 Mm Width 21 Mm Height Seeed Studio 102010428
      name_readable: Seeed Studio XIAO RP2040
      name_space: electronic breakout microcontroller rp2040 xiao without headers
        17 8 mm width 21 mm height seeed studio 102010428
      name_upper: ELECTRONIC BREAKOUT MICROCONTROLLER RP2040 XIAO WITHOUT HEADERS
        17 8 MM WIDTH 21 MM HEIGHT SEEED STUDIO 102010428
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
      onboard_gpio_connections:
      - gpio: 0
        net_name: /02 SAMD21/TX
        source_id: cad
      - gpio: 1
        net_name: /02 SAMD21/RX
        source_id: cad
      - gpio: 2
        net_name: /02 SAMD21/SCK
        source_id: cad
      - gpio: 3
        net_name: /02 SAMD21/MOSI
        source_id: cad
      - gpio: 4
        net_name: /02 SAMD21/MISO
        source_id: cad
      - gpio: 5
        net_name: unconnected-(U6-GPIO5-Pad7)
        source_id: cad
      - gpio: 6
        net_name: /02 SAMD21/SDA
        source_id: cad
      - gpio: 7
        net_name: /02 SAMD21/SCL
        source_id: cad
      - gpio: 8
        net_name: unconnected-(U6-GPIO8-Pad11)
        source_id: cad
      - gpio: 9
        net_name: unconnected-(U6-GPIO9-Pad12)
        source_id: cad
      - gpio: 10
        net_name: unconnected-(U6-GPIO10-Pad13)
        source_id: cad
      - gpio: 11
        net_name: /02 SAMD21/NEO_PWR
        source_id: cad
      - gpio: 12
        net_name: /02 SAMD21/NEOPIX
        source_id: cad
      - gpio: 13
        net_name: unconnected-(U6-GPIO13-Pad16)
        source_id: cad
      - gpio: 14
        net_name: unconnected-(U6-GPIO14-Pad17)
        source_id: cad
      - gpio: 15
        net_name: unconnected-(U6-GPIO15-Pad18)
        source_id: cad
      - gpio: 16
        net_name: /02 SAMD21/IO16_RGB-G
        source_id: cad
      - gpio: 17
        net_name: /02 SAMD21/IO17_RGB-R
        source_id: cad
      - gpio: 18
        net_name: unconnected-(U6-GPIO18-Pad29)
        source_id: cad
      - gpio: 19
        net_name: unconnected-(U6-GPIO19-Pad30)
        source_id: cad
      - gpio: 20
        net_name: unconnected-(U6-GPIO20-Pad31)
        source_id: cad
      - gpio: 21
        net_name: unconnected-(U6-GPIO21-Pad32)
        source_id: cad
      - gpio: 22
        net_name: unconnected-(U6-GPIO22-Pad34)
        source_id: cad
      - gpio: 23
        net_name: unconnected-(U6-GPIO23-Pad35)
        source_id: cad
      - gpio: 24
        net_name: unconnected-(U6-GPIO24-Pad36)
        source_id: cad
      - gpio: 25
        net_name: /02 SAMD21/IO25_RGB-B
        source_id: cad
      - gpio: 26
        net_name: /02 SAMD21/A0
        source_id: cad
      - gpio: 27
        net_name: /02 SAMD21/A1
        source_id: cad
      - gpio: 28
        net_name: /02 SAMD21/A2
        source_id: cad
      - gpio: 29
        net_name: /02 SAMD21/A3
        source_id: cad
      oobb_details: []
      part_number: '102010428'
      pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
        and component pads are excluded.
      pinout_status: documented_contact_inventory
      pins:
        J2_1:
          adc_channel: 0
          adc_unit: 0
          aliases:
          - /02 SAMD21/A0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '38'
          connector: J2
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
          net_name: /02 SAMD21/A0
          number: '1'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.72
            y_mm: 7.6788
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.72
          y_mm: 7.6788
        J2_13:
          adc_channel: 0
          adc_unit: 0
          aliases:
          - /02 SAMD21/A0
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '38'
          connector: J2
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
          net_name: /02 SAMD21/A0
          number: '13'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 7.6788
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 7.6788
        J2_14:
          adc_channel: 1
          adc_unit: 0
          aliases:
          - /02 SAMD21/A1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '39'
          connector: J2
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
          net_name: /02 SAMD21/A1
          number: '14'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 5.1388
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 5.1388
        J2_15:
          adc_channel: 2
          adc_unit: 0
          aliases:
          - /02 SAMD21/A2
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: J2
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
          net_name: /02 SAMD21/A2
          number: '15'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 2.5988
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 2.5988
        J2_16:
          adc_channel: 3
          adc_unit: 0
          aliases:
          - /02 SAMD21/A3
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: J2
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
          net_name: /02 SAMD21/A3
          number: '16'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: 0.0588
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: 0.0588
        J2_17:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SDA
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: J2
          default_interface_roles:
          - interface: i2c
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
          name: SDA
          net_name: /02 SAMD21/SDA
          number: '17'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -2.4812
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -2.4812
        J2_18:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SCL
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: J2
          default_interface_roles:
          - interface: i2c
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
          name: SCL
          net_name: /02 SAMD21/SCL
          number: '18'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -5.0212
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -5.0212
        J2_19:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/TX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '2'
          connector: J2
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
          net_name: /02 SAMD21/TX
          number: '19'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -8.89
            y_mm: -7.5612
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -8.89
          y_mm: -7.5612
        J2_2:
          adc_channel: 1
          adc_unit: 0
          aliases:
          - /02 SAMD21/A1
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '39'
          connector: J2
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
          net_name: /02 SAMD21/A1
          number: '2'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 5.1388
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 5.1388
        J2_3:
          adc_channel: 2
          adc_unit: 0
          aliases:
          - /02 SAMD21/A2
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '40'
          connector: J2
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
          net_name: /02 SAMD21/A2
          number: '3'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 2.5988
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 2.5988
        J2_4:
          adc_channel: 3
          adc_unit: 0
          aliases:
          - /02 SAMD21/A3
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          - analog_input
          capability_source_id: chip_datasheet
          chip_pin_number: '41'
          connector: J2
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
          net_name: /02 SAMD21/A3
          number: '4'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: 0.0588
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          - analog
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: 0.0588
        J2_5:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SDA
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '8'
          connector: J2
          default_interface_roles:
          - interface: i2c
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
          name: SDA
          net_name: /02 SAMD21/SDA
          number: '5'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -2.4812
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -2.4812
        J2_6:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SCL
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '9'
          connector: J2
          default_interface_roles:
          - interface: i2c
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
          name: SCL
          net_name: /02 SAMD21/SCL
          number: '6'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.62
            y_mm: -5.0212
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.62
          y_mm: -5.0212
        J2_7:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/TX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '2'
          connector: J2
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
          net_name: /02 SAMD21/TX
          number: '7'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: -7.72
            y_mm: -7.5612
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: -7.72
          y_mm: -7.5612
        J4_1:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/RX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '3'
          connector: J4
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
          net_name: /02 SAMD21/RX
          number: '1'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.72
            y_mm: -7.5612
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.72
          y_mm: -7.5612
        J4_13:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/RX
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '3'
          connector: J4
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
          net_name: /02 SAMD21/RX
          number: '13'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -7.5612
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -7.5612
        J4_14:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '4'
          connector: J4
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
          name: SCK
          net_name: /02 SAMD21/SCK
          number: '14'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -5.0212
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -5.0212
        J4_15:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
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
          gpio: 4
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          net_name: /02 SAMD21/MISO
          number: '15'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: -2.4812
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: -2.4812
        J4_16:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: J4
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
          net_name: /02 SAMD21/MOSI
          number: '16'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 0.0588
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 8.89
          y_mm: 0.0588
        J4_17:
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
          - 3V3
          gpio: null
          name: 3V3
          net_name: /02 SAMD21/3V3
          number: '17'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 2.5988
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 2.5988
        J4_18:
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
          number: '18'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 5.1388
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 8.89
          y_mm: 5.1388
        J4_19:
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
          - VBUS
          gpio: null
          name: VBUS
          net_name: /02 SAMD21/VBUS
          number: '19'
          physical_contacts:
          - drill_mm: 0.7
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 8.89
            y_mm: 7.6788
          primary_drill_mm: 0.7
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 8.89
          y_mm: 7.6788
        J4_2:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/SCK
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '4'
          connector: J4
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
          name: SCK
          net_name: /02 SAMD21/SCK
          number: '2'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -5.0212
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -5.0212
        J4_3:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/MISO
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '6'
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
          gpio: 4
          input_only: false
          lab_analog_eligible: false
          logic_voltage_v: 3.3
          name: MISO
          net_name: /02 SAMD21/MISO
          number: '3'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: -2.4812
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: -2.4812
        J4_4:
          adc_channel: null
          adc_unit: null
          aliases:
          - /02 SAMD21/MOSI
          available_for_general_io: true
          capabilities:
          - gpio
          - digital_input
          - digital_output
          - pwm
          capability_source_id: chip_datasheet
          chip_pin_number: '5'
          connector: J4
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
          net_name: /02 SAMD21/MOSI
          number: '4'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 0.0588
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types:
          - digital
          source_id: cad
          surface: unspecified
          type: gpio
          x_mm: 7.62
          y_mm: 0.0588
        J4_5:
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
          - 3V3
          gpio: null
          name: 3V3
          net_name: /02 SAMD21/3V3
          number: '5'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 2.5988
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.62
          y_mm: 2.5988
        J4_6:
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
          number: '6'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.62
            y_mm: 5.1388
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 7.62
          y_mm: 5.1388
        J4_7:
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
          - VBUS
          gpio: null
          name: VBUS
          net_name: /02 SAMD21/VBUS
          number: '7'
          physical_contacts:
          - drill_mm: 0.95
            kind: thru_hole
            side: both
            source_id: cad
            x_mm: 7.72
            y_mm: 7.6788
          primary_drill_mm: 0.95
          restrictions: []
          side: both
          signal_types: []
          source_id: cad
          surface: unspecified
          type: power
          x_mm: 7.72
          y_mm: 7.6788
        TP1_T:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '26'
          connector: TP1
          default_interface_roles: []
          direction: not_applicable
          functions:
          - RUN
          gpio: null
          name: RUN
          net_name: /02 SAMD21/RUN
          number: T
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.143
            y_mm: 5.9008
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: -1.143
          y_mm: 5.9008
        TP3_T:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '24'
          connector: TP3
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDCLK
          gpio: null
          name: SWDCLK
          net_name: /02 SAMD21/SWDCLK
          number: T
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.397
            y_mm: 8.4408
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: control
          x_mm: 1.397
          y_mm: 8.4408
        TP5_T:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: '25'
          connector: TP5
          default_interface_roles: []
          direction: not_applicable
          functions:
          - SWDIO
          gpio: null
          name: SWDIO
          net_name: /02 SAMD21/SWDIO
          number: T
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: -1.143
            y_mm: 8.4408
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: debug
          x_mm: -1.143
          y_mm: 8.4408
        TP6_T:
          adc_channel: null
          adc_unit: null
          aliases: []
          available_for_general_io: false
          capabilities: []
          chip_pin_number: null
          connector: TP6
          default_interface_roles: []
          direction: not_applicable
          functions:
          - GND
          gpio: null
          name: GND
          net_name: GND
          number: T
          physical_contacts:
          - drill_mm: null
            kind: smd
            side: bottom
            source_id: cad
            x_mm: 1.397
            y_mm: 5.9008
          primary_drill_mm: 0
          restrictions: []
          side: bottom
          signal_types: []
          source_id: cad
          surface: unspecified
          type: ground
          x_mm: 1.397
          y_mm: 5.9008
      schema_version: 1
      sources:
      - accessed: '2026-10-20'
        id: cad
        local_file: reference/board.kicad_pcb
        scope: PCB outline, pad locations and nets; RP2040 v1.3 / RP2350 v1.0
        sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
        title: Seeed Studio XIAO RP2040 KiCad board
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH&PCB_20260304.zip
      - accessed: '2026-10-20'
        id: archive
        local_file: reference/design.zip
        scope: Original complete manufacturer design including hierarchical schematics
        sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
        title: Seeed Studio XIAO RP2040 original schematic and PCB archive
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH&PCB_20260304.zip
      - accessed: '2026-10-20'
        id: product
        scope: Chip, flash, published pin aliases and board features
        title: Seeed Studio XIAO RP2040 getting started
        url: https://wiki.seeedstudio.com/XIAO-RP2040/
      - accessed: '2026-10-22'
        id: chip_datasheet
        scope: GPIO mux, PWM, ADC and electrical characteristics
        title: chip_datasheet
        url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
      - id: interface_variant
        local_file: reference/interface_defaults/rp_seeed_xiao_rp2040.h
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Arduino variant pin assignments; not a physical header drawing
        sha256: 58e04b73d3b871a4e29f46f7954a1ac0d598ca056ce108cd454331a529360109
        url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/seeed_xiao_rp2040/pins_arduino.h
      - content_scope: excerpt_of_board_names_and_variant_selections
        id: interface_board_selection
        local_file: reference/interface_defaults/rp_boards.txt
        retrieved_date: '2026-10-23'
        revision: d087696645b98dce8a3df92c0afff40a3745d295
        scope: Framework board names and variant selection; generic selections remain
          explicitly scoped
        sha256: ffe7da9019bf843bdf35241a5eac04da484b2a56372343f45735ac224c1e1396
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
      - bytes: 116838
        id: mounting_cad_v1_22
        kind: manufacturer_cad
        local_file: mounting_evidence/seeed-v1.22-cad.zip
        locator: Official Seeed Wiki Open-Source Materials link; ZIP member Seeed
          Studio XIAO RP2040 v1.22.brd, complete design layer 20 Dimension and all
          hole/board objects
        registered_at: '2026-11-06T15:45:29+00:00'
        sha256: 99e7a276289315c34081080a52ad3dfbbbb7b4f2479807944d9532c6fea49824
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
      - bytes: 629257
        id: mounting_drawing
        kind: manufacturer_drawing
        local_file: mounting_evidence/seeed_xiao_series.pdf
        locator: 'Page 3: Seeed Studio XIAO RP2040, SKU 102010428; recommended board/land
          pattern drawing with 17.8 mm width and 21 mm height'
        registered_at: '2026-11-06T15:45:29+00:00'
        sha256: 25e9dc961719df965c81c3424111b70d127c8e8255147fad16634c8e8cdd4267
        url: https://www.seeedstudio.com/blog/wp-content/uploads/2022/08/Seeed-Studio-XIAO-Series-Package-and-PCB-Design.pdf
      - bytes: 107255
        id: mounting_product
        kind: manufacturer_product
        local_file: mounting_evidence/product.html
        locator: 'Official product page: XIAO RP2040 SKU, dimensions, RP2040 vs RP2040
          Plus identity and project resource links'
        registered_at: '2026-11-06T15:45:30+00:00'
        sha256: 08bc3920d07ea878d3d5c6684d2591c5fd24d56148079de79030f29cfcea020a
        url: https://wiki.seeedstudio.com/XIAO-RP2040/
      - bytes: 703529
        id: mounting_dxf
        kind: manufacturer_cad
        local_file: mounting_evidence/xiao-rp2040-dxf.zip
        locator: Official dimension DXF package, top.dxf and bottom.dxf full layer
          content; layers identify XIAO RP2040 v1.22; board dimensional reference
          and copper-pad context
        registered_at: '2026-11-06T15:45:30+00:00'
        sha256: e8f685ac332c8e9cbcb73623026a684bed80b46964995d7837cba6414e630306
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO-RP2040-DXF.zip
      - bytes: 424419
        id: mounting_cad
        kind: manufacturer_cad
        local_file: mounting_evidence/cad-v1.22/Seeed Studio XIAO RP2040 v1.22.brd
        locator: ZIP member Seeed Studio XIAO RP2040 v1.22.brd; complete board outline,
          layer 20 and full plain/component drill selection
        registered_at: '2026-11-06T15:47:46+00:00'
        sha256: b1334a00decebf82da78533b43b182102fafd587054b8cd3fada968be1cb801e
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
      - bytes: 481339
        id: mounting_cad_archive_v1_3
        kind: manufacturer_cad
        local_file: reference/design.zip
        locator: Archived manufacturer package; complete 202003370_XIAO_RP2040_v1.3_SCH&PCB_20260304
          KiCad project; original archive verified against extracted board bytes
        registered_at: '2026-11-06T15:48:19+00:00'
        sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
      - bytes: 1526919
        id: mounting_kicad_v1_3
        kind: manufacturer_cad
        local_file: reference/board.kicad_pcb
        locator: Archived ZIP member Seeed Studio XIAO RP2040 v1.3; full board with
          all layer and pad definitions; member bytes match extracted local board
          and archived ZIP
        registered_at: '2026-11-06T15:48:19+00:00'
        sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
        url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
      svg_details:
        height: 21.1016
        stylesheet: microcontroller
        svg_name: microcontroller
        width: 17.78
      taxonomy_1: electronic
      taxonomy_10: ''
      taxonomy_11: ''
      taxonomy_12: ''
      taxonomy_13: ''
      taxonomy_14: seeed_studio
      taxonomy_15: '102010428'
      taxonomy_2: breakout
      taxonomy_3: microcontroller
      taxonomy_4: rp2040
      taxonomy_5: xiao
      taxonomy_6: ''
      taxonomy_7: without_headers
      taxonomy_8: 17_8_mm_width_21_mm_height
      taxonomy_9: ''
      type_1: microcontroller
      type_2: rp2040
      type_3: xiao
      url_chat: ''
    dict_data_files: {}
    dict_data_files_exists: {}
    file_output: label_oomp.svg
    file_template: C:\gh\oomp_electronic_breakout_version_5\source_file\template_jinja\template_jinja_label_oomlout_76_2_mm_50_8_mm\working.svg.j2
    search_and_replace: []
  file_test: label_oomp.pdf
  retries_until_complete: 0
oomp_key: oomp_electronic_breakout_microcontroller_rp2040_xiao_without_headers_17_8_mm_width_21_mm_height_seeed_studio_102010428
part_number: '102010428'
pinout_scope: Listed expansion connectors and debug/test pads. USB socket contacts
  and component pads are excluded.
pinout_status: documented_contact_inventory
pins:
  J2_1:
    adc_channel: 0
    adc_unit: 0
    aliases:
    - /02 SAMD21/A0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '38'
    connector: J2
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
    net_name: /02 SAMD21/A0
    number: '1'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.72
      y_mm: 7.6788
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.72
    y_mm: 7.6788
  J2_13:
    adc_channel: 0
    adc_unit: 0
    aliases:
    - /02 SAMD21/A0
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '38'
    connector: J2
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
    net_name: /02 SAMD21/A0
    number: '13'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 7.6788
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 7.6788
  J2_14:
    adc_channel: 1
    adc_unit: 0
    aliases:
    - /02 SAMD21/A1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '39'
    connector: J2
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
    net_name: /02 SAMD21/A1
    number: '14'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 5.1388
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 5.1388
  J2_15:
    adc_channel: 2
    adc_unit: 0
    aliases:
    - /02 SAMD21/A2
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: J2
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
    net_name: /02 SAMD21/A2
    number: '15'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 2.5988
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 2.5988
  J2_16:
    adc_channel: 3
    adc_unit: 0
    aliases:
    - /02 SAMD21/A3
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: J2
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
    net_name: /02 SAMD21/A3
    number: '16'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: 0.0588
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: 0.0588
  J2_17:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SDA
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: J2
    default_interface_roles:
    - interface: i2c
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
    name: SDA
    net_name: /02 SAMD21/SDA
    number: '17'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -2.4812
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -2.4812
  J2_18:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SCL
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: J2
    default_interface_roles:
    - interface: i2c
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
    name: SCL
    net_name: /02 SAMD21/SCL
    number: '18'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -5.0212
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -5.0212
  J2_19:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/TX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '2'
    connector: J2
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
    net_name: /02 SAMD21/TX
    number: '19'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -8.89
      y_mm: -7.5612
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -8.89
    y_mm: -7.5612
  J2_2:
    adc_channel: 1
    adc_unit: 0
    aliases:
    - /02 SAMD21/A1
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '39'
    connector: J2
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
    net_name: /02 SAMD21/A1
    number: '2'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 5.1388
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 5.1388
  J2_3:
    adc_channel: 2
    adc_unit: 0
    aliases:
    - /02 SAMD21/A2
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '40'
    connector: J2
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
    net_name: /02 SAMD21/A2
    number: '3'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 2.5988
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 2.5988
  J2_4:
    adc_channel: 3
    adc_unit: 0
    aliases:
    - /02 SAMD21/A3
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    - analog_input
    capability_source_id: chip_datasheet
    chip_pin_number: '41'
    connector: J2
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
    net_name: /02 SAMD21/A3
    number: '4'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: 0.0588
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    - analog
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: 0.0588
  J2_5:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SDA
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '8'
    connector: J2
    default_interface_roles:
    - interface: i2c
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
    name: SDA
    net_name: /02 SAMD21/SDA
    number: '5'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -2.4812
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -2.4812
  J2_6:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SCL
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '9'
    connector: J2
    default_interface_roles:
    - interface: i2c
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
    name: SCL
    net_name: /02 SAMD21/SCL
    number: '6'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.62
      y_mm: -5.0212
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.62
    y_mm: -5.0212
  J2_7:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/TX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '2'
    connector: J2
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
    net_name: /02 SAMD21/TX
    number: '7'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: -7.72
      y_mm: -7.5612
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: -7.72
    y_mm: -7.5612
  J4_1:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/RX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '3'
    connector: J4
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
    net_name: /02 SAMD21/RX
    number: '1'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.72
      y_mm: -7.5612
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.72
    y_mm: -7.5612
  J4_13:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/RX
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '3'
    connector: J4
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
    net_name: /02 SAMD21/RX
    number: '13'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -7.5612
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -7.5612
  J4_14:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '4'
    connector: J4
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
    name: SCK
    net_name: /02 SAMD21/SCK
    number: '14'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -5.0212
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -5.0212
  J4_15:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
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
    gpio: 4
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    net_name: /02 SAMD21/MISO
    number: '15'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: -2.4812
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: -2.4812
  J4_16:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: J4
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
    net_name: /02 SAMD21/MOSI
    number: '16'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 0.0588
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 8.89
    y_mm: 0.0588
  J4_17:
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
    - 3V3
    gpio: null
    name: 3V3
    net_name: /02 SAMD21/3V3
    number: '17'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 2.5988
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 2.5988
  J4_18:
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
    number: '18'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 5.1388
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 8.89
    y_mm: 5.1388
  J4_19:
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
    - VBUS
    gpio: null
    name: VBUS
    net_name: /02 SAMD21/VBUS
    number: '19'
    physical_contacts:
    - drill_mm: 0.7
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 8.89
      y_mm: 7.6788
    primary_drill_mm: 0.7
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 8.89
    y_mm: 7.6788
  J4_2:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/SCK
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '4'
    connector: J4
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
    name: SCK
    net_name: /02 SAMD21/SCK
    number: '2'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -5.0212
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -5.0212
  J4_3:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/MISO
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '6'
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
    gpio: 4
    input_only: false
    lab_analog_eligible: false
    logic_voltage_v: 3.3
    name: MISO
    net_name: /02 SAMD21/MISO
    number: '3'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: -2.4812
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: -2.4812
  J4_4:
    adc_channel: null
    adc_unit: null
    aliases:
    - /02 SAMD21/MOSI
    available_for_general_io: true
    capabilities:
    - gpio
    - digital_input
    - digital_output
    - pwm
    capability_source_id: chip_datasheet
    chip_pin_number: '5'
    connector: J4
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
    net_name: /02 SAMD21/MOSI
    number: '4'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 0.0588
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types:
    - digital
    source_id: cad
    surface: unspecified
    type: gpio
    x_mm: 7.62
    y_mm: 0.0588
  J4_5:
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
    - 3V3
    gpio: null
    name: 3V3
    net_name: /02 SAMD21/3V3
    number: '5'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 2.5988
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.62
    y_mm: 2.5988
  J4_6:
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
    number: '6'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.62
      y_mm: 5.1388
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 7.62
    y_mm: 5.1388
  J4_7:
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
    - VBUS
    gpio: null
    name: VBUS
    net_name: /02 SAMD21/VBUS
    number: '7'
    physical_contacts:
    - drill_mm: 0.95
      kind: thru_hole
      side: both
      source_id: cad
      x_mm: 7.72
      y_mm: 7.6788
    primary_drill_mm: 0.95
    restrictions: []
    side: both
    signal_types: []
    source_id: cad
    surface: unspecified
    type: power
    x_mm: 7.72
    y_mm: 7.6788
  TP1_T:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '26'
    connector: TP1
    default_interface_roles: []
    direction: not_applicable
    functions:
    - RUN
    gpio: null
    name: RUN
    net_name: /02 SAMD21/RUN
    number: T
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.143
      y_mm: 5.9008
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: -1.143
    y_mm: 5.9008
  TP3_T:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '24'
    connector: TP3
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDCLK
    gpio: null
    name: SWDCLK
    net_name: /02 SAMD21/SWDCLK
    number: T
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.397
      y_mm: 8.4408
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: control
    x_mm: 1.397
    y_mm: 8.4408
  TP5_T:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: '25'
    connector: TP5
    default_interface_roles: []
    direction: not_applicable
    functions:
    - SWDIO
    gpio: null
    name: SWDIO
    net_name: /02 SAMD21/SWDIO
    number: T
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: -1.143
      y_mm: 8.4408
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: debug
    x_mm: -1.143
    y_mm: 8.4408
  TP6_T:
    adc_channel: null
    adc_unit: null
    aliases: []
    available_for_general_io: false
    capabilities: []
    chip_pin_number: null
    connector: TP6
    default_interface_roles: []
    direction: not_applicable
    functions:
    - GND
    gpio: null
    name: GND
    net_name: GND
    number: T
    physical_contacts:
    - drill_mm: null
      kind: smd
      side: bottom
      source_id: cad
      x_mm: 1.397
      y_mm: 5.9008
    primary_drill_mm: 0
    restrictions: []
    side: bottom
    signal_types: []
    source_id: cad
    surface: unspecified
    type: ground
    x_mm: 1.397
    y_mm: 5.9008
schema_version: 1
sources:
- accessed: '2026-10-20'
  id: cad
  local_file: reference/board.kicad_pcb
  scope: PCB outline, pad locations and nets; RP2040 v1.3 / RP2350 v1.0
  sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
  title: Seeed Studio XIAO RP2040 KiCad board
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH&PCB_20260304.zip
- accessed: '2026-10-20'
  id: archive
  local_file: reference/design.zip
  scope: Original complete manufacturer design including hierarchical schematics
  sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
  title: Seeed Studio XIAO RP2040 original schematic and PCB archive
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH&PCB_20260304.zip
- accessed: '2026-10-20'
  id: product
  scope: Chip, flash, published pin aliases and board features
  title: Seeed Studio XIAO RP2040 getting started
  url: https://wiki.seeedstudio.com/XIAO-RP2040/
- accessed: '2026-10-22'
  id: chip_datasheet
  scope: GPIO mux, PWM, ADC and electrical characteristics
  title: chip_datasheet
  url: https://datasheets.raspberrypi.com/rp2040/rp2040-datasheet.pdf
- id: interface_variant
  local_file: reference/interface_defaults/rp_seeed_xiao_rp2040.h
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Arduino variant pin assignments; not a physical header drawing
  sha256: 58e04b73d3b871a4e29f46f7954a1ac0d598ca056ce108cd454331a529360109
  url: https://raw.githubusercontent.com/earlephilhower/arduino-pico/d087696645b98dce8a3df92c0afff40a3745d295/variants/seeed_xiao_rp2040/pins_arduino.h
- content_scope: excerpt_of_board_names_and_variant_selections
  id: interface_board_selection
  local_file: reference/interface_defaults/rp_boards.txt
  retrieved_date: '2026-10-23'
  revision: d087696645b98dce8a3df92c0afff40a3745d295
  scope: Framework board names and variant selection; generic selections remain explicitly
    scoped
  sha256: ffe7da9019bf843bdf35241a5eac04da484b2a56372343f45735ac224c1e1396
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
- bytes: 116838
  id: mounting_cad_v1_22
  kind: manufacturer_cad
  local_file: mounting_evidence/seeed-v1.22-cad.zip
  locator: Official Seeed Wiki Open-Source Materials link; ZIP member Seeed Studio
    XIAO RP2040 v1.22.brd, complete design layer 20 Dimension and all hole/board objects
  registered_at: '2026-11-06T15:45:29+00:00'
  sha256: 99e7a276289315c34081080a52ad3dfbbbb7b4f2479807944d9532c6fea49824
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
- bytes: 629257
  id: mounting_drawing
  kind: manufacturer_drawing
  local_file: mounting_evidence/seeed_xiao_series.pdf
  locator: 'Page 3: Seeed Studio XIAO RP2040, SKU 102010428; recommended board/land
    pattern drawing with 17.8 mm width and 21 mm height'
  registered_at: '2026-11-06T15:45:29+00:00'
  sha256: 25e9dc961719df965c81c3424111b70d127c8e8255147fad16634c8e8cdd4267
  url: https://www.seeedstudio.com/blog/wp-content/uploads/2022/08/Seeed-Studio-XIAO-Series-Package-and-PCB-Design.pdf
- bytes: 107255
  id: mounting_product
  kind: manufacturer_product
  local_file: mounting_evidence/product.html
  locator: 'Official product page: XIAO RP2040 SKU, dimensions, RP2040 vs RP2040 Plus
    identity and project resource links'
  registered_at: '2026-11-06T15:45:30+00:00'
  sha256: 08bc3920d07ea878d3d5c6684d2591c5fd24d56148079de79030f29cfcea020a
  url: https://wiki.seeedstudio.com/XIAO-RP2040/
- bytes: 703529
  id: mounting_dxf
  kind: manufacturer_cad
  local_file: mounting_evidence/xiao-rp2040-dxf.zip
  locator: Official dimension DXF package, top.dxf and bottom.dxf full layer content;
    layers identify XIAO RP2040 v1.22; board dimensional reference and copper-pad
    context
  registered_at: '2026-11-06T15:45:30+00:00'
  sha256: e8f685ac332c8e9cbcb73623026a684bed80b46964995d7837cba6414e630306
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO-RP2040-DXF.zip
- bytes: 424419
  id: mounting_cad
  kind: manufacturer_cad
  local_file: mounting_evidence/cad-v1.22/Seeed Studio XIAO RP2040 v1.22.brd
  locator: ZIP member Seeed Studio XIAO RP2040 v1.22.brd; complete board outline,
    layer 20 and full plain/component drill selection
  registered_at: '2026-11-06T15:47:46+00:00'
  sha256: b1334a00decebf82da78533b43b182102fafd587054b8cd3fada968be1cb801e
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.22_SCH%26PCB.zip
- bytes: 481339
  id: mounting_cad_archive_v1_3
  kind: manufacturer_cad
  local_file: reference/design.zip
  locator: Archived manufacturer package; complete 202003370_XIAO_RP2040_v1.3_SCH&PCB_20260304
    KiCad project; original archive verified against extracted board bytes
  registered_at: '2026-11-06T15:48:19+00:00'
  sha256: 6eb256d2cad58e4193c180c7262006771a08686c3bda1ab3424d1595578c3d26
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
- bytes: 1526919
  id: mounting_kicad_v1_3
  kind: manufacturer_cad
  local_file: reference/board.kicad_pcb
  locator: Archived ZIP member Seeed Studio XIAO RP2040 v1.3; full board with all
    layer and pad definitions; member bytes match extracted local board and archived
    ZIP
  registered_at: '2026-11-06T15:48:19+00:00'
  sha256: a3628ace0ce85e2b83dc7a24f91538e5015bd9ad18abc9b47ae347ab10d44ba9
  url: https://files.seeedstudio.com/wiki/XIAO-RP2040/res/XIAO_RP2040_v1.3_SCH%26PCB_20260304.zip
svg_details:
  height: 21.1016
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
taxonomy_15: '102010428'
taxonomy_15_capital: '102010428'
taxonomy_15_first_letter: '1'
taxonomy_15_first_letter_upper: '1'
taxonomy_15_length_1: '1'
taxonomy_15_length_2: '10'
taxonomy_15_length_3: '102'
taxonomy_15_length_4: '1020'
taxonomy_15_length_5: '10201'
taxonomy_15_upper: '102010428'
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
type_2: rp2040
type_3: xiao
url_chat: ''
```

</details>

## Parts

[Open the canonical part folder](./) for the files available for this variant. Alternative model formats describe the same record; they are not extra components.

## Assembly

No assembly procedure is inferred from this catalogue record. Use any retained technical notes and the original manufacturer documentation for installation details.
<!-- oomp-documentation:end -->
