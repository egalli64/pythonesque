"""
CodeEval Double Squares - https://www.codeeval.com/open_challenges/33/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c033 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution(10) == 1

    def test_given_2(self) -> None:
        assert solution(25) == 2

    def test_given_3(self) -> None:
        assert solution(3) == 0

    def test_given_4(self) -> None:
        assert solution(0) == 1

    def test_given_5(self) -> None:
        assert solution(1) == 1
