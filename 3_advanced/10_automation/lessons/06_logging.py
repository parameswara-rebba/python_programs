# Lesson: Logging
# Run it from the repo root:  python 3_advanced/10_automation/lessons/06_logging.py

"""logging is a better print() for programs: levels, timestamps, and output to files.

Levels, from least to most serious: DEBUG, INFO, WARNING, ERROR, CRITICAL.
"""

import logging
import sys
import tempfile
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,                                     # show INFO and above
    format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
    stream=sys.stdout,
)
log = logging.getLogger("backup")                           # one named logger per module is common

log.debug("not shown: below INFO")
log.info("Backup started")
log.warning("Disk is 85%% full")                            # %% prints a single %
log.error("Could not copy %s", "photo.jpg")                 # pass values as arguments

try:
    1 / 0
except ZeroDivisionError:
    log.exception("Something went wrong")                   # logs the traceback too

log_file = Path(tempfile.mkdtemp()) / "app.log"             # also write to a file
handler = logging.FileHandler(log_file, encoding="utf-8")
handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
log.addHandler(handler)
log.info("This line goes to the screen and the file")
handler.close()
print("file contains:", log_file.read_text(encoding="utf-8").strip())
