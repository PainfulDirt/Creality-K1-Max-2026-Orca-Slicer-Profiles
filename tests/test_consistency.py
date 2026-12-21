"""The committed presets and zips are exactly what make_profiles.py
generates. Run from the repo root:

    python3 -I -m unittest discover -s tests -t .
"""
import contextlib
import io
import os
import shutil
import sys
import tempfile
import unittest
import zipfile

from tests.util import ROOT, committed, load_mp, mp, read_zip


def build():
    """Everything from the committed inputs, as main() builds it: the base
    snapshot and learned/filament_store_export.json if present."""
    learned, _ = mp.learned_input()
    return mp.build_files(mp.load_base(), learned)


def flat(files):
    """[(zip name, bytes)] of files in the generator's zip order."""
    return [(r.rsplit("/", 1)[-1], files[r]) for r in sorted(files, key=mp.zip_order)]


class TestRegeneration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_import_has_no_side_effects(self):
        cwd, argv = os.getcwd(), sys.argv
        os.chdir(self.tmp)
        sys.argv = ["x"]
        try:
            load_mp()
        finally:
            os.chdir(cwd)
            sys.argv = argv
        self.assertEqual(os.listdir(self.tmp), [])

    def test_generated_equals_committed_json(self):
        files = build()
        want = committed()
        self.assertEqual(sorted(files), sorted(want))
        for rel, data in files.items():
            self.assertEqual(data, want[rel], rel)

    def test_counts(self):
        files = build()
        count = {k: sum(1 for r in files if r.startswith(k + "/"))
                 for k in mp.KINDS}
        self.assertEqual(count, {"machine": 5, "process": 67, "filament": 13})

    def test_zip_contents_equal_committed_json(self):
        got = read_zip(os.path.join(ROOT, mp.ZIP_NAME))
        self.assertEqual(got, flat(committed()))

    def test_release_zips_equal_committed_json(self):
        files = committed()
        self.assertEqual(sorted(os.listdir(os.path.join(ROOT, mp.RELEASES))),
                         sorted(mp.release_name(n) for n in mp.NOZZLES))
        for n in mp.NOZZLES:
            got = read_zip(os.path.join(ROOT, mp.RELEASES, mp.release_name(n)))
            self.assertEqual(got, flat(mp.release_files(files, n)), n)

    def test_release_zip_holds_one_printer_its_processes_and_all_filaments(self):
        files = build()
        for n in mp.NOZZLES:
            names = [x for x, _ in flat(mp.release_files(files, n))]
            self.assertEqual(names[0], mp.printer_name(n) + ".json")
            self.assertEqual(sum(1 for x in names if x.startswith(mp.BRAND + " (")), 1, n)
            self.assertEqual(sum(1 for x in names if x.endswith(" @%s.json" % mp.BRAND)),
                             len(mp.MATERIALS), n)
            procs = [x for x in names if x.endswith(" %.1f.json" % n)]
            self.assertEqual(len(names), 1 + len(procs) + len(mp.MATERIALS), n)

    def test_zip_names_unique_and_flat(self):
        for path in [os.path.join(ROOT, mp.ZIP_NAME)] + [
                os.path.join(ROOT, mp.RELEASES, mp.release_name(n)) for n in mp.NOZZLES]:
            names = [x for x, _ in read_zip(path)]
            self.assertFalse([x for x in names if "/" in x or "\\" in x], path)
            self.assertEqual(len(set(names)), len(names), path)

    def test_deterministic(self):
        self.assertEqual(build(), build())
        files = build()
        a, b = os.path.join(self.tmp, "a.zip"), os.path.join(self.tmp, "b.zip")
        mp.write_zip(a, files)
        mp.write_zip(b, files)
        with open(a, "rb") as fa, open(b, "rb") as fb:
            self.assertEqual(fa.read(), fb.read())
        with zipfile.ZipFile(a) as z:
            for i in z.infolist():
                self.assertEqual(i.date_time, (1980, 1, 1, 0, 0, 0))
                self.assertEqual(i.compress_type, zipfile.ZIP_DEFLATED)
                self.assertEqual(i.external_attr, 0o100644 << 16)
                self.assertEqual(i.create_system, 3)
        self.assertEqual(sorted(os.listdir(self.tmp)), ["a.zip", "b.zip"])

    def test_write_zip_refuses_duplicate_names(self):
        with self.assertRaises(ValueError):
            mp.write_zip(os.path.join(self.tmp, "d.zip"),
                         {"machine/A.json": b"{}", "process/A.json": b"{}"})
        self.assertEqual(os.listdir(self.tmp), [])

    def test_main_writes_tree_and_removes_stale(self):
        os.makedirs(os.path.join(self.tmp, "machine"))
        for f in ("Old.json", "keep.txt"):
            with open(os.path.join(self.tmp, "machine", f), "w") as fh:
                fh.write("{}")
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(mp.main([self.tmp]), 0)
        self.assertIn("written to " + self.tmp, out.getvalue())
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "machine", "Old.json")))
        self.assertTrue(os.path.exists(os.path.join(self.tmp, "machine", "keep.txt")))
        files = build()
        self.assertEqual(committed(self.tmp), files)
        # the zips written by main() are byte-identical to the committed ones
        for rel in [mp.ZIP_NAME] + [os.path.join(mp.RELEASES, mp.release_name(n)) for n in mp.NOZZLES]:
            with open(os.path.join(self.tmp, rel), "rb") as a, open(os.path.join(ROOT, rel), "rb") as b:
                self.assertEqual(a.read(), b.read(), rel)
        self.assertFalse([f for _, _, fs in os.walk(self.tmp) for f in fs if f.endswith(".tmp")])

    def test_base_snapshot_has_no_override_keys(self):
        base = mp.load_base()
        self.assertEqual(sorted(base), ["Creality K1 Max (0.4 nozzle)",
                                        "Creality K1 Max (0.6 nozzle)",
                                        "Creality K1 Max (0.8 nozzle)"])
        for parent, settings in base.items():
            self.assertFalse(set(settings) & set(mp.MACHINE_OVERRIDE_KEYS), parent)

    def test_machines_set_every_override_key(self):
        for rel, d in mp.build_profiles(mp.load_base()).items():
            if rel.startswith("machine/"):
                for k in mp.MACHINE_OVERRIDE_KEYS:
                    self.assertIn(k, d, rel)


if __name__ == "__main__":
    unittest.main()
