"""Checkpoint robot for the start of Sprint 2, given by a TA.
Ask the agent to explain it to you before you move on.

What it does: moves straight toward the destination (left/right first, then up/down).
Works in an empty room (Sprint 1). It does not go around walls yet.
"""


def decide(view):
    x, y = view.pos
    gx, gy = view.goal
    if x < gx:
        return "right"
    if x > gx:
        return "left"
    if y < gy:
        return "down"
    if y > gy:
        return "up"
    return "wait"
