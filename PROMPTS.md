# PROMPTS.md — copy, paste into codex, fill the ___ , press Enter

How to paste in the terminal: Ctrl+V (Windows) / Cmd+V (Mac). Use the arrow keys to fill ___ before Enter.
Ask prompt = the agent only talks. Build prompt = it changes files and asks you to approve.
Before you approve: say out loud together what it will change. After: did it change more than we asked?
Which prompt when: Sprint 1 P3 · Sprint 2 P6, P2 · Sprint 3 P8, P5, P9, P14 · Sprint 4 P9, P14 · Sprint 5 P10, P11 · Sprint 6 P13 · any time P2, P4, P7, P16.

## P1 · First contact (Ask)
What does robotlib.py do? Explain in plain English. Do not edit any file.

## P2 · Explain (Ask, use after EVERY change · Sprint 2: UNDERSTAND)
Explain the change you just made as if I were 14. What does each part do? Do not edit any file.
(Other ideas: "What happens on maps/B1.txt step by step?" · "Where might this fail? Give me two maps that could confuse it.")

## P3 · Sprint 1 Build
I have a delivery robot in controller.py. Feature card 1 (see DESIGN.md): in an empty room it must reach the destination view.goal. It may only move up, down, left or right. Edit decide(view) so the Sprint 1 tests pass (SPRINT = 1 in tests/test_template.py). Do ONLY this: do not plan routes around walls or obstacles yet, that is a later sprint. Then run the tests and explain step by step how it decides.

## P4 · Not sure about an approval (Ask)
In plain English: what will this do, which files does it touch, and what could go wrong?

## P5 · Add YOUR map to the tests (Build, YELLOW: it touches tests/ · Sprint 3)
Add a row to MY_CASES in tests/test_template.py: ("maps/mine___.txt", True, False, 0). Change nothing else.
  True, False, 0 = the robot must deliver. Every map must have a way to D.
  Several maps? List them all in one prompt.
(Public and HARD tests need no prompt: YOU change SPRINT = ___ or HARD = [___] at the top of tests/test_template.py and save.)

## P6 · Build a feature card (Sprint 2)
We are in Sprint ___. Implement the feature card for this sprint in controller.py (see DESIGN.md). Make this sprint's tests pass and keep all earlier tests passing. Change only what is needed. Do ONLY this. Run the tests, then explain what you changed.

## P7 · Critique (Ask)
Read DESIGN.md and controller.py. What is ambiguous or missing? List only, do not edit.

## P8 · Make a map to break the robot (Build, YELLOW: new file · Sprint 3)
Create maps/mine___.txt. Symbols: # wall, . floor, S start, D destination, O cart (the letter O, not zero), R restricted area. The outside border must be all #, and there must be a way from S to D. (People: add a line "person x y dx dy n" = starts at column x, row y, walks n cells in direction dx, dy, then back.) Make a map where ___. Keep it about 12 x 6. Do not change any other file.

Map cheat-sheet (or type it yourself: Explorer → maps → New File → mine2.txt)
    ; my map: carts, and D in a pocket with one way in     <- a line starting with ; is a comment
    ##########
    #S..O....#
    #...O.##.#
    #.....#D.#
    ##########
    person 2 3 0 -1 2      <- Sprint 6 only (people): starts at column 2, row 3, walks 2 cells UP, then back
    x = column, counted from the left (0 = first character).
    y = row, counted from the top line of the map (0 = the top wall line; ; lines do not count).
    This map: expected True, False, 0.

## P9 · Evidence (Ask · Sprints 3 and 4: use it for EVERY failing test)
On ___ I expected ___. Instead: ___. Before changing anything, tell me the likely cause in ONE sentence about the robot (not about this map), and which earlier maps could be affected. Do not edit any file yet.
Example: On tests/hard/sprint2/h01_cup.txt I expected DELIVERED. Instead: TIMED OUT (robot did not finish) in 200 steps.
Where to copy "Instead" from: the pytest line that starts with FAILED, the words after "AssertionError:".

## P10 · Sprint 5 Build: restricted areas
Implement feature card 5 in controller.py. R cells are restricted areas: the robot must never enter one, even as a shortcut. view.is_restricted(x, y) tells you if a cell is restricted. Keep earlier tests passing. Do ONLY this. Run the tests, then explain what you changed.

## P11 · Sprint 5 Check (Ask)
Read Feature card 5 in DESIGN.md and controller.py. Does every rule in the card say who it protects? Could the robot ever enter a restricted area, even as a shortcut? Do not edit any file.

## P13 · Sprint 6 Build: walking students
(There is no P12: the numbers match the slides.)
New feature: on maps C1 and C2 students walk around. The robot must never end a step on a person or right next to one (up, down, left, right). The helper view.too_close(x, y) says if a cell would be too close after this step; view.people_next lists where people will be. Before each step, if it would be too close, wait or step aside. Keep all earlier tests passing. Do ONLY this. Run the tests, then explain what you changed.

## P14 · Smallest fix (Build, after P9 · Sprints 3 and 4)
Make the smallest change in controller.py that fixes this for ANY map like it, not just this one. Do not change tests or maps. Do ONLY this. Then run ALL tests and tell me which earlier maps could be affected.

## P15 · Stuck for a map idea? (Ask, only after you tried yourself · Sprint 3)
Read controller.py. Describe in words one kind of map where this robot would fail, and why. Do not write the map and do not edit any file.

## P16 · Review our feature card (Ask, before you build)
Read Feature card ___ in DESIGN.md. Check it against the checklist at the top of DESIGN.md: is any line vague, impossible to test, or too big for one sprint? Does any line say HOW instead of WHAT? List at most 3 problems, each with a better sentence. Do not edit any file.
