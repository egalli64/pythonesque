"""
CodeEval Set Intersection - https://www.codeeval.com/open_challenges/30/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c030 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('1,2,3,4;4,5,6') == '4'

    def test_given_2(self) -> None:
        assert solution('20,21,22;45,46,47') == ''

    def test_given_3(self) -> None:
        assert solution('7,8,9;8,9,10,11,12') == '8,9'
