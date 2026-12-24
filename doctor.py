"""Setup Doctor: python doctor.py

Checks your tools and says how to fix anything that is missing. It changes nothing.
"""

import shutil
import subprocess
import sys


def git_config(key):
    r = subprocess.run(["git", "config", "--get", key], capture_output=True, text=True, check=False)
    return r.stdout.strip()


def main():
    problems = []
    if sys.version_info < (3, 10):
        problems.append("Python is too old. Install Python 3.11 from python.org, and tick 'Add python to PATH'.")
    if not shutil.which("git"):
        problems.append("Git is missing. Install it from git-scm.com.")
    else:
        if not git_config("user.name"):
            problems.append('Git does not know your name. Type: git config --global user.name "Your Name"')
        if not git_config("user.email"):
            problems.append('Git does not know your email. Type: git config --global user.email "you@example.com"')
    if not shutil.which("code"):
        problems.append("VS Code's 'code' command is not on your PATH. It still works, but the Take me there button will not.")
    if problems:
        print("Fix these, then run python doctor.py again:")
        for p in problems:
            print(" -", p)
        return 1
    print("Your workshop is ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
