# DESIGN.md — Our delivery robot  (Pair: ______________)

Copy this file to DESIGN.md. It is a LIVING document: you add one feature card per sprint.
Write it WITH the AI, but every line must be something YOU agree with.

## Goal (write once, in Sprint 1; one sentence, in your own words)
The robot must ...

## Who is affected? (people around the robot, not only the customer)
- ...
- ...

## The world (what the robot can see and do)
- Map symbols: # wall, . floor, S start, D destination, O cart (blocked), R restricted area; a `person` line = someone walking back and forth
- Moves: up / down / left / right / wait, or "no_route" to give up
- Each step the robot knows: its position, the destination, which cells are blocked or restricted

## Our test table (grows every sprint; write EXPECTED before you run)
| # | Map | Expected | Predicted? | Pass? |
|---|---|---|---|---|
| 1 | maps/A1.txt | delivered, 0 restricted entries | | |

---
## Feature card 1 — ______________________   (Sprint 1)
**Story:** As ______, I want the robot to ______ so that ______.
**Who else is affected?** ...
**Rules:** MUST ... · MUST NOT ...
**Acceptance tests:** (map → expected outcome) ...
**Done when:** these tests pass AND all earlier tests still pass AND we can explain the code AND we committed.
**Retro (1 line):** Next time we will tell the agent differently: ...

## Feature card 2 — ______________________   (Sprint 2)
(copy the card above)

## Known limits (update as you go)
- ...
