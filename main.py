from src.utils import load_links_csv, link_batch_gen
import asyncio
from asyncio import Task
from aiohttp import ClientSession, ClientResponse
import time
import json


async def fetch_link(session: ClientSession, link: str):
    start = time.perf_counter()
    result = await session.get(link)
    end = time.perf_counter()
    print(f"Time to fetch link {link} = {end - start}s")
    return result


async def fetch_link_batch(
    link_list: list[str], max_tasks: int, session: ClientSession, batch_num: int
):
    num_of_tasks = 1
    tasks: list[Task[ClientResponse]] = []
    json_responses = []
    try:
        async with asyncio.TaskGroup() as tg:
            for link in link_list:
                if num_of_tasks <= max_tasks:
                    task = tg.create_task(fetch_link(session, link))
                    tasks.append(task)
                    num_of_tasks += 1
                else:
                    break

        for task in tasks:
            result = task.result()
            json_data = await result.json()
            json_responses.append(json_data)

        with open(f"storage/json_batch_{batch_num}.json", "w") as jf:
            json.dump(json_responses, jf, indent=2)

    except ExceptionGroup as eg:
        for exc in eg.exceptions:
            print(f"Error: {exc}")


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
