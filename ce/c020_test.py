"""
CodeEval Lowercase - https://www.codeeval.com/open_challenges/20/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c020 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('HELLO CODEEVAL') == 'hello codeeval'

    def test_given_2(self):
        assert solution('This is some text') == 'this is some text'
