"""
CodeEval Reverse Words - https://www.codeeval.com/open_challenges/8/

info: http://thisthread.blogspot.com/2017/02/codeeval-reverse-words.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c008 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('Hello World') == 'World Hello'
