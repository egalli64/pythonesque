"""
CodeEval Sum of Integers from File - https://www.codeeval.com/open_challenges/24/

My repo: https://github.com/egalli64/pythonesque folder ce

Print out the sum of integers read from a file.
"""
import sys

if __name__ == '__main__':
    test_cases = open(sys.argv[1], 'r')
    result = 0
    for test in test_cases:
        result += int(test.rstrip('\n'))
    print(result)
    test_cases.close()
