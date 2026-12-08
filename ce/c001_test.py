"""
CodeEval Fizz Buzz - https://www.codeeval.com/open_challenges/1/

info: http://thisthread.blogspot.com/2017/01/fizz-buzz.html
My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c001 import solution, solution_plain


class TestFizzBuzz:
    def test_given_1(self):
        assert solution('3 5 10 ') == '1 2 F 4 B F 7 8 F B '

    def test_given_2(self):
        assert solution('2 7 15 ') == '1 F 3 F 5 F B F 9 F 11 F 13 FB 15 '


class TestFizzBuzzPlain:
    def test_given_1(self):
        assert solution_plain('3 5 10 ') == '1 2 F 4 B F 7 8 F B '

    def test_given_2(self):
        assert solution_plain('2 7 15 ') == '1 F 3 F 5 F B F 9 F 11 F 13 FB 15 '
