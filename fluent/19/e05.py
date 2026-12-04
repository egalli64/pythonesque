"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Asynchronous spinner /2
"""
import asyncio
import itertools


async def spin(msg: str) -> None:
    """A native coroutine that spins until canceled"""
    status = f'\r- {msg}'
    for char in itertools.cycle(r'\|/-'):
        print(status, end='', flush=True)
        try:
            # pause w/o blocking other coroutines
            await asyncio.sleep(.2)
        except asyncio.CancelledError:
            # a cancel request is sent to the task for this coro
            break
        else:
            status = f'\r{char} {msg}'

    blanks = ' ' * len(status)
    print(f'\r{blanks}\r', end='')


async def slow() -> int:
    """This is a coro, too"""
    await asyncio.sleep(3)
    return 42
