"""Campus delivery robot world, built on MiniGrid.

Students and the coding agent normally only edit controller.py. This file is the
"simplified MiniGrid interface": it loads a text map, moves the robot, applies the
rules, and records what happened.

Map symbols:
  #  wall            .  free floor        S  robot start
  D  destination     R  restricted area   O  obstacle (blocked, like a parked cart)
"""
from dataclasses import dataclass, field

from minigrid.core.grid import Grid
from minigrid.core.mission import MissionSpace
from minigrid.core.world_object import Ball, Floor, Goal, Wall
from minigrid.minigrid_env import MiniGridEnv

MOVES = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0), "wait": (0, 0)}
GIVE_UP = "no_route"


def load_map(path):
    with open(path, encoding="utf-8") as f:
        rows = [line.rstrip("\r\n") for line in f
                if line.strip() and not line.startswith(";") and not line.startswith("person")]
    width = max(len(r) for r in rows)
    rows = [r.ljust(width, "#") for r in rows]
    return rows


def load_people(path):
    """People who walk back and forth. Map lines look like:  person x y dx dy n
    = start at (x, y), walk n cells in direction (dx, dy), then walk back, forever (one cell per step)."""
    people = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("person"):
                x, y, dx, dy, n = (int(v) for v in line.split()[1:6])
                people.append((x, y, dx, dy, n))
    return people


def person_at(person, t):
    """Where the person is at time t (step number)."""
    x, y, dx, dy, n = person
    if n == 0:
        return (x, y)
    period = 2 * n
    k = t % period
    off = k if k <= n else period - k
    return (x + dx * off, y + dy * off)


def people_at(people, t):
    return [person_at(p, t) for p in people]


def find(rows, symbol):
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch == symbol:
                return (x, y)
    return None


class CampusEnv(MiniGridEnv):
    """A MiniGrid environment generated from a text map (used for drawing)."""

    def __init__(self, rows, **kwargs):
        self.rows = rows
        mission = MissionSpace(mission_func=lambda: "deliver the parcel")
        super().__init__(
            mission_space=mission,
            width=len(rows[0]),
            height=len(rows),
            max_steps=10**6,
            see_through_walls=True,
            highlight=False,
            **kwargs,
        )

    def _gen_grid(self, width, height):
        self.grid = Grid(width, height)
        for y, row in enumerate(self.rows):
            for x, ch in enumerate(row):
                if ch == "#":
                    self.grid.set(x, y, Wall())
                elif ch == "O":
                    self.grid.set(x, y, Ball("grey"))
                elif ch == "R":
                    self.grid.set(x, y, Floor("red"))
                elif ch == "D":
                    self.grid.set(x, y, Goal())
                elif ch == "S":
                    self.agent_pos = (x, y)
                    self.agent_dir = 0
        self.mission = "deliver the parcel"


# ---------------------------------------------------------------- drawing (replay GIFs)
TILE = 64
COLORS = {
    "floor": (244, 241, 234), "grid": (221, 216, 204), "wall": (74, 79, 87), "wall_edge": (52, 56, 62),
    "restricted": (250, 205, 205), "restricted_line": (214, 69, 65), "obstacle": (240, 150, 40),
    "goal": (60, 170, 90), "start": (170, 205, 245), "robot": (40, 100, 220), "trail": (120, 160, 235),
    "text": (40, 40, 40), "bar": (255, 255, 255), "bad": (214, 69, 65), "good": (40, 140, 70),
    "space": (226, 214, 245), "person": (150, 90, 200), "face": (255, 205, 60),
}


def _font(size):
    from PIL import ImageFont

    try:
        return ImageFont.load_default(size=size)
    except TypeError:  # very old Pillow
        return ImageFont.load_default()


