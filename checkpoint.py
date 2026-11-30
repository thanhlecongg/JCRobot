"""checkpoint.py - a rescue robot for a team stuck at a dead end. Use it ONLY when a TA agrees.

  python checkpoint.py 4     replace controller.py with a working robot for the START of Sprint 4

Your own robot is saved first, so you can always look at it again (python save.py --list).
"""
import os
import shutil
import sys

import save

FIRST, LAST = 2, 6
MAX_TEST_SPRINT = 6   # tests/test_template.py has public tests for Sprints 1-6


def main(args):
    save.check_folder()
    if len(args) != 1 or not args[0].isdigit() or not FIRST <= int(args[0]) <= LAST:
        save.stop(f"Usage: python checkpoint.py N   (N is the sprint you want to start, {FIRST} to {LAST}).\n"
                  "Only do this with a TA.")
    n = int(args[0])
    source = os.path.join(save.HERE, "checkpoints", f"start_sprint{n}.py")
    target = os.path.join(save.HERE, "controller.py")
    if not os.path.exists(source):
        save.stop(f"I cannot find checkpoints/start_sprint{n}.py. Ask a TA.")

    save.say(f"This saves your own robot first, then replaces controller.py with a working robot for the START of Sprint {n}.")
    save.say("Your own robot is not lost: you can still see it later with  python save.py --list.")
    try:
        answer = input("TA: type YES (capital letters) to go ahead: ").strip()
    except (EOFError, KeyboardInterrupt):
        answer = ""
    if answer != "YES":
        save.stop("Cancelled. Nothing was changed.")

    save.say()
    save.say("Step 1: saving your own robot ...")
    saved_own = save.save(f"Before checkpoint {n} (our own robot)", show_log=False, quiet=True)
    if not saved_own:
        save.say("(Nothing new since your last save: it is already saved.)")

    save.say(f"Step 2: copying checkpoints/start_sprint{n}.py over controller.py ...")
    shutil.copyfile(source, target)
    if not save.save(f"Checkpoint: start of Sprint {n} (from a TA)", show_log=False, quiet=True):
        save.say("(controller.py was already this checkpoint.)")

    if n == 3:
        sprint = 2   # Sprint 3 starts with the students' own maps; SPRINT = 3 only after the map battle
    elif n == 4:
        sprint = 3   # Sprint 4 has no new tests
    else:
        sprint = min(n, MAX_TEST_SPRINT)
    save.say()
    save.say("Done! Next steps:")
    save.say(f"  1. Open tests/test_template.py and set  SPRINT = {sprint}  then save the file.")
    save.say("  2. Run the tests:  python -m pytest -q")
    if n == 3:
        save.say("     (Keep SPRINT = 2 for now: make your own tricky maps first. After the map battle set SPRINT = 3:"
                 " some of our example tricks should fail.)")
    elif n == 4:
        save.say("     (Sprint 4 adds no new tests: all tests should pass. Pick a bug from your own test table and fix it.)")
    elif n <= MAX_TEST_SPRINT:
        save.say(f"     (The Sprint {n} tests should fail: that is the part you build next.)")
    save.say("  3. Ask the agent: \"Explain the new controller.py as if I were 14. What does each part do?"
             " Do not edit any file.\"  Make sure everyone in your team understands it before you move on.")
    if saved_own:
        save.say("  4. Want to see your own old robot? Run  python save.py --list  and look for"
                 f" \"Before checkpoint {n} (our own robot)\".")
    save.say()
    save.say("Your last 5 saves (newest first):")
    save.say(save.git("log", "-5", "--format=  %h  %ar  %s").stdout.rstrip())


if __name__ == "__main__":
    main(sys.argv[1:])
