"""
CodeEval Ugly Numbers - https://www.codeeval.com/open_challenges/42/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c042 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('1') == 0

    def test_given_2(self):
        assert solution('9') == 1

    def test_given_3(self):
        assert solution('011') == 6

    def test_given_4(self):
        assert solution('12345') == 64
