"""
CodeEval Sum of integers - https://www.codeeval.com/open_challenges/17/

Info: http://thisthread.blogspot.com/2017/03/codeeval-sum-of-integers.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c017 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('-10,2,3,-2,0,5,-15') == 8

    def test_given_2(self) -> None:
        assert solution('2,3,-2,-1,10') == 12

    def test_plain(self) -> None:
        assert solution('2,3') == 5

    def test_a_negative_first(self) -> None:
        assert solution('-2,3') == 3

    def test_a_negative_second(self) -> None:
        assert solution('2,-3') == 2

    def test_both_negative(self) -> None:
        assert solution('-2,-3') == -2

    def test_a_negative_in_between(self) -> None:
        assert solution('1,-1,2') == 2
