from src.utils import (
    load_links_csv,
    link_batch_gen,
    fetch_link_batch,
)
import asyncio
from aiohttp import ClientSession
import time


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
    asyncio.run(main())
