"""Checkpoint robot for the start of Sprint 4, given by a TA.
Ask the agent to explain it to you before you move on.

What it does: finds the shortest route around walls (#) AND carts (O) with BFS
(breadth-first search: it looks at all cells 1 step away, then 2 steps away, ...).
This is a finished Sprint 3 robot: all Sprint 1-3 tests pass. Sprint 4 adds no new
feature: you fix a bug from your own test table, with evidence.
"""
from collections import deque

MOVES = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}


def shortest_first_move(view, allowed):
    start, goal = view.pos, view.goal
    queue = deque([start])
    came = {start: None}
    while queue:
        cur = queue.popleft()
        if cur == goal:
            break
        for name, (dx, dy) in MOVES.items():
            nxt = (cur[0] + dx, cur[1] + dy)
            if nxt not in came and allowed(*nxt):
                came[nxt] = (cur, name)
                queue.append(nxt)
    if goal not in came:
        return None
    step = goal
    while came[step][0] != start:
        step = came[step][0]
    return came[step][1]


def decide(view):
    move = shortest_first_move(view, lambda x, y: not view.is_blocked(x, y) and not view.is_cart(x, y))
    return move or "wait"
