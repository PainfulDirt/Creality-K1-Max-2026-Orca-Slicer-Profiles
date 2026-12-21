"""Content of the generated presets. Run from the repo root:

    python3 -I -m unittest discover -s tests -t .
"""
import re
import unittest

from tests.util import filaments, machines, mp

P = mp.build_profiles(mp.load_base())

# the START_PRINT parameters, in this order
PARAMS = ["EXTRUDER_TEMP", "BED_TEMP", "CHAMBER_TEMP", "PROFILE", "FILAMENT_NAME", "FILAMENT_TYPE",
          "FIRST_LAYER_HEIGHT", "PRINT_MIN", "PRINT_MAX", "NOZZLE", "PLATE"]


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


class TestStartPrint(unittest.TestCase):
    def test_start_print_has_every_param(self):
        p = mp.parse_start_print(mp.START_GCODE)
        self.assertEqual(list(p), PARAMS)
        self.assertEqual(p["EXTRUDER_TEMP"], "[nozzle_temperature_initial_layer]")
        self.assertEqual(p["BED_TEMP"], "[bed_temperature_initial_layer_single]")
        self.assertEqual(p["CHAMBER_TEMP"], "[overall_chamber_temperature]")
        self.assertEqual(p["NOZZLE"], "[nozzle_diameter]")
        self.assertEqual(p["PLATE"], '"{curr_bed_type}"')
        self.assertEqual(p["FILAMENT_NAME"], '"{filament_settings_id[initial_tool]}"')
        self.assertEqual(p["FILAMENT_TYPE"], '"{filament_type[initial_tool]}"')
        self.assertEqual(p["FIRST_LAYER_HEIGHT"], "[initial_layer_print_height]")
        self.assertEqual(p["PRINT_MIN"], "{first_layer_print_min[0]},{first_layer_print_min[1]}")
        self.assertEqual(p["PRINT_MAX"], "{first_layer_print_max[0]},{first_layer_print_max[1]}")
        self.assertRegex(mp.PRESET_DATE, r"^\d{4}-\d{2}-\d{2}$")
        self.assertEqual(p["PROFILE"], '"%s"' % mp.PRESET_DATE)
        self.assertEqual(dict(p), mp.START_PARAMS)

    def test_string_params_are_quoted(self):
        p = mp.parse_start_print(mp.START_GCODE)
        for k in ("PROFILE", "FILAMENT_NAME", "FILAMENT_TYPE", "PLATE"):
            self.assertRegex(p[k], r'^"[^"]+"$', k)
        for k in set(PARAMS) - {"PROFILE", "FILAMENT_NAME", "FILAMENT_TYPE", "PLATE"}:
            self.assertNotIn('"', p[k], k)

    def test_start_print_is_one_line_without_comment(self):
        lines = [l for l in mp.START_GCODE.split("\n") if l.startswith("START_PRINT")]
        self.assertEqual(len(lines), 1)
        self.assertNotIn(";", lines[0])

    def test_start_gcode_exact(self):
        self.assertEqual(mp.START_GCODE, (
            "; START_PRINT: chamber heat soak (ABS/ASA), adaptive glass soak, hot Z\n"
            "; re-home, adaptive mesh, nozzle deep clean, true zero touch, line purge\n"
            "SET_PRINT_STATS_INFO TOTAL_LAYER=[total_layer_count]\n"
            "START_PRINT EXTRUDER_TEMP=[nozzle_temperature_initial_layer] BED_TEMP=[bed_temperature_initial_layer_single]"
            ' CHAMBER_TEMP=[overall_chamber_temperature] PROFILE="2026-12-21"'
            ' FILAMENT_NAME="{filament_settings_id[initial_tool]}" FILAMENT_TYPE="{filament_type[initial_tool]}"'
            " FIRST_LAYER_HEIGHT=[initial_layer_print_height]"
            " PRINT_MIN={first_layer_print_min[0]},{first_layer_print_min[1]}"
            " PRINT_MAX={first_layer_print_max[0]},{first_layer_print_max[1]}"
            ' NOZZLE=[nozzle_diameter] PLATE="{curr_bed_type}"\n'
            "M83\n"
            "G92 E0"))

    def test_parse_start_print_quoted_values_with_spaces(self):
        p = mp.parse_start_print('M83\nSTART_PRINT A=1 PLATE="Textured PEI Plate" B=x,y\nG92 E0')
        self.assertEqual(p, {"A": "1", "PLATE": '"Textured PEI Plate"', "B": "x,y"})

    def test_parse_start_print_needs_one_line(self):
        for g in ("M83", "START_PRINT A=1\nSTART_PRINT B=2"):
            with self.assertRaises(ValueError):
                mp.parse_start_print(g)

    def test_placeholders_balanced(self):
        for g in (mp.START_GCODE, mp.LAYER_GCODE):
            self.assertEqual(g.count("{"), g.count("}"), g)
            self.assertEqual(g.count("["), g.count("]"), g)

    def test_layer_gcode_calls_no_printer_specific_macro(self):
        # an unknown command aborts the print, so the layer G-code only uses
        # what every Klipper printer has
        self.assertEqual(mp.LAYER_GCODE, ";AFTER_LAYER_CHANGE\n;[layer_z]\nG92 E0\n"
                         "SET_PRINT_STATS_INFO CURRENT_LAYER={layer_num + 1}")

    def test_every_machine_uses_them(self):
        for rel, d in machines(P):
            self.assertEqual(d["machine_start_gcode"], mp.START_GCODE, rel)
            self.assertEqual(d["layer_change_gcode"], mp.LAYER_GCODE, rel)


class TestFilaments(unittest.TestCase):
    def test_flow_ratio_from_the_table(self):
        for rel, d in filaments(P):
            mat = d["name"][:-len(" @" + mp.BRAND)]
            self.assertEqual(d["filament_flow_ratio"], [mp.fmt(mp.MATERIALS[mat]["flow"])], rel)


if __name__ == "__main__":
    unittest.main()
