"""Instructor demo only: walks right then down. Works on map A1 only. Used by check.py."""


def decide(view):
    x, y = view.pos
    gx, gy = view.goal
    if x < gx:
        return "right"
    if y < gy:
        return "down"
    return "wait"
