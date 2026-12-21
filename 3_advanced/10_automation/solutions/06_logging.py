"""Solution: Logging

Try exercises/06_logging.py yourself before reading this.
"""

import logging
import tempfile
from pathlib import Path


def make_file_logger(name, path, level=logging.INFO):
    """Return a logger called name that writes '<LEVEL> <message>' lines to the file at path.
    Set the logger's level to level and add a FileHandler with that format."""
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.propagate = False
    handler = logging.FileHandler(path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
    logger.addHandler(handler)
    return logger


def count_levels(log_text):
    """Count lines per level in text like 'INFO started\\nERROR failed\\n'. Return a dict."""
    counts = {}
    for line in log_text.splitlines():
        if line.strip():
            level = line.split()[0]
            counts[level] = counts.get(level, 0) + 1
    return counts


def demo():
    path = Path(tempfile.mkdtemp()) / "test.log"
    log = make_file_logger("exercise", path)
    log.debug("hidden")
    log.info("start")
    log.warning("careful")
    log.info("end")
    for h in log.handlers:
        h.close()
    return path.read_text(encoding="utf-8")


# ---- checking helpers: you do not need to change anything below this line ----
def check(name, func, expected):
    """Run func() and print PASS if it returns expected, otherwise FAIL."""
    try:
        got = func()
    except Exception as error:  # a crash counts as a FAIL, with the reason
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")
        return
    try:
        status = "PASS" if got == expected else "FAIL"
        print(f"{status}  {name}: got {got!r}, expected {expected!r}")
    except Exception as error:
        print(f"FAIL  {name}: raised {type(error).__name__}: {error}")


if __name__ == "__main__":
    check("file logger", demo, "INFO start\nWARNING careful\nINFO end\n")
    check("count_levels", lambda: count_levels("INFO a\nERROR b\nINFO c\n"), {"INFO": 2, "ERROR": 1})
