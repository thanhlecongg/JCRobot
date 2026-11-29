"""Checks that the sandbox works. Run in the VS Code terminal:  python check.py"""
import os
import sys

problems = []


def step(name, fn):
    try:
        fn()
        print(f"  ok   {name}")
    except Exception as e:  # noqa: BLE001
        problems.append(name)
        print(f"  FAIL {name}: {e}")


def t_import():
    import gymnasium, minigrid  # noqa: F401, E401

    print(f"       minigrid {minigrid.__version__}, python {sys.version.split()[0]}")


def t_run():
    import controller_sample
    import robotlib

    res, frames = robotlib.run_delivery("maps/A1.txt", controller_sample.decide, record=True)
    assert res.delivered, "sample robot did not reach the destination"
    assert frames and frames[0].ndim == 3, "could not draw the map"
    os.makedirs("out", exist_ok=True)
    robotlib.save_replay(frames, "out/check.gif")


def t_write():
    os.makedirs("out", exist_ok=True)
    p = "out/.write_test"
    open(p, "w").write("ok")
    os.remove(p)


def t_agent():
    import shutil

    assert shutil.which("codex"), "codex not found"


print("Running checks...")
step("MiniGrid imports", t_import)
step("Sample robot delivers a parcel and a replay is drawn", t_run)
step("Can write to your project folder", t_write)
step("Coding agent is installed", t_agent)
key = os.environ.get("OPENROUTER_API_KEY", "")
if not key or key.startswith("paste"):
    print("  note no access key yet (fine for now; you get it on the day, then paste it into the .env file)")
else:
    print("  note access key found")

if problems:
    print("\nSomething is not right:", ", ".join(problems), "\nTake a screenshot and send it to the instructors.")
    sys.exit(1)
print("\nAll checks passed. Your robot is ready.")
