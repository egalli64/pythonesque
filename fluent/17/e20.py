"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

itertools count, cycle, pairwise, and repeat
"""
import itertools
import operator

if __name__ == '__main__':
    print("itertools.count() generates a sequence, by default starting from 0 and stepping by 1.")
    counter = itertools.count()
    for i in range(4):
        assert next(counter) == i

    print("To bound itertools.count() we can use islice() or takewhile()")
    assert list(itertools.islice(itertools.count(1, .3), 3)) == [1, 1.3, 1.6]
    assert list(itertools.takewhile(lambda x: x < 1.9, itertools.count(1, .3))) == [1, 1.3, 1.6]

    print("itertools.pairwise() yields 2-tuples (when possible) from its input iterable.")
    assert list(itertools.pairwise(range(7))) == [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    assert list(itertools.pairwise(range(1))) == []

    print("itertools.repeat() yields the same number 'times' times, by default forever.")
    repeat_7 = itertools.repeat(7)
    for _ in range(4):
        assert next(repeat_7) == 7

    assert list(itertools.repeat(8, 4)) == [8, 8, 8, 8]
    assert list(map(operator.mul, range(11), itertools.repeat(5))) == [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
