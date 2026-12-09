"""
CodeEval Reverse Words - https://www.codeeval.com/open_challenges/8/

info: http://thisthread.blogspot.com/2017/02/codeeval-reverse-words.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
import pytest

from c010 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('a b c d 4') == 'a'

    def test_given_2(self):
        assert solution('e f g h 2') == 'g'

    def test_bad_index(self):
        with pytest.raises(ValueError, match='Index out of range'):
            solution('a b c d 5')
