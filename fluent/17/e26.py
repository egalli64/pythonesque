"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

The 'yield from' return value
"""


def sub_gen():
    """Meant to be used in another generator."""
    yield 1.1
    yield 1.2
    return 'Done!'


def gen_from():
    """yield from hides the for loop."""
    yield 1
    result = yield from sub_gen()
    print('sub-generator:', result)
    yield 2


if __name__ == '__main__':
    for x in gen_from():
        print(x)
