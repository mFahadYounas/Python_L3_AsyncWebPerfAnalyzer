from src.utils import (
    load_links_csv,
    link_batch_gen,
    create_storage,
    save_content,
    log_perf_stats,
)
import asyncio
from asyncio import Task
from aiohttp import ClientSession, ClientResponse
import time


async def fetch_link(session: ClientSession, link: str, stats_list_out: list[float]):
    stats_list_out[0] = time.perf_counter()
    result = await session.get(link)
    stats_list_out[1] = time.perf_counter()
    return result


async def fetch_link_batch(
    link_list: list[str], max_tasks: int, session: ClientSession, batch_num: int
):
    num_of_tasks = 1
    tasks: list[Task[ClientResponse]] = []
    status_codes = {}
    fetch_perf_stats: list[float] = [0.0, 0.0]
    try:
        async with asyncio.TaskGroup() as tg:
            for link in link_list:
                if num_of_tasks <= max_tasks:
                    task = tg.create_task(fetch_link(session, link, fetch_perf_stats))
                    task.add_done_callback(
                        lambda _: log_perf_stats(
                            link, fetch_perf_stats[0], fetch_perf_stats[1]
                        )
                    )
                    tasks.append(task)
                    num_of_tasks += 1
                else:
                    break

        for task in tasks:
            result = task.result()
            status_code = result.status
            str_url = str(result.real_url)
            status_codes[str_url] = status_code

        create_storage("storage")
        save_content(status_codes, f"storage/status_code_per_link_{batch_num}.json")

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
