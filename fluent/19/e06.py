"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Asynchronous spinner /3 - a rogue coro
"""
import time


async def slow() -> int:
    """This is a misbehaving coro"""
    # no await, the control stays here: the spinner can't but in
    time.sleep(3)
    return 42
