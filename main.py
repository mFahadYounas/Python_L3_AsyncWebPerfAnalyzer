from src.utils import load_links_csv
import aiohttp
import asyncio


async def fetch_data(id):
    print(f"Coroutine {id} starting to fetch data.")
    await asyncio.sleep(2)
    return {"id": id, "data": "sample"}


async def new_main():
    async with asyncio.TaskGroup() as tg:
        task = tg.create_task(fetch_data(1))
    result = task.result()  # result is guaranteed here

    print(result)


async def main():
    link_list = load_links_csv("assets/links_for_project.csv")

    async with aiohttp.ClientSession() as session:
        task = asyncio.create_task(session.get(link_list[0]))
        result = await task  # Bringing this await statement for task outside the context would mean connection is closed, data cannot be awaited

    print(await result.json())


if __name__ == "__main__":
    asyncio.run(main())
