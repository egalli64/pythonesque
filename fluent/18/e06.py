"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Smoke test for the e05 example
"""
from e05 import looking_glass

print("In the looking_glass context printing gets reversed!")
with looking_glass() as what:
    print('Alice, Kitty and Snowdrop')
    print(what)

print('Back to normal:', what)
