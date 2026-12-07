"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Download flags of top 20 countries by population - async, mocking the connection
"""
import asyncio
import random
import time
from typing import Callable

POP20_CC: list[str] = 'CN IN US ID BR PK NG BD RU JP MX PH VN ET EG DE IR TR CD FR'.split()


async def download_one(cc: str) -> str:
    # mock an asynchronous call to download a flag
    await asyncio.sleep(random.uniform(.2, 2.0))
    print(cc, end=' ', flush=True)
    return cc


async def supervisor(cc_list: list[str]) -> int:
    # a list of coroutine objects
    to_do = [download_one(cc) for cc in sorted(cc_list)]
    # list of return values for the given awaitables in submission order
    futures = await asyncio.gather(*to_do)
    return len(futures)


def download_many(cc_list: list[str]) -> int:
    # entry point to an asyncio event loop, that is closed on its termination
    return asyncio.run(supervisor(cc_list))


def main(downloader: Callable[[list[str]], int]) -> None:
    t0 = time.perf_counter()
    count = downloader(POP20_CC)
    elapsed = time.perf_counter() - t0
    print(f'\n{count} downloads in {elapsed:.2f}s')


if __name__ == "__main__":
    main(download_many)
