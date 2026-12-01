"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

itertools.groupby
"""
import itertools

if __name__ == '__main__':
    print("itertools.groupby() yields tuples of (key, group_generator).")
    grouped = itertools.groupby('LLLLAAGGG')
    item = next(grouped)
    assert item, list(item[1]) == ('L', ['L', 'L', 'L', 'L'])
    item = next(grouped)
    assert item, list(item[1]) == ('A', ['A', 'A'])
    item = next(grouped)
    assert item, list(item[1]) == ('G', ['G', 'G', 'G'])

    print("Group items should be in sequence.")
    animals = ['duck', 'eagle', 'rat', 'giraffe', 'bear', 'bat', 'dolphin', 'shark', 'lion']
    animals.sort(key=len)

    for length, group in itertools.groupby(animals, len):
        match length:
            case 3:
                assert list(group) == ['rat', 'bat']
            case 4:
                assert list(group) == ['duck', 'bear', 'lion']
            case 5:
                assert list(group) == ['eagle', 'shark']
            case 7:
                assert list(group) == ['giraffe', 'dolphin']
            case _:
                print("Unexpected!")
