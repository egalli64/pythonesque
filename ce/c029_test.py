"""
CodeEval String Searching - https://www.codeeval.com/open_challenges/29/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c029 import solution, by_hand


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('1,1,1,2,2,3,3,4,4') == '1,2,3,4'

    def test_given_2(self) -> None:
        assert solution('2,3,4,5,5') == '2,3,4,5'


class TestByHand:
    def test_given_1(self) -> None:
        assert by_hand('1,1,1,2,2,3,3,4,4') == '1,2,3,4'

    def test_given_2(self) -> None:
        assert by_hand('2,3,4,5,5') == '2,3,4,5'
