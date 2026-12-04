"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Asynchronous spinner /1
"""
import asyncio
from e05 import spin, slow


async def supervisor() -> int:
    """A native coro"""
    # asynchronously schedule the execution of the spin coro and return an instance of the task
    spinner = asyncio.create_task(spin('thinking!'))
    print('spinner object:', spinner)

    # the supervisor blocks on the slow call, when it returns, the spinner could be canceled.
    result = await slow()
    spinner.cancel()

    return result


def main() -> None:
    # start the event loop, then hangs waiting for supervisor to return, its result is passed back to main()
    result = asyncio.run(supervisor())
    print(f'Answer:', result)


if __name__ == '__main__':
    main()
