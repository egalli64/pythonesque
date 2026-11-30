"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

mapping
"""
import itertools
import operator


def make_pair(a: int, b: int) -> tuple[int, int]:
    """helper to make linter happy"""
    return a, b


if __name__ == '__main__':
    print("Enumeration:", list(enumerate("hello")))
    print("Enumeration w/ given start value:", list(enumerate("hello", 1)))

    print("Square of integers by mapping:", list(map(operator.mul, range(11), range(11))))
    print("Mapping on different sized iterables:", list(map(operator.mul, range(11), [2, 4, 8])))
    print("Zipping by mapping:", list(map(make_pair, range(11), [2, 4, 8])))

    print("Starmap to multiply strings:", list(itertools.starmap(operator.mul, enumerate('alba', 1))))

    sample = [5, 4, 2, 8, 7, 6, 3, 0, 9, 1]
    # an enumerator for the partial sums on the sample
    values = enumerate(itertools.accumulate(sample), 1)
    # each pair division yields to the current partial average
    print("Running average:", list(itertools.starmap(lambda a, b: b / a, values)))
