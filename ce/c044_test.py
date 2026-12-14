"""
CodeEval Following Integer - https://www.codeeval.com/open_challenges/44/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-following-integer.html
"""
from c044 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('115') == 151

    def test_given_2(self):
        assert solution('842') == 2048

    def test_given_3(self):
        assert solution('8000') == 80000
