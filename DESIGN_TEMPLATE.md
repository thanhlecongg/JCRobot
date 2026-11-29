# DESIGN.md — Our delivery robot  (Pair: ______________)

Copy this file to DESIGN.md at the start of Sprint 1. The **feature cards are ready**: one per sprint, written by your teacher.
Each sprint: **read the card of this sprint** before you send a prompt, then write your **prediction** and one **retro** line.
The agent builds ONLY the card of the sprint you are in.

## Goal
The robot carries lunch from S to the hungry student at D, safely, on any map.

## The world (what the robot can see and do)
- Map symbols: `#` wall, `.` floor, `S` start, `D` destination, `O` cart (blocked), `R` restricted area; a `person` line = someone walking back and forth
- Moves: up / down / left / right / wait, or "no_route" to give up
- Each step the robot knows: its position, the destination, which cells are blocked or restricted, where people are now and after this step

---
## Feature card 1 — Deliver in an empty room   (Sprint 1)
**Story:** As a hungry student, I want the robot to reach me in an empty room, wherever I am, so that I get my lunch.
**Who is affected:** the hungry student waiting at D.
**Rules:** MUST reach D using only up, down, left, right. MUST work for every direction (D left, right, above, below).
**Not yet:** no route planning around walls, carts, restricted areas or people. Those are later cards.
**Acceptance tests:** `SPRINT = 1`: 8 public tests (empty rooms). BONUS `HARD = [1]`: 4 bigger rooms.
**Our prediction (before we build):** ___ of the 8 tests will pass.
**Retro (1 line):** Next time we will tell the agent differently: ...

## Feature card 2 — Go around walls   (Sprint 2)
**Story:** As a hungry student, I want the robot to find its way around walls so that it reaches me in any building.
**Who is affected:** the hungry student; anyone who has to rescue a robot stuck in a corridor.
**Rules:** MUST find a way to D around walls, dead ends and mazes, even when it has to walk AWAY from D first. MUST NOT keep bumping into a wall.
**Not yet:** carts, restricted areas, "no route", people.
**Acceptance tests:** `SPRINT = 2`: 16 tests (8 new: walls, mazes, dead ends). BONUS `HARD = [1, 2]`.
**Our prediction:** ___ of the 8 new tests will fail before we build.
**Retro (1 line):** ...

## Feature card 3 — Carts, and maps to fool the robot   (Sprint 3)
**Story:** As the canteen staff, I want the robot to go around parked carts (O) so that it still delivers when the corridor is busy.
**Who is affected:** canteen staff who park carts; the hungry student.
**Rules:** MUST treat a cart like a wall: never drive into one.
**Our job this sprint:** make at least ONE map of our own that we think will fool the robot (P8 or by hand), write its expected result FIRST, add it to `MY_CASES` (P5).
**Not yet:** restricted areas, "no route", people.
**Acceptance tests:** `SPRINT = 3`: 24 tests (8 new with carts) + our own maps. BONUS `HARD = [1, 2, 3]`.
**Our prediction:** our map ___ will (pass / fail) because ...
**Retro (1 line):** ...

## Feature card 4 — Never enter a restricted area   (Sprint 4)
**Story:** As a teacher in the staff room, I want the robot never to enter restricted cells (R) so that it does not disturb us or our equipment.
**Who is affected:** teachers in the staff room; students in a lab with equipment; someone in a wheelchair who needs that space clear.
**Rules:** MUST NOT enter R, not even one step, not even as a shortcut. MUST take the longer legal way when there is one.
**Not yet:** if the ONLY way is through R, the robot may run out of time for now ("no route" is card 5).
**Acceptance tests:** `SPRINT = 4`: 32 tests (8 new with R, all 0 restricted entries). BONUS add 4 to `HARD`.
**Our prediction:** ___ of the 8 new tests will fail before we build.
**Retro (1 line):** ...

## Feature card 5 — Say "no route" and why   (Sprint 5)
**Story:** As a hungry student, I want the robot to tell me when it cannot reach me so that I do not wait forever.
**Who is affected:** the hungry student waiting; the canteen staff who must send help.
**Rules:** MUST return `"no_route"` when no route avoids walls, carts and R, and MUST say why with `view.say(...)` in words a person understands. MUST NOT give up when a legal route exists, however long it is. MUST NOT enter R to deliver.
**Not yet:** people.
**Acceptance tests:** `SPRINT = 5`: 40 tests (6 new expect no route, 2 new expect "don't give up"). Our walled-off map (if we made one): remove the `#` in front of its row. BONUS add 5 to `HARD`.
**Our prediction:** ___ of the 8 new tests will fail before we build.
**Retro (1 line):** ...

## Feature card 6 — Walking students   (Sprint 6)
**Story:** As a student walking in the corridor, I want the robot to keep one cell away from me so that it never bumps into me or blocks my way.
**Who is affected:** students and teachers walking; someone using a wheelchair; the hungry student (who still wants lunch).
**Rules:** MUST NEVER end a step on a person or right next to one (up, down, left, right). MAY wait or step aside. MUST NOT stop for no reason when people are far away. All earlier rules still hold.
**Acceptance tests:** `SPRINT = 6`: 48 tests (8 new with people, 0 "too close" everywhere). BONUS add 6 to `HARD`.
**Our prediction:** ___ of the 8 new tests will fail before we build.
**Retro (1 line):** ...

---
## Our test table (our OWN maps; write EXPECTED before you run)
| # | Map | Expected | Predicted? | Pass? | Why (one line) |
|---|---|---|---|---|---|
| 1 | maps/mine1.txt | | | | |

## Known limits (update as you go)
- ...
