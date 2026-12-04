"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Spinner with threads, part 2
"""
from threading import Thread, Event
from e01 import spin, slow


def supervisor() -> int:
    """Orchestrator for spinner and slow"""
    # threading.Event provides a simple way to coordinate threads activity
    done = Event()
    # create a thread specifying its target function and its arguments
    spinner = Thread(target=spin, args=('thinking!', done))
    print('spinner object:', spinner)
    # start the spinner thread
    spinner.start()
    # call the function that would generate the result, slow but simulating a blocking IO operation
    result = slow()

    # signal the spinner that it should terminate, then join on it
    done.set()
    spinner.join()

    return result


def main() -> None:
    # just delegate the job to the supervisor
    result = supervisor()
    print('Answer:', result)


if __name__ == '__main__':
    main()
