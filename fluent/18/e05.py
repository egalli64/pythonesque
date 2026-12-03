"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

A custom context manager by decorated generator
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

    # the generator pauses here while the "with" block executes
    yield 'JABBERWOCKY'

    # exiting: restore the original patched function
    sys.stdout.write = original_write
