"""See a coroutine pause while its caller does other work."""
import argparse
import asyncio


async def worker(name, ready):
    print(f"{name}: waiting")
    await ready.wait()
    print(f"{name}: running")
    return name.upper()


async def main(name):
    ready = asyncio.Event()
    job = asyncio.create_task(worker(name, ready))
    await asyncio.sleep(0)
    print("Controller: ready")
    ready.set()
    print("Result:", await job)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    asyncio.run(main(parser.parse_args().name))
