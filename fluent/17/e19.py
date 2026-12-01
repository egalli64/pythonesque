"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

itertools.product() - lazy Cartesian product
"""
import itertools

if __name__ == '__main__':
    print("itertools.product() generates tuples for the items in the passed iterables.")
    assert list(itertools.product('ABC', range(2))) == [('A', 0), ('A', 1), ('B', 0), ('B', 1), ('C', 0), ('C', 1)]

    suits = 'spades hearts diamonds clubs'.split()
    expected = [('A', 'spades'), ('A', 'hearts'), ('A', 'diamonds'), ('A', 'clubs'),
                ('K', 'spades'), ('K', 'hearts'), ('K', 'diamonds'), ('K', 'clubs')]
    assert list(itertools.product('AK', suits)) == expected

    print("If a single iterable is passed, one-item tuples are returned.")
    expected = [('A',), ('B',), ('C',)]
    assert list(itertools.product('ABC')) == expected

    print("The repeat=N argument makes each passed iterable repeated N times.")
    expected = [('A', 'A'), ('A', 'B'), ('A', 'C'),
                ('B', 'A'), ('B', 'B'), ('B', 'C'),
                ('C', 'A'), ('C', 'B'), ('C', 'C')]
    assert list(itertools.product('ABC', repeat=2)) == expected

    expected = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)]
    assert list(itertools.product(range(2), repeat=3)) == expected

    expected = [('A', 0, 'A', 0), ('A', 0, 'A', 1), ('A', 0, 'B', 0), ('A', 0, 'B', 1),
                ('A', 1, 'A', 0), ('A', 1, 'A', 1), ('A', 1, 'B', 0), ('A', 1, 'B', 1),
                ('B', 0, 'A', 0), ('B', 0, 'A', 1), ('B', 0, 'B', 0), ('B', 0, 'B', 1),
                ('B', 1, 'A', 0), ('B', 1, 'A', 1), ('B', 1, 'B', 0), ('B', 1, 'B', 1)]
    assert itertools.product('AB', range(2), repeat=2) == expected
