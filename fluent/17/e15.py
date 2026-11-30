"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Filtering generator functions examples
"""
import itertools


def vowel(c: str) -> bool:
    return c.lower() in 'aeiou'


if __name__ == '__main__':
    print("The built-in filter() applies a predicate to each item in an iterable, filtering the truthy ones.")
    assert list(filter(vowel, 'Aardvark')) == ['A', 'a', 'a']

    print("itertools.filterfalse() same as filter(), but negating the predicate.")
    assert list(itertools.filterfalse(vowel, 'Aardvark')) == ['r', 'd', 'v', 'r', 'k']
    assert list(filter(lambda x: not vowel(x), 'Aardvark')) == ['r', 'd', 'v', 'r', 'k']

    print("itertools.dropwhile() consumes an iterable skipping items while the predicate is true, returns the rest.")
    assert list(itertools.dropwhile(vowel, 'Aardvark')) == ['r', 'd', 'v', 'a', 'r', 'k']

    print("itertools.takewhile() yields items until the predicate is true, skips the rest.")
    assert list(itertools.takewhile(vowel, 'Aardvark')) == ['A', 'a']

    print("itertools.compress() yields items from the first iterable where the second iterable is truthy.")
    assert list(itertools.compress('Aardvark', (1, 0, 1, 1, 0, 1))) == ['A', 'r', 'd', 'a']

    print("itertools.islice() is kind of slice but lazy, and extended to any iterable.")
    assert list(itertools.islice('Aardvark', 4)) == ['A', 'a', 'r', 'd']
    assert list(itertools.islice('Aardvark', 4, 7)) == ['v', 'a', 'r']
    assert list(itertools.islice('Aardvark', 1, 7, 2)) == ['a', 'd', 'a']
