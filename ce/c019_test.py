"""
CodeEval Bit Positions - https://www.codeeval.com/open_challenges/19/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c019 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('86,2,3') == 'true'

    def test_given_2(self):
        assert solution('125,1,2') == 'false'

    def test_double_negative(self):
        assert solution('0,1,2') == 'true'
