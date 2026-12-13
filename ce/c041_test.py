"""
CodeEval Array Absurdity - https://www.codeeval.com/open_challenges/41/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
import pytest

from c041 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution((0, 1, 2, 3, 0)) == 0

    def test_given_2(self) -> None:
        assert solution((0, 1, 10, 3, 2, 4, 5, 7, 6, 8, 11, 9, 15, 12, 13, 4, 16, 18, 17, 14)) == 4

    def test_bad_input(self) -> None:
        with pytest.raises(ValueError, match="Unexpected tuple in input"):
            solution((0, 1, 2, 3))
