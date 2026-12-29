import asyncio


async def report(name):
    await asyncio.sleep(0)
    return name.upper()


print(asyncio.run(report("backup")))
