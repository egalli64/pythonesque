"""
CodeEval Trailing String - https://www.codeeval.com/open_challenges/32/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c032 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('Hello World,World') == 1

    def test_given_2(self) -> None:
        assert solution('Hello CodeEval,CodeEval') == 1

    def test_given_3(self) -> None:
        assert solution('San Francisco,San Jose') == 0
