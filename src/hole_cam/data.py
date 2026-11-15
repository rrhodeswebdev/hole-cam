"""The shop's reference data in data/: the tool library, the material table and the machine's limits.
Loaded once and shared, so treat them as read-only; copy before changing one (e.g. {**MACHINE, ...})."""

import json
from pathlib import Path

DATA = Path(__file__).parents[2] / "data"


def _load(name):
    return json.loads((DATA / name).read_text())


TOOLS, MATERIALS, MACHINE = _load("tools.json"), _load("materials.json"), _load("machine.json")
