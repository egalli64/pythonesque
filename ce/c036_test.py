"""
CodeEval Message Decoding - https://www.codeeval.com/open_challenges/36/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c036 import solution


class TestCodeEval:
    def test_given(self) -> None:
        assert solution(r'$#**\0100000101101100011100101000') == r'##*\$'
