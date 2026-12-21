# Lesson: os and the environment
# Run it from the repo root:  python 3_advanced/10_automation/lessons/01_os_and_environment.py

"""The os and sys modules tell you about the computer and the running program."""

import os
import platform
import sys
from pathlib import Path

print("Operating system:", platform.system(), platform.release())
print("Python:", sys.version.split()[0], "at", Path(sys.executable).name)
print("Current folder:", Path.cwd().name)
print("Home folder exists:", Path.home().exists())
print("CPU cores:", os.cpu_count())

# Environment variables: settings passed to programs by the system or the shell
print("PATH has", len(os.environ.get("PATH", "").split(os.pathsep)), "folders")
print("MY_SETTING:", os.environ.get("MY_SETTING", "(not set)"))   # .get with a default is safest
os.environ["MY_SETTING"] = "on"                                    # only for this program and its children
print("MY_SETTING now:", os.getenv("MY_SETTING"))

# Keep secrets (API keys, passwords) in environment variables, never in your code or in git.
# In Git Bash:  export API_KEY=...   then read it with os.environ["API_KEY"]

print("Script arguments:", sys.argv)
