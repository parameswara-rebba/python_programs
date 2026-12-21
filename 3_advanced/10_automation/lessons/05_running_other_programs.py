# Lesson: Running other programs
# Run it from the repo root:  python 3_advanced/10_automation/lessons/05_running_other_programs.py

"""subprocess runs other programs (git, python, any command) from Python and captures what they print."""

import subprocess
import sys

result = subprocess.run(
    [sys.executable, "--version"],      # pass the command as a list: program, then arguments
    capture_output=True,                # keep what it prints
    text=True,                          # as str, not bytes
)
print("exit code:", result.returncode)  # 0 means success
print("output:", (result.stdout or result.stderr).strip())

result = subprocess.run([sys.executable, "-c", "print(6 * 7)"], capture_output=True, text=True)
print("python -c says:", result.stdout.strip())

result = subprocess.run([sys.executable, "-c", "import sys; sys.exit(3)"])
print("a failing command returns", result.returncode)

try:
    subprocess.run([sys.executable, "-c", "raise SystemExit(1)"], check=True)   # check=True raises on failure
except subprocess.CalledProcessError as e:
    print("CalledProcessError, exit code", e.returncode)

git = subprocess.run(["git", "--version"], capture_output=True, text=True)
print("git:", git.stdout.strip() or "not found")
# Avoid shell=True with text you did not write yourself: it can run unexpected commands.
