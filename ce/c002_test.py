"""
CodeEval Longest Lines - https://www.codeeval.com/open_challenges/2/

info: http://thisthread.blogspot.com/2017/01/codeeval-longest-lines.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c002 import solution


class TestCodeEval:

    def test_given_1(self):
        lines = ['Hello World', 'CodeEval', 'Quick Fox', 'A', 'San Francisco']
        assert solution(2, lines) == 'San Francisco\nHello World'
