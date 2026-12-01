"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Combinatoric generator functions
"""
import itertools

if __name__ == '__main__':
    print("itertools.combinations() yields the combinations on the iterable for the given size.")
    expected = {('A', 'B'), ('A', 'C'), ('B', 'C')}
    assert set(itertools.combinations('ABC', 2)) == expected

    print("itertools.combinations_with_replacement() includes the combinations with repeated items.")
    expected = {('A', 'A'), ('A', 'B'), ('A', 'C'), ('B', 'B'), ('B', 'C'), ('C', 'C')}
    assert set(itertools.combinations_with_replacement('ABC', 2)) == expected

    # as already seen ...
    print("call itertools.product() for the Cartesian product.")
    expected = {('A', 'A'), ('A', 'B'), ('A', 'C'),
                ('B', 'A'), ('B', 'B'), ('B', 'C'),
                ('C', 'A'), ('C', 'B'), ('C', 'C')}
    assert set(itertools.product('ABC', repeat=2)) == expected
