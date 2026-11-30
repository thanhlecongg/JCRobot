"""save.py - the only Git command you need today.

  python save.py "Sprint 1 done"   save everything (a "commit") with that message
  python save.py                   save with the message "Save at HH:MM"
  python save.py --list            show all your saves, newest first
  python save.py --back            throw away every change since your last save
                                   (a TA can still get it back)

A save is your undo button: save after every good step.
Your private key file .env is NEVER saved.
"""
import os
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
# If git has no name/email set up, save as a generic student (nothing is uploaded).
NO_NAME = ["-c", "user.name=Student", "-c", "user.email=student@workshop.local"]

# The Dev Container clock runs on UTC. Show Singapore time unless a time zone was chosen.
if not os.environ.get("TZ") and time.timezone == 0 and hasattr(time, "tzset") \
        and os.path.exists("/usr/share/zoneinfo/Asia/Singapore"):
    os.environ["TZ"] = "Asia/Singapore"
    time.tzset()


def now():
    return time.strftime("%H:%M")


def say(text=""):
    print(text, flush=True)


def stop(text):
    say(text)
    sys.exit(1)


def git(*args, check=True):
    """Run one git command inside the robot folder and return its output."""
    try:
        res = subprocess.run(["git", *args], cwd=HERE, capture_output=True, text=True)
    except FileNotFoundError:
        stop("Git is not installed here. Are you inside the Dev Container? Ask a TA.")
    if check and res.returncode != 0:
        say("Git said something went wrong:")
        say("  " + (res.stderr or res.stdout).strip().replace("\n", "\n  "))
        stop("Nothing was changed by save.py. Ask a TA and show them this message.")
    return res


def who():
    """Extra settings so a save also works when git does not know your name yet."""
    extra = ["-c", "commit.gpgsign=false"]
    if not git("config", "user.name", check=False).stdout.strip() or \
       not git("config", "user.email", check=False).stdout.strip():
        extra += NO_NAME
    return extra


def check_folder():
    """Stop with a clear message unless we are inside the robot folder (a git repository)."""
    cwd = os.path.realpath(os.getcwd())
    here = os.path.realpath(HERE)
    inside = cwd == here or cwd.startswith(here + os.sep)
    if not inside or not os.path.exists(os.path.join(HERE, ".git")):
        stop("You are not in the robot folder. Type cd robot first.")
    if git("rev-parse", "--show-toplevel", check=False).returncode != 0:
        stop("This robot folder is not a Git project. Type cd robot first, or ask a TA.")


def has_saves():
    return git("rev-parse", "--verify", "-q", "HEAD", check=False).returncode == 0


def is_env(path):
    name = os.path.basename(path.strip().strip('"').rstrip("/"))
    return name == ".env" or name.startswith(".env.")


def protect_env():
    """Make sure no .env file (your private key) is in the save."""
    if os.path.exists(os.path.join(HERE, ".env")) and \
       git("check-ignore", "-q", ".env", check=False).returncode != 0:
        say("WARNING: .env (your private key) is not listed in .gitignore. save.py will still leave it out.")
    staged = git("diff", "--cached", "--name-only").stdout.splitlines()
    for path in [p for p in staged if is_env(p)]:
        if has_saves():
            git("reset", "-q", "HEAD", "--", path)
        else:
            git("rm", "-q", "--cached", "--", path)
        say(f"WARNING: {path} holds your private key, so it was NOT saved. (Good: never share it.)")
    tracked = [p for p in git("ls-files").stdout.splitlines() if is_env(p)]
    if tracked:
        say(f"WARNING: {', '.join(tracked)} was saved in an earlier save. Tell a TA now, before anything is uploaded.")


def something_to_save():
    return git("diff", "--cached", "--quiet", check=False).returncode != 0


def save(message, show_log=True, quiet=False):
    """Save everything (except .env). Returns True if a save was made."""
    git("add", "-A")
    protect_env()
    if not something_to_save():
        if not quiet:
            say("Nothing new to save since your last save.")
        return False
    git(*who(), "commit", "-q", "-m", message)
    say(f"Saved: {message}")
    if show_log:
        say()
        say("Your last 5 saves (newest first):")
        say(git("log", "-5", "--format=  %h  %ar  %s").stdout.rstrip())
    return True


def list_saves():
    if not has_saves():
        say("No saves yet. Make one with:  python save.py \"what we did\"")
        return
    lines = git("log", "--format=%h  %ar  %s").stdout.splitlines()
    say(f"All your saves, newest first ({len(lines)}):")
    for i, line in enumerate(lines, 1):
        say(f"{i:3}. {line}")
    say()
    say("To look at an old save, ask a TA (or ask the agent to show you, for example, \"git show <code>:controller.py\").")


def changes_since_save():
    """Changed, new or deleted files since the last save (ignores .env)."""
    out = git("status", "--porcelain", "-uall").stdout.splitlines()
    return [line for line in out if not is_env(line[3:].split(" -> ")[-1])]


def go_back():
    if not has_saves():
        stop("You have no saves yet, so there is nothing to go back to.")
    changes = changes_since_save()
    if not changes:
        say("Nothing to throw away: your files are exactly like your last save.")
        return
    last = git("log", "-1", "--format=%s  (%ar)").stdout.strip()
    say("This throws away EVERY change since your last save:")
    say(f"  last save: {last}")
    say("These files go back to how they were (new files disappear):")
    for line in changes[:20]:
        say("  " + line[3:])
    if len(changes) > 20:
        say(f"  ... and {len(changes) - 20} more")
    say("A TA can still get them back later. Your .env key is not touched.")
    try:
        answer = input("Type YES (capital letters) to throw them away: ").strip()
    except (EOFError, KeyboardInterrupt):
        answer = ""
    if answer != "YES":
        say("Cancelled. Nothing was changed.")
        return
    label = "thrown away at " + now()
    git(*who(), "stash", "push", "-u", "-q", "-m", label, "--", ".", ":(exclude,glob)**/.env")
    say(f"Done. Your files are back to your last save: {last}")
    say()
    say(f"The thrown-away changes are kept in a hidden box called \"{label}\".")
    say("To get them back, a TA types:  git stash list   (find it)   then   git stash pop")


def main(args):
    check_folder()
    if args and args[0] in ("-h", "--help"):
        say(__doc__.strip())
    elif args and args[0] == "--list":
        list_saves()
    elif args and args[0] == "--back":
        go_back()
    elif args and args[0].startswith("-"):
        stop(f"I do not know {args[0]}. Try:  python save.py \"what we did\"  or  --list  or  --back")
    else:
        message = " ".join(args).strip() or "Save at " + now()
        save(message)


if __name__ == "__main__":
    main(sys.argv[1:])
