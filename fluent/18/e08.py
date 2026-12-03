"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Smoke test for the e07 example
"""
from e07 import looking_glass


@looking_glass()
def verse(s: str) -> None:
    """a function executed in the looking_glass context manager"""
    print(s)
    # the ZeroDivisionError is managed by the context manager
    x = 7 / 0


message = "The time has come"
verse(message)
print(message)
