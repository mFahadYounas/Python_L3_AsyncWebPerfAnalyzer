from src.utils import load_links_csv
import aiohttp
import asyncio


async def main():
    link_list = load_links_csv("assets/links_for_project.csv")

    async with aiohttp.ClientSession() as session:
        task = asyncio.create_task(session.get(link_list[0]))
        result = await task

    print(await result.json())


if __name__ == "__main__":
    asyncio.run(main())
