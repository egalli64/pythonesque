"""
CodeEval Sum of Digits - https://www.codeeval.com/open_challenges/21/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c021 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('23') == 5

    def test_given_2(self) -> None:
        assert solution('496') == 19
