"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Spinner with threads, part 1
"""
import itertools
import time
from threading import Event


def spin(msg: str, done: Event) -> None:
    """Meant to run in a different thread. The input event is used for synchronization."""
    # the displayed spinner, its second character changes each heartbeat
    status = f'\r- {msg}'

    # forever loop cycling on the characters in the string
    for char in itertools.cycle(r'\|/-'):
        print(status, end='', flush=True)
        # wait() returns True if the event is set by another thread. If the timeout elapses, it returns False
        if done.wait(.2):
            break
        else:
            status = '\r' + char + ' ' + msg

    # clean the status line
    blanks = ' ' * len(status)
    print(f'\r{blanks}\r', end='')


def slow() -> int:
    """Meant to run in the main thread. Simulate a slow job."""
    time.sleep(3)  # blocks the current thread and releases the GIL
    return 42
