"""
CodeEval First Non-Repeated Character - https://www.codeeval.com/open_challenges/12/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
import pytest

from c012 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('yellow') == 'y'

    def test_given_2(self) -> None:
        assert solution('tooth') == 'h'

    def test_empty(self) -> None:
        with pytest.raises(ValueError, match='No unique character found!'):
            solution('')

    def test_even_palindrome(self) -> None:
        with pytest.raises(ValueError, match='No unique character found!'):
            solution('abba')
