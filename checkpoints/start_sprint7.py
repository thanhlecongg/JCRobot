"""Checkpoint robot for the start of Sprint 7, given by a TA.
Ask the agent to explain it to you before you move on.

What it does: everything from Sprint 1 to 6. It plans the route like before, but before each
step it checks the people rule: never END a step on a person or right next to one. If the
planned step is unsafe it waits; if even waiting is unsafe it steps aside to a safe cell.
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
    allowed = lambda x, y: not view.is_blocked(x, y) and not view.is_cart(x, y) and not view.is_restricted(x, y)  # noqa: E731
    planned = first_move(view, allowed)
    if planned is None:
        view.say("No allowed route: walls, obstacles and restricted areas block every way.")
        return "no_route"
    x, y = view.pos
    for move in [planned, "wait"] + [m for m in MOVES if m != planned]:
        dx, dy = MOVES.get(move, (0, 0))
        nx, ny = x + dx, y + dy
        if (move == "wait" or allowed(nx, ny)) and not view.too_close(nx, ny):
            if move != planned:
                view.say("A person is close: " + ("waiting" if move == "wait" else f"stepping {move}"))
            return move
    return "wait"
