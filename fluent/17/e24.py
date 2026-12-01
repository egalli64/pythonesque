"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

built-in all and any
"""
if __name__ == '__main__':
    print("built-in all() returns False if at least an item in the iterable is falsy.")
    assert all([1, 2, 3]) is True
    assert all([1, 0, 3]) is False
    assert all([]) is True

    print("built-in any() returns True if at least an item in the iterable is truthy.")
    assert any([1, 2, 3]) is True
    assert any([1, 0, 3]) is True
    assert any([0, 0.0]) is False
    assert any([]) is False

    print("As soon as True/False is determined, all/any stops iterating")
    a_generator = (n for n in [0, 42, 7, 8])
    assert all(a_generator) is False
    assert next(a_generator) == 42

    a_generator = (n for n in [0, 0.0, 7, 8])
    assert any(a_generator) is True
    assert next(a_generator) == 8
