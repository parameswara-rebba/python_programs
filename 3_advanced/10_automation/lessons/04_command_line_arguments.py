# Lesson: Command line arguments
# Run it from the repo root:  python 3_advanced/10_automation/lessons/04_command_line_arguments.py

"""Let people control your script from the command line. sys.argv for simple cases, argparse for real tools.

Try it:
    python 3_advanced/10_automation/lessons/04_command_line_arguments.py report.txt --lines 5 --verbose
    python 3_advanced/10_automation/lessons/04_command_line_arguments.py --help
"""

import argparse
import sys

print("sys.argv:", sys.argv)            # [script name, argument 1, argument 2, ...]

parser = argparse.ArgumentParser(description="Show the first lines of a file.")
parser.add_argument("filename", nargs="?", default="example.txt", help="the file to read")
parser.add_argument("-n", "--lines", type=int, default=10, help="how many lines to show")
parser.add_argument("-v", "--verbose", action="store_true", help="print extra details")
args = parser.parse_args()              # reads sys.argv, shows errors and --help for you

print("filename:", args.filename)
print("lines:", args.lines, type(args.lines).__name__)
print("verbose:", args.verbose)

# parse_args can also take a list, which is handy for testing:
test_args = parser.parse_args(["notes.md", "--lines", "3"])
print(test_args)
