import asyncio
import unittest

from work import run_jobs


def batch(names):
    started = []

    async def worker(name):
        started.append(name)
        await asyncio.sleep(0)
        if len(started) != len(names):
            raise AssertionError("Start all jobs before waiting for results")
        return name.upper()

    results = asyncio.run(run_jobs(names, worker))
    if sorted(started) != sorted(names):
        raise AssertionError("Run each requested job exactly once")
    return results


class Challenge(unittest.TestCase):
    def test_example(self):
        self.assertEqual(batch(["sync", "save"]), ["SYNC", "SAVE"])

    def test_edge_case(self):
        self.assertEqual(batch([]), [])

    def test_variation(self):
        self.assertEqual(batch(["sync", "sync"]), ["SYNC", "SYNC"])


if __name__ == "__main__":
    unittest.main()
