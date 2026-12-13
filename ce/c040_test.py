"""
CodeEval Self Describing Numbers - https://www.codeeval.com/open_challenges/40/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-self-describing-numbers.html
"""
from c040 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('2020') is True

    def test_given_2(self) -> None:
        assert solution('22') is False

    def test_given_3(self) -> None:
        assert solution('1210') is True
