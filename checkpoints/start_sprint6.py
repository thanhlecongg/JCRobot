"""Checkpoint robot for the start of Sprint 6, given by a TA.
Ask the agent to explain it to you before you move on.

What it does: finds the shortest route around walls (#) and carts (O) with BFS, and never
enters a restricted area (R). If there is no allowed way, it waits. It does not know about
people yet: that is Sprint 6.
"""
from collections import deque

MOVES = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}


def first_move(view, allowed):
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
    move = first_move(view, lambda x, y: not view.is_blocked(x, y) and not view.is_cart(x, y) and not view.is_restricted(x, y))
    return move or "wait"
