"""
CodeEval Fibonacci Series - https://www.codeeval.com/open_challenges/22/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c027 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('2') == '10'

    def test_given_2(self) -> None:
        assert solution('10') == '1010'

    def test_given_3(self) -> None:
        assert solution('67') == '1000011'
