from src.utils import (
    load_links_csv,
    link_batch_gen,
    fetch_link_batch,
)
from aiohttp import ClientSession
import asyncio
import time
import pstats
import cProfile

"""
    Time Complexity: A task is created for each link hence, O(n) where n is number of links is the runtime complexity
"""


async def main():
    link_list = load_links_csv("assets/links_for_project.csv")
    if not link_list:
        return

    link_gen = link_batch_gen(link_list, 10)

    max_tasks = 10

    async with ClientSession() as session:
        batch_num = 1
        for link_batch in link_gen:
            start = time.perf_counter()
            await fetch_link_batch(link_batch, max_tasks, session, batch_num)
            end = time.perf_counter()
            print(f"Time per batch requests: {end - start}s")
            batch_num += 1


if __name__ == "__main__":
    with cProfile.Profile() as profile:
        asyncio.run(main())

    results = pstats.Stats(profile)
    results.dump_stats("cprof_main.prof")
