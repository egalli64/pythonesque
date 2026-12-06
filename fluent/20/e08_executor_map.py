"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

ThreadPoolExecutor.map
"""
import time
from concurrent import futures


def display(arg):
    """Prepend a timestamp to args and display the result: no lock on output stream !!!"""
    print(f"{time.strftime('[%H:%M:%S]')} {arg}")


def loiter(n: int) -> int:
    """sleeper, with tabs showing the sleeping time"""
    display(f'{'\t' * n}loiter({n}): doing nothing for {n}s...')
    time.sleep(n)
    display(f'{'\t' * n}loiter({n}): done.')
    # useless result, just to show how to collect them
    return n * 10


def main() -> None:
    display('Script starting.')
    executor = futures.ThreadPoolExecutor(max_workers=3)
    # submit 5 tasks on 3 workers
    results = executor.map(loiter, range(5))
    # since map() is a non-blocking call the results, a generator, is immediately printed
    display(f'results:{results}')
    display('Waiting for individual results:')
    # the implicit call on future result() is blocking, so the output is synchronized on it
    for i, result in enumerate(results):
        display(f'result {i}: {result}')


if __name__ == '__main__':
    main()
