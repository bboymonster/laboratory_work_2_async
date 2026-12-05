"""Шаг 2. Сравнение await в цикле и asyncio.gather."""

import argparse
import asyncio

from timer import print_time


async def work(n: int) -> None:
    print(f"start {n}")
    await asyncio.sleep(1)
    print(f"done {n}")


async def main(sequential: bool = False) -> None:
    if sequential:
        for n in range(1, 11):
            await work(n)
        return

    coroutines = [work(n) for n in range(1, 11)]
    await asyncio.gather(*coroutines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Сравнение двух вариантов asyncio")
    parser.add_argument("--sequential", action="store_true", help="Запустить шаг 2а")
    args = parser.parse_args()

    with print_time():
        asyncio.run(main(sequential=args.sequential))
