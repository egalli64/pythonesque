"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Refactor arithmetic_progression by itertools
"""
import itertools


def arithmetic_progression(begin, step, end=None):
    """generator for a progression from begin to end (None means no end), for the given step"""
    type_result = type(begin + step)
    first = type_result(begin)
    gen = itertools.count(first, step)
    if end is None:
        return gen
    return itertools.takewhile(lambda n: n < end, gen)


if __name__ == '__main__':
    # a generic number sequence generator
    seq_gen = itertools.count(1.0, .5)
    for i in range(4):
        print(next(seq_gen), end=', ')
    print("...")

    # bound count()
    seq_gen = itertools.takewhile(lambda n: n < 3, itertools.count(1.0, .5))
    print(list(seq_gen))

    # use itertools to create a generator in a function
    print(list(arithmetic_progression(1.0, .5, 3)))
