"""
CodeEval File Size - https://www.codeeval.com/open_challenges/26/

My repo: https://github.com/egalli64/pythonesque folder ce

Print the size of a file in bytes
"""
import sys
import os

print(os.path.getsize(sys.argv[1]))
