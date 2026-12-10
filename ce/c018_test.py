"""
CodeEval Multiples of a Number - https://www.codeeval.com/open_challenges/18/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c018 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('13,8') == 16

    def test_given_2(self) -> None:
        assert solution('17,16') == 32
