"""
CodeEval Remove Characters - https://www.codeeval.com/open_challenges/13/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c013 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('how are you, abc') == 'how re you'

    def test_given_2(self) -> None:
        assert solution('hello world, def') == 'hllo worl'
