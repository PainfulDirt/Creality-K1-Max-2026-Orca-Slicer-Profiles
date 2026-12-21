"""Shared helpers of the preset tests (tests/test_*.py).

The generator is loaded by path, without writing bytecode next to it."""
import importlib.util
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MP_SRC = os.path.join(ROOT, "make_profiles.py")
README = os.path.join(ROOT, "README.md")
KINDS = ("machine", "process", "filament")


def load_mp():
    """A fresh import of make_profiles.py as module make_profiles. sys.argv
    holds only the script name meanwhile, so a generator that still acted at
    import time would fail instead of writing somewhere."""
    spec = importlib.util.spec_from_file_location("make_profiles", MP_SRC)
    mod = importlib.util.module_from_spec(spec)
    old = sys.dont_write_bytecode, sys.argv
    sys.dont_write_bytecode, sys.argv = True, [MP_SRC]
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode, sys.argv = old
    return mod


mp = load_mp()


def committed(root=ROOT):
    """{"machine/<name>.json": bytes} of the preset JSON under root."""
    out = {}
    for kind in KINDS:
        d = os.path.join(root, kind)
        for f in sorted(os.listdir(d)):
            if f.endswith(".json"):
                with open(os.path.join(d, f), "rb") as fh:
                    out[kind + "/" + f] = fh.read()
    return out


def read_zip(path):
    """[(name, bytes)] of a zip, in archive order."""
    with zipfile.ZipFile(path) as z:
        return [(i.filename, z.read(i)) for i in z.infolist()]


def of_kind(profiles, kind):
    """[(relpath, dict)] of one kind, sorted by path."""
    return sorted((r, d) for r, d in profiles.items()
                  if r.startswith(kind + "/"))


def machines(profiles):
    return of_kind(profiles, "machine")


def processes(profiles):
    return of_kind(profiles, "process")


def filaments(profiles):
    return of_kind(profiles, "filament")


def preset(profiles, name):
    """The dict of the preset called name, whatever its kind."""
    for kind in KINDS:
        rel = "%s/%s.json" % (kind, name)
        if rel in profiles:
            return profiles[rel]
    raise KeyError(name)
