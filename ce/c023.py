"""
CodeEval Multiplication Tables - https://www.codeeval.com/open_challenges/23/

My repo: https://github.com/egalli64/pythonesque folder ce

Print out the grade school multiplication table upto 12*12.
"""
for i in range(1, 13):
    for j in range(1, 13):
        print(f'{(i * j):4}', end='')
    print()
