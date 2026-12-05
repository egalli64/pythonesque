"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Asynchronous spinner /5 - running a rogue task
"""
import asyncio
from e05 import spin
from e06 import slow


async def supervisor() -> int:
    spinner = asyncio.create_task(spin('thinking!'))
    print('spinner object:', spinner)

    # once the control is passed to the slow task, nothing else could happen in the program
    result = await slow()
    # just as the slow terminates, the spinner task is canceled
    spinner.cancel()

    return result


def main() -> None:
    # start the event loop, then hangs waiting for supervisor to return, its result is passed back to main()
    result = asyncio.run(supervisor())
    print(f'Answer:', result)


if __name__ == '__main__':
    main()
