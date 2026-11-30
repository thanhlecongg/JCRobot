# HARD tests

Tricky maps, one folder per sprint (`sprint1/` … `sprint6/`, no `sprint4/`). They are NOT run until your teacher says so.
Sprint 1 HARD checks every direction in bigger rooms: a correct Sprint 1 robot passes all 4.

**When your teacher says "add the hard tests for sprint 3":**
1. Open `tests/test_template.py`, change `HARD = []` to `HARD = [3]` (later: `HARD = [1, 2, 3]`, then add 5 and 6) and save.
2. Predict: how many will fail? Then run `python -m pytest -q`.
3. A test fails? That is a bug you found. Open the map, watch the replay
   (`python run.py tests/hard/sprint3/<name>.txt --replay`), then send **P9** (evidence) and **P14** (smallest fix).
4. Run ALL tests again. Save: `python save.py "..."`

Each map starts with a line that says what makes it hard. The expected results are in `cases.py` (this folder).
Do not change the maps or the expected results to make a test pass: fix the robot.
