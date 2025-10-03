import aiohttp
import asyncio


async def api_send(url: str, id: int, body: dict={}):
    print(f"Отправляю {id}")
    async with aiohttp.ClientSession() as session:
        async with session.post(url, json=body, headers={"Content-Type": "application/json"}) as response:
            print(f"Status: {response.status}")
            print(await response.json())


async def main():
    async with asyncio.TaskGroup() as tg:
        for id in range(101, 1001):
            user_data = {
                "name": f"user_{id}",
                "surname": f"user_{id}",
                "login": f"user_{id}",
                "password": f"user_{id}",
            }
            tg.create_task(api_send("http://127.0.0.1:8000/users/register", id, user_data))


if __name__ == "__main__":
    asyncio.run(main())