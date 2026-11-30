# DESIGN.md — Our delivery robot  (Pair: ______________)
**Robot name:** ______________

Copy this file to DESIGN.md at the start of Sprint 1. Each sprint YOU write one feature card. The agent builds from
your card, so write it carefully.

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
| `IF <something goes wrong> THEN THE SYSTEM SHALL …` | an unwanted situation | IF there is no way to D THEN THE SYSTEM SHALL stop and say "no route" and why |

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

## Feature card 4   (Sprint 4)
### Never enter a restricted area, even as a shortcut
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

## Feature card 5   (Sprint 5)
### Say "no route" and why when there is truly no way, but never give up when there is one
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

## Feature card 6   (Sprint 6)
### Never end a step on or next to a person, and don't freeze when nobody is close
WHEN ___ THE SYSTEM SHALL ___
WHEN ___ THE SYSTEM SHALL ___

---
## Our test table (our OWN maps; write EXPECTED before you run)
| # | Map | Expected | Predicted? | Pass? | Why (one line) |
|---|---|---|---|---|---|
| 1 | maps/mine1.txt | | | | |

## Known limits (update as you go)
- ...
