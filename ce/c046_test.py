"""
CodeEval Prime Numbers - https://www.codeeval.com/open_challenges/46/

My repo: https://github.com/egalli64/pythonesque folder ce

Generate the list of the primes less than the given positive value.
"""
from c046 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution(10) == [2, 3, 5, 7]

    def test_given_2(self) -> None:
        assert solution(20) == [2, 3, 5, 7, 11, 13, 17, 19]

    def test_given_3(self) -> None:
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
        assert solution(100) == expected
