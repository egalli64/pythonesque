"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

A custom context manager example
"""
import sys


class LookingGlass:
    def __enter__(self) -> str:
        """Monkey patch of sys.stdout.write"""
        # cache the original sys.stdout.write
        self.original_write = sys.stdout.write
        # use instead our local method
        sys.stdout.write = self.reverse_write
        # just for demonstration purpose
        return 'JABBERWOCKY'

    def reverse_write(self, text: str) -> None:
        """Call the original write function with the reversed text"""
        self.original_write(text[::-1])

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Accept the info to manage an exception raised in the context, or None"""
        # restore the original patched function
        sys.stdout.write = self.original_write
        # here only this exception leads to a specific management
        if exc_type is ZeroDivisionError:
            print('Please DO NOT divide by zero!')
            # signal that the exception has been handled
            return True
        # the eventual exception has not been handled
        return False
