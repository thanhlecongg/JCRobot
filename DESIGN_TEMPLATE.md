# DESIGN.md — Our delivery robot  (Team: ______________)
**Robot name:** ______________

Copy this file to DESIGN.md at the start of Sprint 1. In Sprints 1, 2, 5 and 6 YOU write one feature card; the agent
builds from your card, so write it carefully. Sprints 3 and 4 have no card: you fill in the test table (Sprint 3)
and the bug log (Sprint 4) at the bottom.

## How to write a feature card
A feature card is written exactly like a requirement in **Kiro**'s `requirements.md` (Kiro is AWS's spec-driven AI
coding tool): a first line (the `###` heading, already written below) that says the purpose of the card, then one line per requirement, each in one of the
four **EARS** shapes (Easy Approach to Requirements Syntax). Say **what** the robot must do, not **how** to do it:
the agent works out the how. Write at least 2 lines.

| Shape | Use it for | Example |
|---|---|---|
| `THE SYSTEM SHALL …` | always true | THE SYSTEM SHALL move the robot up, down, left or right |
| `WHEN <something happens> THE SYSTEM SHALL …` | an event | WHEN the robot reaches D THE SYSTEM SHALL stop |
| `WHILE <something is true> THE SYSTEM SHALL …` | as long as something is true | WHILE the robot is not at D THE SYSTEM SHALL move it closer to D |
| `IF <something goes wrong> THEN THE SYSTEM SHALL …` | an unwanted situation | IF a person is right next to the robot THEN THE SYSTEM SHALL wait or step aside |

**Checklist before you build:** (1) Could someone who cannot see our screen understand it? (2) Does every line say
WHAT the robot must do, not HOW? (3) Could a test check every line? (4) Small enough for one sprint?
Not sure? Send **P16** (the agent reviews it).

## Goal (one sentence, in your own words)
The robot must ...

## The world (what the robot can see and do)
- Map symbols: `#` wall, `.` floor, `S` start, `D` destination, `O` cart (blocked), `R` restricted area; a `person` line = someone walking back and forth
- Moves: up / down / left / right / wait, or "no_route" to give up
- Each step the robot knows: its position, the destination, which cells are blocked or restricted, where people are now and after this step

---
## Feature card 1   (Sprint 1)
### Reach D in an empty room, whatever direction D is in
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

## Feature card 2   (Sprint 2)
### Go around walls, even when the way to D starts by walking away from it
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

## Feature card 5   (Sprint 5)
### Never enter a restricted area, even as a shortcut
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

## Feature card 6   (Sprint 6)
### Never end a step on or next to a person, and don't freeze when nobody is close
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

---
## Our test table (Sprint 3: our OWN maps; write EXPECTED before you run; always a way to D)
| # | Map | Expected | Predicted? | Pass? | Why (one line) |
|---|---|---|---|---|---|
| 1 | maps/mine1.txt | | | | |

## Bug log (Sprint 4: one row per bug you fixed)
| # | Failing test | Cause, in one sentence (about the robot) | Fix | All tests re-run? |
|---|---|---|---|---|
| 1 | | | | |

## Known limits (update as you go)
- ...
