"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

itertools.tee
"""
import itertools

if __name__ == '__main__':
    print("itertools.tee() yields multiple (2 by default) generators on its input iterables.")
    assert list(zip(*itertools.tee('ABC'))) == [('A', 'A'), ('B', 'B'), ('C', 'C')]
    assert list(zip(*itertools.tee('AB', 3))) == [('A', 'A', 'A'), ('B', 'B', 'B')]
