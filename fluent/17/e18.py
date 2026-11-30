"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Merging generators
"""
import itertools

if __name__ == '__main__':
    print("itertools.chain() yields all items from the passed iterables sequentially.")
    assert list(itertools.chain('ABC', range(2))) == ['A', 'B', 'C', 0, 1]
    assert list(itertools.chain(enumerate('ABC'))) == [(0, 'A'), (1, 'B'), (2, 'C')]

    print("itertools.chain.from_iterable() goes into the iterables to yield their values.")
    assert list(itertools.chain.from_iterable(enumerate('ABC'))) == [0, 'A', 1, 'B', 2, 'C']

    print("zip() zips the iterables into a single tuple, the shorter one rules.")
    assert list(zip('ABC', range(5), [10, 20, 30, 40])) == [('A', 0, 10), ('B', 1, 20), ('C', 2, 30)]

    try:
        list(zip('ABC', range(5), [10, 20, 30, 40], strict=True))
    except ValueError as e:
        print("Value exception could be raised on strict=True:", e)

    print("itertools.zip_longest() zips to the last one (None for missing items)")
    assert list(itertools.zip_longest('ABC', range(5))) == [('A', 0), ('B', 1), ('C', 2), (None, 3), (None, 4)]

    print("itertools.zip_longest() zips with fillvalue as default")
    assert list(itertools.zip_longest('ABC', range(4), fillvalue='?')) == [('A', 0), ('B', 1), ('C', 2), ('?', 3)]
