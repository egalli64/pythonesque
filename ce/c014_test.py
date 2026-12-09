"""
CodeEval String Permutations - https://www.codeeval.com/open_challenges/14/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c014 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('hat') == 'aht,ath,hat,hta,tah,tha'

    def test_given_2(self) -> None:
        assert solution('abc') == 'abc,acb,bac,bca,cab,cba'

    def test_given_3(self) -> None:
        assert solution('Zu6') == '6Zu,6uZ,Z6u,Zu6,u6Z,uZ6'
