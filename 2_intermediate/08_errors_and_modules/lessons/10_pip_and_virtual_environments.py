# Lesson: Pip and virtual environments
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/10_pip_and_virtual_environments.py

"""pip installs packages from PyPI (pypi.org). A virtual environment keeps each project's packages separate.

Commands to run in Git Bash (not inside Python), from your project folder:

    python -m venv .venv                 # create a virtual environment in .venv
    source .venv/Scripts/activate        # turn it on (Git Bash on Windows)
                                         # (Mac/Linux: source .venv/bin/activate)
    python -m pip install requests       # install a package into it
    python -m pip list                   # see what is installed
    python -m pip freeze > requirements.txt   # save the exact versions
    python -m pip install -r requirements.txt # install them again elsewhere
    deactivate                           # turn it off

This repo's .gitignore already ignores .venv/, so it is never committed.
Everything in this course uses only the standard library, so you do not need pip yet.
"""

import sys
import importlib.util

in_venv = sys.prefix != sys.base_prefix
print("Python:", sys.version.split()[0])
print("Inside a virtual environment:", in_venv)
print("Packages are installed under:", sys.prefix)

for name in ["json", "requests", "pytest"]:
    found = importlib.util.find_spec(name) is not None
    print(f"  {name:<9} {'available' if found else 'not installed'}")
