"""
CodeEval Palindromic Ranges - https://www.codeeval.com/open_challenges/47/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c047 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution(1, 2) == 1

    def test_given_2(self) -> None:
        assert solution(1, 7) == 12

    def test_given_3(self) -> None:
        assert solution(87, 88) == 1
