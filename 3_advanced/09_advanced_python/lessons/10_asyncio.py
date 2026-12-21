# Lesson: Asyncio
# Run it from the repo root:  python 3_advanced/09_advanced_python/lessons/10_asyncio.py

"""asyncio runs many waiting tasks on ONE thread. async def makes a coroutine; await pauses it
while it waits, letting other tasks run. Used for web servers, chat bots and many network calls."""

import asyncio
import time


async def make_tea(name, seconds):
    print(f"  start {name}")
    await asyncio.sleep(seconds)            # waiting without blocking other tasks
    print(f"  {name} ready")
    return name


async def main():
    start = time.perf_counter()
    first = await make_tea("green tea", 0.2)     # one at a time
    print("got", first)

    results = await asyncio.gather(              # several at the same time
        make_tea("black tea", 0.3),
        make_tea("mint tea", 0.1),
        make_tea("chai", 0.2),
    )
    print("got", results)
    print(f"total: {time.perf_counter() - start:.2f}s (not 0.8s)")

    try:
        await asyncio.wait_for(make_tea("slow tea", 5), timeout=0.1)
    except TimeoutError:
        print("gave up waiting for slow tea")


asyncio.run(main())                         # start the event loop
