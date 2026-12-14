"""
CodeEval Reverse And Add - https://www.codeeval.com/open_challenges/45/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c045 import solution


class TestCodeEval:
    def test_given(self) -> None:
        assert solution('195') == '4 9339'

    def test_already_palindrome(self) -> None:
        """The problem states that we should appy at least one transformation."""
        assert solution('191') == '4 2552'
