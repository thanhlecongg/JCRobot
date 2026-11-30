"""Your robot's brain. Ask your coding agent to improve decide().

decide(view) is called once per step. It must return one of:
  "up", "down", "left", "right", "wait"   -> move (or stay)
  "no_route"                              -> give up and report there is no way

view tells you: view.pos, view.goal, view.is_blocked(x, y) (walls), view.is_cart(x, y) (parked carts),
view.is_restricted(x, y),
view.width, view.height, and view.say("message") to explain what you are doing.
Afternoon (maps with people): view.people_next and view.too_close(x, y).
"""


def decide(view):
    # Starter: the robot does nothing. Replace this.
    return "wait"
