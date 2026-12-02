"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Sub-generators with yield from
"""


def sub_gen():
    """Meant to be used in another generator."""
    yield 1.1
    yield 1.2


def gen():
    """Uses the sub generator."""
    yield 1
    for i in sub_gen():
        yield i
    yield 2


def gen_from():
    """yield from hides the for loop."""
    yield 1
    yield from sub_gen()
    yield 2


if __name__ == '__main__':
    print("'yield from' improves readability for sub-generators.")
    for x, y in zip(gen(), gen_from()):
        assert x == y
