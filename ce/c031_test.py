"""
CodeEval Rightmost Char - https://www.codeeval.com/open_challenges/31/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c031 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('Hello World,r') == 8

    def test_given_2(self) -> None:
        assert solution('Hello CodeEval,E') == 10
