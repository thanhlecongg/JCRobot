# Your robot project (workshop day)

You already set up your laptop before the workshop (the **environment** folder, the one with `check_env.py`). Today you put this project **inside that folder** and use the same box.

## Open it (first time, about 5 minutes)
1. Docker Desktop must say **Engine running**.
2. VS Code → **File → Open Recent** (or Open Folder…) → your **environment** folder (the one with `check_env.py`) → **Reopen in Container**. Wait until the bottom-left shows **Dev Container**.
3. Terminal → **Terminal → New Terminal**, then type:
   ```
   git clone https://github.com/thanhlecongg/JCRobot.git robot
   cd robot
   code .
   ```
   `code .` opens the **robot** folder in its own VS Code window. **Work in that window from now on**: its terminals
   already start in the robot folder. If VS Code offers **Reopen in Container** there and the bottom-left already
   shows **Dev Container**, ignore it.
4. In the robot window: **Terminal → New Terminal**, run `python check.py`. This creates the file **`.env`** for your key.
5. Your instructor or TA gives you an **access key**. In the Explorer, open **`.env`**, replace `paste-your-key-here` with your key, and **Save**.
6. Run `python check.py` again. It says `note access key saved`. Click **+** in the terminal panel to open a NEW terminal and run `python check.py` once more: you must see `note access key found` and `All checks passed`.

**After lunch (or after a restart):** Docker Desktop running → VS Code → **File → Open Recent → robot [Dev Container]**.

(Staying in the environment window instead? Then every new terminal starts in the environment folder: always type `cd robot` first, before `codex`, `python run.py`, `python save.py` or `pytest`.)

## Every day work (inside `robot`)
| Do this | How |
|---|---|
| Go to the project | **File → Open Recent → robot [Dev Container]** (terminals there start in the robot folder) |
| Find a prompt to copy | Open **robot/PROMPTS.md** (Explorer) → copy the prompt the slide names (P1, P2, …) → paste into `codex`, fill the `___` |
| Start the coding agent | Terminal → `codex` (from the `robot` folder). Type your request and press Enter. It asks you to approve changes: read, then choose Yes or No. Quit with `Ctrl+C` twice (or `/quit`). |
| Check setup | Terminal → `python check.py` |
| Run a map | Terminal → `python run.py maps/A1.txt --replay` (GIF appears in `robot/out/`; click it to watch) |
| Run all tests | Terminal → `python -m pytest -q` |
| Save (after every good step) | Terminal → `python save.py "what we did"` (see all saves: `python save.py --list`) |
| See what the agent changed | Source Control icon (left bar) → the **robot** repository → click a file to see the difference |
| Undo one file's change | Source Control → right-click the file → **Discard Changes** (or ask a TA) |
| Throw away everything since the last save | Terminal → `python save.py --back` (type `YES`; a TA can still get it back) |
| Stuck at a dead end | Ask a TA. Together you may run `python checkpoint.py N` (N = the sprint you want to start): it saves your robot, then gives you a working one |

## Your tests (`tests/test_template.py`)
| Group | Where | How to turn it on |
|---|---|---|
| Public tests, 8 per sprint | `tests/public/sprint1/` … `tests/public/sprint6/` (+ the classics `maps/A1.txt` …). Sprint 4 adds no new tests. | Change `SPRINT = 1` to the sprint you are in. All earlier sprints keep running. |
| HARD tests, 4–8 per sprint | `tests/hard/sprint1/` … `tests/hard/sprint6/` (no `sprint4/`) | When your teacher says so: `HARD = [1]`, later `HARD = [1, 2]` … (see `tests/hard/README.md`) |
| Your own maps | `maps/mine*.txt` | Add a row to `MY_CASES` (prompt **P5**). Write the expected result first. |

Sprint 3 is about tricky tests. First, **make maps of your own that you think will break the robot** (prompt **P8**, or type them yourself) and add them to `MY_CASES`. If one breaks it, you found a bug: P9, then P14. After the map battle with your neighbours, set `SPRINT = 3`: that turns on our **8 example tricks** in `tests/public/sprint3/` (the first line of each map says what the trick is). Did you think of them? Fix until every test passes, then save.

Sprint 4 is about fixing bugs with evidence. Every robot has different bugs, so use the same steps for each one: find a failing test, run it alone with `--replay`, send **P9** and write the cause in ONE sentence, send **P14** for the smallest fix of that cause, then re-run ALL tests. Write it in the Bug log in DESIGN.md.

Edit `controller.py` **through the agent** (it will ask you to approve changes: read them first). Maps are in `maps/`. Your private key lives in `robot/.env` (Git never uploads this file): never share it, photograph it, or upload it. Save after every good step with `python save.py "what we did"`: a save is your undo button. (`save.py` never saves `.env`.)

## Other ways to open it
- **No environment folder?** Clone or download this repository anywhere, open the folder itself in VS Code and choose **Reopen in Container** (it has its own `.devcontainer`). The key goes in the same `.env` file; run `python check.py` as above.
- **Windows: do not use OneDrive or Desktop.**
