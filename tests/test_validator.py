"""Self-tests for tools/validate_blk.py and generated sights. Run: python3 -m unittest -v"""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_sights  # noqa: E402
from validate_blk import validate  # noqa: E402

HEADER = 'thousandth:t = "real"\n'


def run(text: str, allow_b=False):
    with tempfile.NamedTemporaryFile("w", suffix=".blk", delete=False, encoding="utf-8") as f:
        f.write(text)
    return validate(Path(f.name), allow_b)


class GeneratedSights(unittest.TestCase):
    def test_minimal_is_tier_a_only(self):
        rep = run(build_sights.build_minimal())
        self.assertEqual(rep.errors, [])

    def test_field_only_tier_b_is_distance_pos(self):
        rep = run(build_sights.build_field())
        self.assertEqual(len(rep.errors), 1)
        self.assertIn("distancePos", rep.errors[0])
        self.assertEqual(run(build_sights.build_field(), allow_b=True).errors, [])

    def test_no_hardcoded_ballistics(self):
        for text in (build_sights.build_minimal(), build_sights.build_field()):
            self.assertNotIn("bulletType:t", text)
            self.assertNotIn("speed:r", text)
            self.assertNotIn("ballistics {", text)

    def test_all_four_draw_blocks_present(self):
        for text in (build_sights.build_minimal(), build_sights.build_field()):
            for blk in ("drawLines {", "drawTexts {", "drawCircles {", "drawQuads {"):
                self.assertIn(blk, text)


class ValidatorCatches(unittest.TestCase):
    def test_decimal_comma_from_wiki_p40_example(self):
        rep = run(HEADER + "drawLines {\n  line { line:p4 = 20, 0, 20, 3,5; thousandth:b = true; move:b = no; }\n}\n")
        self.assertTrue(any("decimal comma" in e for e in rep.errors))

    def test_missing_move(self):
        rep = run(HEADER + "drawLines {\n  line { line:p4 = 0, 0, 1, 1; thousandth:b = yes; }\n}\n")
        self.assertTrue(any("'move' must be explicit" in e for e in rep.errors))

    def test_unknown_param(self):
        rep = run(HEADER + "lineThickness:r = 2\n")
        self.assertTrue(any("not in confirmed schema" in e for e in rep.errors))

    def test_wrong_type(self):
        rep = run(HEADER + "textAlignBad:i = 1\nfontSizeMult:i = 1\n")
        self.assertTrue(any("must be :r" in e for e in rep.errors))

    def test_unbalanced(self):
        rep = run(HEADER + "drawLines {\n")
        self.assertTrue(any("not closed" in e for e in rep.errors))

    def test_bullet_requires_speed(self):
        rep = run(HEADER + 'ballistics {\n  bullet {\n    bulletType:t = "heat_fs_tank"\n  }\n}\n')
        self.assertTrue(any("needs bulletType" in e for e in rep.errors))


if __name__ == "__main__":
    unittest.main()
