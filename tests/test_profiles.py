"""Content of the generated presets. Run from the repo root:

    python3 -I -m unittest discover -s tests -t .
"""
import re
import unittest

from tests.util import filaments, machines, mp

P = mp.build_profiles(mp.load_base())


class TestMachines(unittest.TestCase):
    def test_printer_variant_matches_nozzle(self):
        want = {"0.2": "0.2", "0.4": "0.4", "0.6": "0.6", "0.8": "0.8", "1.0": "1.0"}
        seen = set()
        for rel, d in machines(P):
            x = re.match(r"^machine/K1 Max Tuned \((\d\.\d) nozzle\)\.json$", rel).group(1)
            seen.add(x)
            self.assertEqual(d["printer_variant"], want[x], rel)
            self.assertEqual(d["nozzle_diameter"], [mp.fmt(float(x))], rel)
        self.assertEqual(seen, set(want))

    def test_full_bed_without_keep_out(self):
        for rel, d in machines(P):
            self.assertEqual(d["printable_area"], ["0x0", "300x0", "300x300", "0x300"], rel)
            self.assertEqual(d["bed_exclude_area"], [], rel)

    def test_print_host_unchanged(self):
        for rel, d in machines(P):
            self.assertEqual(d["print_host"], "10.0.1.129:7125", rel)


class TestFilaments(unittest.TestCase):
    def test_flow_ratio_from_the_table(self):
        for rel, d in filaments(P):
            mat = d["name"][:-len(" @" + mp.BRAND)]
            self.assertEqual(d["filament_flow_ratio"], [mp.fmt(mp.MATERIALS[mat]["flow"])], rel)


if __name__ == "__main__":
    unittest.main()
