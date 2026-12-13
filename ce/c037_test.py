"""
CodeEval Pangrams - https://www.codeeval.com/open_challenges/37/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c037 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('A quick brown fox jumps over the lazy dog') == 'NULL'

    def test_given_2(self) -> None:
        assert solution('A slow yellow fox crawls under the proactive dog') == 'bjkmqz'
