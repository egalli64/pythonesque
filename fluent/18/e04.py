"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

Enter/exit without a "with" block (yuck!)
"""
from e03 import LookingGlass

manager = LookingGlass()
print("When no enter dunder is called, nothing fancy happens when the object is created:", manager)

monster = manager.__enter__()
assert monster == "JABBERWOCKY"
print(":But we can enter the context manager 'by hand'", monster)

manager.__exit__(None, None, None)
print("And we can exit it, again 'by hand':", monster)
