"""
CodeEval Happy Numbers - https://www.codeeval.com/open_challenges/39/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-happy-numbers.html
"""
from c039 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution(1) is True

    def test_given_2(self) -> None:
        assert solution(7) is True

    def test_given_3(self) -> None:
        assert solution(22) is False
