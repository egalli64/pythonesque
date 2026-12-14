"""
CodeEval Jolly Jumpers - https://www.codeeval.com/open_challenges/43/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c043 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('4 1 4 2 3') is True

    def test_given_2(self):
        assert solution('3 7 7 8') is False

    def test_given_3(self):
        assert solution('9 8 9 7 10 6 12 17 24 38') is False
