"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder

A context manager example
"""

# remember that blocks do not define a new scope
with open('e01.py') as fp:
    src = fp.read(60)

# src and fp are defined in the "with" block, but they are still accessible here
print(len(src), "Unicode characters have been read from the input file.")
print("The file is automatically closed when the context manager exits:", fp.closed)
print("Its attributes are still accessible and valid, the encoding is:", fp.encoding)
try:
    fp.read(60)
except ValueError as e:
    print("However, trying to read from it leads to a ValueError:", e)
