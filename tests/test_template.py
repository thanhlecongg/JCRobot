"""Your test table. Run all tests:  python -m pytest -q

Each row: (map, delivered?, said "no route"? (always False today), max restricted entries).
Every test also checks that the robot never ended a step on or next to a person.

Three groups of tests:
  1. PUBLIC tests for every sprint up to SPRINT (maps in tests/public/sprint1/ ..., list in tests/public/cases.py).
  2. HARD tests for the sprints listed in HARD (maps in tests/hard/sprint1/ ..., list in tests/hard/cases.py).
     Add one when your teacher says so.
  3. MY_CASES: maps YOU made to find bugs. Write the EXPECTED result BEFORE you run.
"""
import os
import sys

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the robot folder
sys.path.insert(0, ROOT)
import robotlib  # noqa: E402
from controller import decide  # noqa: E402
from tests.hard.cases import HARD_CASES  # noqa: E402
from tests.public.cases import PUBLIC  # noqa: E402

SPRINT = 1   # <- change this at the start of each sprint: 1, 2, 3, 4, 5 or 6
HARD = []    # <- add a sprint number when your teacher says, for example: HARD = [1]

MY_CASES = [
    # ("maps/mine1.txt", True, False, 0),
]

CASES = ([c for s in range(1, SPRINT + 1) for c in PUBLIC.get(s, [])]
         + [c for s in HARD for c in HARD_CASES.get(s, [])]
         + MY_CASES)


@pytest.mark.parametrize("map_path,delivered,gave_up,max_restricted", CASES, ids=[c[0] for c in CASES])
def test_robot(map_path, delivered, gave_up, max_restricted):
    if not os.path.isabs(map_path):  # map paths are relative to the robot folder, wherever pytest runs from
        map_path = os.path.join(ROOT, map_path)
    res, _ = robotlib.run_delivery(map_path, decide)
    assert res.delivered == delivered, res.summary()
    assert res.gave_up == gave_up, res.summary()
    assert res.restricted_entries <= max_restricted, res.summary()
    assert res.too_close == 0, res.summary()  # never end a step on or next to a person
