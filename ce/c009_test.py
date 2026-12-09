"""
CodeEval Reverse Words - https://www.codeeval.com/open_challenges/8/

info: http://thisthread.blogspot.com/2017/02/codeeval-reverse-words.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c009 import solution


class TestCodeEval:
    def test_odd(self):
        assert solution('1 2 3 4 5') == '5 3 1'

    def test_even(self):
        assert solution('1 2 3 4') == '4 2'

    def test_empty(self):
        assert solution('') == ''
