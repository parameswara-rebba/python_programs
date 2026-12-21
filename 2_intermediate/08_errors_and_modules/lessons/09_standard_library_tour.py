# Lesson: Standard library tour
# Run it from the repo root:  python 2_intermediate/08_errors_and_modules/lessons/09_standard_library_tour.py

"""A quick tour of standard-library modules you will use all the time. No installing needed."""

import math, random, statistics, datetime, time, os, sys, string, itertools, textwrap, uuid

print("math:", math.floor(2.7), math.ceil(2.1), math.gcd(12, 18), math.factorial(5))
random.seed(1)                                      # same "random" numbers every run
print("random:", random.randint(1, 10), random.choice("abc"), random.sample(range(10), 3))
print("statistics:", statistics.mean([1, 2, 3, 4]), statistics.median([3, 1, 2]))

today = datetime.date(2026, 12, 21)
print("datetime:", today + datetime.timedelta(days=10), today.strftime("%A %d %B %Y"))
start = time.perf_counter(); time.sleep(0.01)
print(f"time: slept {time.perf_counter() - start:.2f}s")

print("os:", os.name, os.path.join("folder", "file.txt"))
print("sys:", sys.version_info.major, sys.platform)
print("string:", string.ascii_uppercase[:5], string.digits)
print("itertools:", list(itertools.combinations("ABC", 2)))
print("textwrap:", textwrap.shorten("A rather long sentence that will not fit", width=20))
print("uuid:", len(str(uuid.uuid4())), "characters")

# Also worth knowing: json, csv, pathlib, shutil, re, collections, functools,
# logging, argparse, subprocess, unittest, sqlite3, urllib, zipfile, hashlib.