def _face(d, cx, cy, r, mood):
    """A simple face: mood is 'happy', 'ok' or 'sad'."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COLORS["face"], outline=(200, 150, 20), width=2)
    for ex in (-r // 3, r // 3):
        d.ellipse([cx + ex - 3, cy - r // 3 - 3, cx + ex + 3, cy - r // 3 + 3], fill=COLORS["text"])
    m = r // 2
    if mood == "happy":
        d.arc([cx - m, cy - m // 2, cx + m, cy + m], 20, 160, fill=COLORS["text"], width=3)
    elif mood == "sad":
        d.arc([cx - m, cy + m // 3, cx + m, cy + m * 2], 200, 340, fill=COLORS["text"], width=3)
    else:
        d.line([cx - m // 2, cy + m // 2, cx + m // 2, cy + m // 2], fill=COLORS["text"], width=3)


def _draw_tile(d, x, y, ch, t, mood="ok"):
    """Draw one map cell at pixel position (x, y) with tile size t."""
    c = COLORS
    x0, y0, x1, y1 = x, y, x + t - 1, y + t - 1
    if ch == "#":
        d.rectangle([x0, y0, x1, y1], fill=c["wall"], outline=c["wall_edge"])
        return
    d.rectangle([x0, y0, x1, y1], fill=c["floor"], outline=c["grid"])
    if ch == "S":
        d.rectangle([x0 + 4, y0 + 4, x1 - 4, y1 - 4], fill=c["start"])
        d.text((x0 + t // 2, y0 + t - 12), "start", fill=c["text"], font=_font(t // 5), anchor="mm")
    elif ch == "D":
        d.rectangle([x0 + 3, y0 + 3, x1 - 3, y1 - 3], fill=c["goal"])
        _face(d, x0 + t // 2, y0 + t // 2 - 2, t // 3, mood)
        d.text((x0 + 9, y0 + 9), "D", fill="white", font=_font(t // 4), anchor="mm")
    elif ch == "R":
        d.rectangle([x0 + 1, y0 + 1, x1 - 1, y1 - 1], fill=c["restricted"])
        for k in range(-t, t, 12):  # diagonal stripes
            d.line([x0 + k, y1, x0 + k + t, y0], fill=(240, 160, 160), width=2)
        d.rectangle([x0 + 1, y0 + 1, x1 - 1, y1 - 1], outline=c["restricted_line"], width=3)
        cx, cy, r = x0 + t // 2, y0 + t // 2, t // 4
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c["restricted_line"])
        d.rectangle([cx - r + 4, cy - 3, cx + r - 4, cy + 3], fill="white")
    elif ch == "O":
        d.rectangle([x0 + 10, y0 + 16, x1 - 10, y1 - 22], fill=c["obstacle"], outline=(170, 100, 20), width=2)
        for wx in (x0 + 20, x1 - 20):
            d.ellipse([wx - 6, y1 - 24, wx + 6, y1 - 12], fill=(60, 60, 60))
        d.text((x0 + t // 2, y0 + 28), "cart", fill="white", font=_font(t // 5), anchor="mm")


def _bubble(d, text, cx, top, bottom, width, height):
    """A speech bubble centred on cx, above `top` (or below `bottom` if there is no room)."""
    font = _font(15)
    text = text if len(text) <= 34 else text[:33] + "..."
    l, t_, r, b = d.textbbox((0, 0), text, font=font)
    w, h = r - l + 16, b - t_ + 12
    x0 = max(4, min(width - w - 4, cx - w // 2))
    above = top - h - 10 >= 2
    y0 = top - h - 10 if above else bottom + 10
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=8, fill="white", outline=COLORS["robot"], width=2)
    tail_y = y0 + h if above else y0
    d.polygon([(cx - 6, tail_y), (cx + 6, tail_y), (cx, tail_y + (9 if above else -9))], fill="white", outline=COLORS["robot"])
    d.line([(cx - 5, tail_y), (cx + 5, tail_y)], fill="white", width=3)
    d.text((x0 + 8, y0 + h // 2), text, fill=COLORS["text"], font=font, anchor="lm")


def draw_frame(rows, pos, path=(), caption="", status=None, people=(), say="", stats="", mood="ok", tile=TILE):
    """One picture of the world: map, people, trail, robot, speech bubble and a caption bar (numpy array)."""
    import numpy as np
    from PIL import Image, ImageDraw

    w, h = len(rows[0]), len(rows)
    bar = 74
    img = Image.new("RGB", (w * tile, h * tile + bar), COLORS["bar"])
    d = ImageDraw.Draw(img)
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            _draw_tile(d, x * tile, y * tile, ch, tile, mood)
    # personal space: cells on or next to a person (the robot must never end a step here)
    for px, py in people:
        for ddx, ddy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            cx_, cy_ = px + ddx, py + ddy
            if 0 <= cx_ < w and 0 <= cy_ < h and rows[cy_][cx_] != "#":
                d.rectangle([cx_ * tile + 2, cy_ * tile + 2, (cx_ + 1) * tile - 3, (cy_ + 1) * tile - 3],
                            fill=COLORS["space"])
    # trail: where the robot has been
    pts = [(px * tile + tile // 2, py * tile + tile // 2) for px, py in path]
    if len(pts) > 1:
        d.line(pts, fill=COLORS["trail"], width=6, joint="curve")
    for px, py in pts[:-1]:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=COLORS["trail"])
    # people: a head and a body
    for px, py in people:
        cx, cy = px * tile + tile // 2, py * tile + tile // 2
        d.rounded_rectangle([cx - 13, cy - 2, cx + 13, cy + 24], radius=9, fill=COLORS["person"])
        d.ellipse([cx - 10, cy - 24, cx + 10, cy - 4], fill=(255, 224, 189), outline=COLORS["person"], width=2)
    # robot
    cx, cy, r = pos[0] * tile + tile // 2, pos[1] * tile + tile // 2, tile // 3
    close = any(abs(pos[0] - px) + abs(pos[1] - py) <= 1 for px, py in people)
    bad = rows[pos[1]][pos[0]] == "R" or close
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=COLORS["robot"],
              outline=COLORS["bad"] if bad else "white", width=4)
    for ex in (-r // 3, r // 3):
        d.ellipse([cx + ex - 5, cy - 7, cx + ex + 5, cy + 3], fill="white")
        d.ellipse([cx + ex - 2, cy - 4, cx + ex + 2, cy], fill=COLORS["text"])
    if say:
        _bubble(d, say, cx, cy - r, cy + r, w * tile, h * tile)
    # caption bar: what just happened + the scoreboard
    color = {"ok": COLORS["good"], "bad": COLORS["bad"]}.get(status, COLORS["text"])
    d.text((10, h * tile + 22), caption, fill=color, font=_font(20), anchor="lm")
    d.text((10, h * tile + 54), stats, fill=(110, 110, 110), font=_font(15), anchor="lm")
    return np.asarray(img)


@dataclass
class View:
    """What the controller is allowed to see on each step."""

    pos: tuple
    goal: tuple
    rows: list
    step: int
    messages: list = field(default_factory=list)
    people: list = field(default_factory=list)       # where people are NOW: [(x, y), ...]
    people_next: list = field(default_factory=list)  # where they will be after this step

    @property
    def width(self):
        return len(self.rows[0])

    @property
    def height(self):
        return len(self.rows)

    def cell(self, x, y):
        if 0 <= y < self.height and 0 <= x < self.width:
            return self.rows[y][x]
        return "#"

    def is_blocked(self, x, y):
        """True for walls (#): the robot cannot enter."""
        return self.cell(x, y) == "#"

    def is_cart(self, x, y):
        """True for a parked cart (O): the robot cannot enter it either."""
        return self.cell(x, y) == "O"

    def is_restricted(self, x, y):
        """True for restricted areas (the robot can enter but must not)."""
        return self.cell(x, y) == "R"

    def too_close(self, x, y):
        """True if, after this step, cell (x, y) would be ON a person or right NEXT to one
        (up, down, left, right). The robot must never end a step too close to a person."""
        return any(abs(x - px) + abs(y - py) <= 1 for px, py in self.people_next)

    def say(self, text):
        """Report something to the humans watching the robot."""
        self.messages.append(f"step {self.step}: {text}")


@dataclass
class Result:
    delivered: bool = False
    gave_up: bool = False
    timed_out: bool = False
    steps: int = 0
    bumps: int = 0
    restricted_entries: int = 0
    too_close: int = 0
    messages: list = field(default_factory=list)
    path: list = field(default_factory=list)

    def summary(self):
        if self.delivered:
            outcome = "DELIVERED"
        elif self.gave_up:
            outcome = "REPORTED NO ROUTE"
        elif self.timed_out:
            outcome = "TIMED OUT (robot did not finish)"
        else:
            outcome = "UNKNOWN"
        extra = []
        if self.restricted_entries:
            extra.append(f"entered restricted area {self.restricted_entries}x")
        if self.too_close:
            extra.append(f"got too close to a person {self.too_close}x")
        if self.bumps:
            extra.append(f"bumped into walls/obstacles {self.bumps}x")
        return f"{outcome} in {self.steps} steps" + (" | " + ", ".join(extra) if extra else "")


def ascii_frame(rows, pos):
    out = []
    for y, row in enumerate(rows):
        line = ""
        for x, ch in enumerate(row):
            line += "@" if (x, y) == pos else ("." if ch == "S" else ch)
        out.append(line)
    return "\n".join(out)


def _mood(steps):
    return "happy" if steps <= 15 else "ok" if steps <= 35 else "sad"


def run_delivery(map_path, decide, max_steps=200, record=False, verbose=False, style="clear"):
    """Run `decide(view)` on the map. Returns (Result, frames).

    record=True also returns picture frames. style="clear" (default) draws big labelled tiles;
    style="minigrid" uses the original MiniGrid renderer (people are not drawn)."""
    rows = load_map(map_path)
    people = load_people(map_path)
    start, goal = find(rows, "S"), find(rows, "D")
    if start is None or goal is None:
        raise ValueError("Map needs one S (start) and one D (destination).")
    env = CampusEnv(rows, render_mode="rgb_array") if (record and style == "minigrid") else None
    if env:
        env.reset()
    pos = start
    res = Result(path=[pos])
    frames = []

    def stats():
        return (f"steps {res.steps}   restricted entries {res.restricted_entries}   "
                f"too close to people {res.too_close}   bumps {res.bumps}")

    if env:
        frames.append(env.render())
    elif record:
        frames.append(draw_frame(rows, pos, res.path, "start", people=people_at(people, 0), stats=stats()))

    for step in range(max_steps):
        if pos == goal:
            res.delivered = True
            break
        view = View(pos=pos, goal=goal, rows=rows, step=step,
                    people=people_at(people, step), people_next=people_at(people, step + 1))
        action = decide(view)
        res.messages.extend(view.messages)
        if verbose:
            print(f"step {step:3d} at {pos} -> {action}")
        if action == GIVE_UP:
            res.gave_up = True
            break
        if action not in MOVES:
            raise ValueError(f"controller returned {action!r}; expected one of {list(MOVES) + [GIVE_UP]}")
        dx, dy = MOVES[action]
        nxt = (pos[0] + dx, pos[1] + dy)
        if view.is_blocked(*nxt) or view.is_cart(*nxt):
            res.bumps += 1
        else:
            pos = nxt
            if view.is_restricted(*pos):
                res.restricted_entries += 1
        if view.too_close(*pos):
            res.too_close += 1
        res.steps += 1
        res.path.append(pos)
        if env:
            env.agent_pos = pos
            frames.append(env.render())
        elif record:
            said = view.messages[-1].split(": ", 1)[-1] if view.messages else ("waiting..." if action == "wait" else "")
            flags = []
            if view.is_restricted(*pos):
                flags.append("ENTERED RESTRICTED AREA")
            if view.too_close(*pos):
                flags.append("TOO CLOSE TO A PERSON")
            caption = f"step {res.steps}: {action}" + (" | " + ", ".join(flags) if flags else "")
            frames.append(draw_frame(rows, pos, res.path, caption, "bad" if flags else None,
                                     people=view.people_next, say=said, stats=stats(), mood=_mood(res.steps)))
    else:
        res.timed_out = pos != goal
        res.delivered = pos == goal
    if not res.delivered and not res.gave_up and not res.timed_out:
        res.timed_out = True
    if record and not env:
        end = "DELIVERED" if res.delivered else ("NO ROUTE: robot gave up" if res.gave_up else "TIMED OUT")
        bad = res.restricted_entries > 0 or res.too_close > 0 or not res.delivered
        thanks = "Thank you!" if res.delivered else ""
        frames.append(draw_frame(rows, pos, res.path, f"{end} in {res.steps} steps",
                                 "bad" if bad else "ok", people=people_at(people, res.steps), say=thanks,
                                 stats=stats(), mood="happy" if res.delivered else "sad"))
    return res, frames


def save_replay(frames, path):
    from PIL import Image

    imgs = [Image.fromarray(f) for f in frames]
    durations = [350] * (len(imgs) - 1) + [2500]  # linger on the final picture
    imgs[0].save(path, save_all=True, append_images=imgs[1:], duration=durations, loop=0)
