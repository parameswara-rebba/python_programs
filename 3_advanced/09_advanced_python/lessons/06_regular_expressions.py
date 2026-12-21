# Lesson: Regular expressions
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/06_regular_expressions.py

"""Regular expressions (the re module) find and change text that matches a pattern.

Common pieces:  \\d digit   \\w letter/digit/_   \\s space   .  any character
                +  one or more   *  zero or more   ?  optional   {3}  exactly 3
                [abc] one of these   ^ start   $ end   ( ) capture a group
Always write patterns as raw strings: r"..."
"""

import re

text = "Call 555-1234 or 555-9876. Email ada@example.com or bob@test.org."

print(re.findall(r"\d{3}-\d{4}", text))                 # every phone number
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))          # every email (simplified)

match = re.search(r"(\w+)@(\w+)\.com", text)            # the first match, with groups
if match:
    print(match.group(0), "| user:", match.group(1), "| domain:", match.group(2))

print(re.sub(r"\d", "#", "PIN 4821"))                    # replace: PIN ####
print(re.split(r"[,;\s]+", "a, b;c  d"))                 # split on several separators
print(bool(re.fullmatch(r"[A-Z]{2}\d{4}", "AB1234")))    # does the WHOLE string match?

date = re.compile(r"(?P<day>\d{2})/(?P<month>\d{2})/(?P<year>\d{4})")   # named groups
m = date.search("Due 21/12/2026")
print(m.group("year"), m.groupdict())
