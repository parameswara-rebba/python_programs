# Lesson: Threading and multiprocessing
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/09_threading_and_multiprocessing.py

"""Concurrency: do several things at once.

Threads are good when the work WAITS (downloads, files, sleep). Because of Python's GIL, threads do
not speed up pure number-crunching; for that, use processes (multiprocessing / ProcessPoolExecutor).
concurrent.futures gives one simple interface for both.
"""

import threading
import time
from concurrent.futures import ThreadPoolExecutor


def fake_download(name):
    time.sleep(0.3)                         # pretend to wait for the network
    return f"{name} done"


start = time.perf_counter()
results = [fake_download(n) for n in ["a", "b", "c", "d"]]
print(f"one at a time: {time.perf_counter() - start:.2f}s", results)

start = time.perf_counter()
with ThreadPoolExecutor(max_workers=4) as pool:
    results = list(pool.map(fake_download, ["a", "b", "c", "d"]))
print(f"with 4 threads: {time.perf_counter() - start:.2f}s", results)

# Threads that change shared data need a Lock, or updates can be lost
counter = 0
lock = threading.Lock()


def add_many():
    global counter
    for _ in range(100_000):
        with lock:
            counter += 1


threads = [threading.Thread(target=add_many) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()                                # wait for every thread to finish
print("counter:", counter)
