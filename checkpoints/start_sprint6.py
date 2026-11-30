"""Checkpoint robot for the start of Sprint 6, given by a TA.
Ask the agent to explain it to you before you move on.

What it does: avoids walls (#), carts (O) and restricted areas (R). If there is no allowed
route, it says why (view.say) and returns "no_route". It does not know about people yet.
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
    if move is None:
        view.say(f"No allowed route from {view.pos} to {view.goal}: walls, obstacles and restricted areas block every way.")
        return "no_route"
    return move
