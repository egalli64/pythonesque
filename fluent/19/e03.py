"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Spinner with processes
"""
import itertools
from multiprocessing import Process, Event
from multiprocessing import synchronize
from e01 import slow


def spin(msg: str, done: synchronize.Event) -> None:
    """Meant to run in a different process. The input event is used for synchronization."""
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


def supervisor() -> int:
    """Orchestrator for spinner and slow"""
    # this a multiprocessing.synchronize.Event, returned by the multiprocessing.Event _function_
    done = Event()
    # same as for MT, but here is a Process object
    spinner = Process(target=spin, args=('thinking!', done))
    print('spinner object:', spinner)
    spinner.start()
    result = slow()

    done.set()
    spinner.join()

    return result


def main() -> None:
    # just delegate the job to the supervisor
    result = supervisor()
    print('Answer:', result)


if __name__ == '__main__':
    main()
