"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

for/while/try - else
"""
import random

a_list = ['pear', 'strawberry', 'banana']

print("for-else: called after _normal_ exit from the loop (no break)")
for item in a_list:
    if item == 'banana':
        break
else:
    # meaning: if the for-loop is not terminated by break
    raise ValueError('No banana flavor found!')

print("while-else: called after _normal_ exit from the loop (no break)")
i = 0
while i < len(a_list):
    if a_list[i] == 'banana':
        break
    else:
        i += 1
else:
    raise ValueError('No banana flavor found!')


# try-except


def dangerous_call():
    if random.choice([True, False]):
        raise OSError('Dangerous flavor found!')


def after_call():
    print('Normal behavior, no dangerous flavor found.')


try:
    dangerous_call()
    # this works, but why after_call() should be in a try block?
    after_call()
except OSError as e:
    print('OSError detected in a plain try-except:', e)

print("try-else: called after no exception in the try block")
try:
    dangerous_call()
except OSError as e:
    print('OSError detected:', e)
else:
    # this should make more clear the sense of after_call()
    after_call()
