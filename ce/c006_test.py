"""
CodeEval Longest Common Subsequence - https://www.codeeval.com/open_challenges/6/

info: http://thisthread.blogspot.com/2017/02/codeeval-longest-common-subsequence.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c006 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('XMJYAUZ;MZJAWXU') == 'MJAU'

    def test_simple(self):
        assert solution('AHOI;HI') == 'HI'
