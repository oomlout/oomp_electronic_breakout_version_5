# KiCad, library migration and board explorers

Keep one board identity in the breakout catalogue. Let the electronic-project pipeline own paired schematic conversion, library matching and the explorer. Both repositories can refer to the same upstream hardware revision. The OOBB holder consumes a separate mechanical description in millimetres.

The holder project reads the local board catalogue and generates its own part records, parametric CAD and layout previews. Its make-all updates a reciprocal link on each board page. Use the holder configuration to select this checkout. [Breakout-holder build guide](https://github.com/oomlout/oomlout_oobb_part_holder_electronic_breakout_board_version_5/blob/main/BUILD_HOLDERS.md)

## What is available here

| Output | How to use it |
| --- | --- |
| Original hardware | Each board page links its harvested CAD, drawings, schematic or manufacturer records. The research notes explain unresolved identities. Older records with the same manufacturer order code share these links. |
| Native layout | The board folder contains a KiCad PCB and a source receipt wherever an identified Eagle XML or native PCB was available. The receipt records SHA-256 values and any import repairs. |
| Board image | The bare-board Blender view is derived from the physical layers. Selected Raspberry Pi and Waveshare records use supplier STEP assembly views. Other records use reference drawings, pin diagrams or a labelled nominal envelope. |
| Matched electronic project | The matched board page links the archived KiCad schematic and explorer. A library conversion or validation report appears when the reference repository actually carries it. |
| Mechanical holder | A consumer reads the existing board record and creates parametric SCAD through the shared OOBB primitive. Unknown drill patterns remain open. |

## What to roll in next

| Priority | Adopt from the electronic project repository | Acceptance check |
| --- | --- | --- |
| 1. Pair each board with its schematic | Use its original snapshot, Git reference and native KiCad project layout. Start with an already matched Eagle board such as the Adafruit MPR121. Prefer the saved paired import and its project-local libraries. For a new Eagle pair, use KiCad’s paired GUI import where the installed CLI only supports PCB import. Keep original files alongside the editable conversion. | The source PCB and schematic belong to the same upstream revision. Hierarchical sheets and library tables resolve from an isolated checkout. The source receipt identifies both files. |
| 2. Add OOMP library migration | Run the reference project’s matching and guarded conversion on a separate derived copy. Use the component catalogue, approved match records, local symbol and footprint libraries and per-item reasons for unresolved parts. OOMP is the electrical library system; OOBB supplies the mechanical holder. | Compare the source and converted netlists, pin memberships, pad geometry, placement and board structure. Link the validation and conversion reports. Retain custom or edited footprints where equivalence cannot be shown. |
| 3. Publish one explorer per supported revision | Reuse its self-contained board explorer, assembly SVGs and routed-copper extraction. Link a verified hosted explorer from the board page, with the standalone HTML as an offline option. The breakout catalogue can contribute connector coordinates and board-to-holder orientation. | Select a footprint on both faces, follow a pin onto its routed net, and cross-probe it in the schematic. Confirm that mirror/origin handling agrees with the manufacturer drawing. |
| 4. Broaden visual coverage | Keep the current compact Blender previews. Add populated assembly renders as verified component models become available. Record the model revision and identify unresolved components in the view description. | Check board edges, pad positions, connector orientation and header population at README size. Publish an image and the editable board source. |

For the second pilot, use a native multi-sheet Seeed XIAO design. It exercises sheet references and embedded footprint geometry independently of Eagle import. For a generic marketplace board, retain the seller link, measurements and nominal drawing until a matching electrical design is identified. The catalogue can document it and produce a holder from measured holes in the meantime.

Board-only conversion is useful for inspection and rendering. Paired-project migration is the step that makes schematic cross-probing and meaningful electrical validation possible. The SHT45 illustrates the distinction. Its Eagle file represents an interior routed slot using tool-width Dimension wires. The renderer recovers that cut from the source width. The native drawing retains the imported wires for review.

## Reference implementation

The comparison uses revision `44ee412ee5f3708f166e2a58b3380410dedfe43d`. The reference image action invokes KiCad’s PCB renderer. The Blender views in this catalogue add a consistent camera, lighting and compact raster output. [Reference image action](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/kicad_agents/project_images_action.py)

The conversion guide describes the checks on schematic symbols, footprints, nets, local modifications and generated library tables. The explorer embeds actual board copper, schematic and component records. [Library migration guide](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/kicad_agents/KICAD_LIBRARY_GUIDE.md) · [Explorer guide](https://github.com/oomlout/oomp_electronic_project_version_5/blob/44ee412ee5f3708f166e2a58b3380410dedfe43d/kicad_agents/BOARD_EXPLORER_GUIDE.md) · [Reference build workflow](https://github.com/oomlout/oomp_electronic_project_version_5/tree/44ee412ee5f3708f166e2a58b3380410dedfe43d)
