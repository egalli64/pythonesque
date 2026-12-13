"""
CodeEval String List - https://www.codeeval.com/open_challenges/38/

My repo: https://github.com/egalli64/pythonesque folder ce
Info: http://thisthread.blogspot.com/2017/03/codeeval-string-list.html
"""
from c038 import solution


class TestCodeEval:
    def test_given_1(self):
        assert solution('1,aa') == 'a'

    def test_given_2(self):
        assert solution('2,ab') == 'aa,ab,ba,bb'

    def test_given_3(self):
        assert solution('3,pop') == 'ooo,oop,opo,opp,poo,pop,ppo,ppp'
