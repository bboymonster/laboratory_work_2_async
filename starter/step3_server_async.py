"""Шаг 3б. Сервер ждёт несколько ответов одновременно."""

import asyncio

from step3_server import CLIENTS
from timer import log, print_time


async def handle_request(client: str, duration: float) -> None:
    log(f"{client}: запрос принят")
    await asyncio.sleep(duration)
    log(f"{client}: ответ отправлен")


async def main() -> None:
    requests = [handle_request(client, duration) for client, duration in CLIENTS]
    await asyncio.gather(*requests)


if __name__ == "__main__":
    with print_time():
        asyncio.run(main())
