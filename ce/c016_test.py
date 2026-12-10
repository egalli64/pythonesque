"""
CodeEval Number of Ones - https://www.codeeval.com/open_challenges/16/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c016 import solution, by_hand_solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution(10) == 2

    def test_given_2(self) -> None:
        assert solution(22) == 3

    def test_given_3(self) -> None:
        assert solution(56) == 3


class TestByHandSolution:
    def test_given_1(self) -> None:
        assert by_hand_solution(10) == 2

    def test_given_2(self) -> None:
        assert by_hand_solution(22) == 3

    def test_given_3(self) -> None:
        assert by_hand_solution(56) == 3
