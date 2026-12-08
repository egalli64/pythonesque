"""
CodeEval Detecting Cycles - https://www.codeeval.com/open_challenges/5/

info: http://thisthread.blogspot.com/2017/02/codeeval-detecting-cycles.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c005 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('2 0 6 3 1 6 3 1 6 3 1') == '6 3 1'

    def test_given_2(self) -> None:
        assert solution('3 4 8 0 11 9 7 2 5 6 10 1 49 49 49 49') == '49'

    def test_given_3(self) -> None:
        assert solution('1 2 3 1 2 3 1 2 3') == '1 2 3'

    def test_tail(self) -> None:
        assert solution('1 2 3 1 2') == '1 2'
