"""
CodeEval Number Pairs - https://www.codeeval.com/open_challenges/34/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c034 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('1,2,3,4,6;5') == '1,4;2,3'

    def test_given_2(self) -> None:
        assert solution('2,4,5,6,9,11,15;20') == '5,15;9,11'

    def test_given_3(self) -> None:
        assert solution('1,2,3,4;50') == 'NULL'
