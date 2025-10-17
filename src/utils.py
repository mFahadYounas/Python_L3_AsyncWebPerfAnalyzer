import csv
import os
import json
import asyncio
from asyncio import Task
from aiohttp import ClientSession, ClientResponse
import time


def load_links_csv(filename: str):
    link_list: list[str] = []
    try:
        with open(filename, "r") as csv_file:
            csv_reader = csv.reader(csv_file)
            next(csv_reader)
            for row in csv_reader:
                link_list.append(row[1])
    except FileNotFoundError:
        print("File not found!")
    return link_list


def link_batch_gen(link_list: list[str], max_batch_size: int):
    len_link_list = len(link_list)
    i = 0
    while i < len_link_list:
        yield link_list[i : i + max_batch_size]
        i += max_batch_size


def create_storage(folder_name: str):
    if not os.path.exists(f"{folder_name}"):
        os.mkdir(folder_name)


def save_content(content: dict, file_name: str):
    try:
        with open(file_name, "w") as jf:
            json.dump(content, jf, indent=2)
    except FileNotFoundError:
        print("Storage file not found!")


def log_perf_stats(link: str, start: float, end: float):
    print(f"link = {link} Time taken = {end - start}s")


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
