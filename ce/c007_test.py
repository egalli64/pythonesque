"""
CodeEval Prefix Expressions - https://www.codeeval.com/open_challenges/7/

info: http://thisthread.blogspot.com/2017/02/codeeval-prefix-expressions.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c007 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('* + 2 3 4') == 20
