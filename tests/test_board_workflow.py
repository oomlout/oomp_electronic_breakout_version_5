from pathlib import Path
import tempfile
import unittest

from board_catalogue import load_boards
from oomp_documentation import generate
from tools.eagle_import_layers import restore_layers


class BoardWorkflowTests(unittest.TestCase):
    def test_alias_uses_only_same_order_code_and_preserves_handwritten_notes(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            data = "taxonomy_2: breakout\nmanufacturer: test\npart_number: A\nbreakout_pcb_width: 20\nbreakout_pcb_height: 10\n"
            for key, record in (("original",data+"sources:\n- id: product\n  url: https://example.org/A\n"),
                                ("legacy",data), ("other",data.replace("part_number: A","part_number: B"))):
                folder = root/"parts"/key
                folder.mkdir(parents=True)
                (root/"parts_source"/key).mkdir(parents=True)
                (folder/"working.yaml").write_text(record, encoding="utf-8")
            page = root/"parts/legacy/README.md"
            page.write_text("My bench notes\n", encoding="utf-8")
            _, owners = load_boards(root)
            self.assertEqual(owners["legacy"].folder.name, "original")
            self.assertEqual(owners["other"].folder.name, "other")
            generate(root)
            first = page.read_bytes()
            generate(root)
            self.assertEqual(page.read_bytes(), first)
            contents = first.decode()
            self.assertIn("../original/board/outline.svg", contents)
            self.assertIn("https://example.org/A", contents)
            self.assertIn("My bench notes", contents)
            self.assertNotIn(".stl", contents)

    def test_navigation_uses_manufacturer_identity_and_reports_unavailable_assets(self):
        import json

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            boards = []
            boards.append({"id": "legacy", "manufacturer": "sparkfun_dev", "part_number": "18288"})
            boards.append({"id": "supply", "manufacturer": "adafruit", "part_number": "123"})
            boards.append({"id": "sparkfun_in_title", "manufacturer": "other", "part_number": "123"})
            for board in boards:
                folder = root / "parts" / board["id"]
                folder.mkdir(parents=True)
                (folder / "working.yaml").write_text(
                    json.dumps(dict(board, taxonomy_2="breakout")), encoding="utf-8")
            generate(root)
            nav = root / "navigation"
            for name, ids in (("all", {"legacy","supply","sparkfun_in_title"}),
                              ("sparkfun", {"legacy"}), ("adafruit", {"supply"})):
                content = (nav / name / "README.md").read_text(encoding="utf-8")
                for board in boards:
                    target = "../../parts/" + board["id"] + "/README.md"
                    self.assertEqual(target in content, board["id"] in ids)
            inventory = (nav / "assets/README.md").read_text(encoding="utf-8")
            self.assertIn("No view recorded", inventory)
            self.assertIn("No board image or measured PCB envelope", inventory)
            self.assertEqual(json.loads((root/"catalogue/board_previews.json").read_bytes()), {})
            self.assertFalse(any(p.suffix != ".md" for p in nav.rglob("*") if p.is_file()))

    def test_unknown_zone_can_only_be_restored_from_exact_eagle_corners(self):
        with tempfile.TemporaryDirectory() as temp:
            base = Path(temp)
            original, pcb = base/"source.brd", base/"board.kicad_pcb"
            original.write_text('<eagle><board><plain><rectangle layer="42" x1="1" y1="2" x2="3" y2="4"/></plain></board></eagle>')
            zone = '\t(zone\n\t\t(layer "UNDEFINED")\n\t\t(polygon (pts (xy 1 -2) (xy 3 -2) (xy 3 -4) (xy 1 -4)))\n\t)\n'
            pcb.write_text(zone)
            self.assertEqual(restore_layers(pcb,original), (0,1))
            self.assertIn('(layer "B.Cu")',pcb.read_text())
            self.assertIn('(keepout',pcb.read_text())
            edited = zone.replace("(xy 1 -4)", "(xy 1 -5)")
            pcb.write_text(edited)
            with self.assertRaisesRegex(ValueError, "could not be identified"):
                restore_layers(pcb,original)
            self.assertEqual(pcb.read_text(), edited)
