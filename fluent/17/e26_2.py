"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

A 'yield from' example: homemade itertools.chain()
"""
import itertools


def chain(*iterables):
    for it in iterables:
        yield from it


if __name__ == '__main__':
    s = 'ABC'
    r = range(3)

    print("It's easy to mimic a homemade chain using yield from (not considering performances).")
    assert list(chain(s, r)) == list(itertools.chain(s, r))
