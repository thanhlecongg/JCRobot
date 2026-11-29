"""Run your robot on a map:  python run.py maps/A1.txt   (add --replay to save a GIF in out/)"""
import argparse
import importlib
import os

import robotlib


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("map")
    ap.add_argument("--controller", default="controller", help="module name (default: controller)")
    ap.add_argument("--replay", action="store_true", help="save out/<map>.gif")
    ap.add_argument("--max-steps", type=int, default=200)
    ap.add_argument("-v", "--verbose", action="store_true")
    ap.add_argument("--style", choices=["clear", "minigrid"], default="clear", help="replay look (default: clear)")
    a = ap.parse_args()

    module = importlib.import_module(a.controller)
    res, frames = robotlib.run_delivery(a.map, module.decide, a.max_steps, record=a.replay, verbose=a.verbose, style=a.style)

    rows = robotlib.load_map(a.map)
    print(robotlib.ascii_frame(rows, res.path[-1]))
    for m in res.messages:
        print("robot says:", m)
    print(res.summary())
    if a.replay and frames:
        os.makedirs("out", exist_ok=True)
        out = os.path.join("out", os.path.splitext(os.path.basename(a.map))[0] + ".gif")
        robotlib.save_replay(frames, out)
        print("replay saved to", out)


if __name__ == "__main__":
    main()
