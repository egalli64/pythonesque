"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Fix the custom context manager by decorated generator adding the exception management
"""
import contextlib
import sys


@contextlib.contextmanager
def looking_glass():
    """Context manager by decorated generator"""

    def reverse_write(text: str) -> None:
        """Call the original write function with the reversed text"""
        original_write(text[::-1])

    # entering: cache the original sys.stdout.write
    original_write = sys.stdout.write
    # use instead our local method
    sys.stdout.write = reverse_write

    # msg is used both as flag for exception caught and to store the message to print - keep the code simpler
    msg = ''
    try:
        # the generator pauses here while the "with" block executes
        yield 'JABBERWOCKY'
    except ZeroDivisionError:
        msg = 'Please DO NOT divide by zero!'
    finally:
        # exiting: restore the original patched function
        sys.stdout.write = original_write
        if msg:
            print(msg)
