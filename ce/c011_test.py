"""
CodeEval Lowest Common Ancestor - https://www.codeeval.com/open_challenges/11/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c011 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('8 52') == '30'

    def test_given_2(self):
        assert solution('3 29') == '8'
