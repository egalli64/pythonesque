"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Smoke test for the e03 example
"""
from e03 import LookingGlass

print("In the LookingGlass context printing gets reversed!")
# the result of entering in the LookingGlass object is bound to "what"
with LookingGlass() as what:
    print('Alice, Kitty and Snowdrop')
    print(what)

print('Back to normal:', what)
