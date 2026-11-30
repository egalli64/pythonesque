"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

itertools.accumulate
"""
import itertools
import operator

if __name__ == '__main__':
    sample = [5, 4, 2, 8, 7, 6, 3, 0, 9, 1]

    print("itertools.accumulate() yields to accumulated sums")
    assert list(itertools.accumulate(sample)) == [5, 9, 11, 19, 26, 32, 35, 35, 44, 45]

    print("itertools.accumulate() accepts functions like min, max, instead of the default sum")
    assert list(itertools.accumulate(sample, min)) == [5, 4, 2, 2, 2, 2, 2, 0, 0, 0]
    assert list(itertools.accumulate(sample, max)) == [5, 5, 5, 8, 8, 8, 8, 8, 9, 9]

    print("... see also the operator module for mul and more")
    assert list(itertools.accumulate(sample, operator.mul)) == [5, 20, 40, 320, 2240, 13440, 40320, 0, 0, 0]
    assert list(itertools.accumulate(range(1, 10), operator.mul)) == [1, 2, 6, 24, 120, 720, 5040, 40320, 362880]
