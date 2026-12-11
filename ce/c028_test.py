"""
CodeEval String Searching - https://www.codeeval.com/open_challenges/28/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
from c028 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('Hello,ell') is True

    def test_given_2(self) -> None:
        assert solution('This is good, is') is True

    def test_given_3(self) -> None:
        assert solution('CodeEval,C*Eval') is True

    def test_given_4(self) -> None:
        assert solution('Old,Young') is False

    def test_escape_beg(self) -> None:
        assert solution(r'* is star,\*') is True

    def test_escape_end(self) -> None:
        assert solution(r'little *,\*') is True

    def test_escape_mid(self) -> None:
        assert solution(r'a *!,\*') is True

    def test_escape_plus(self) -> None:
        assert solution('Star,*r') is True

    def test_escape_plus_neg(self) -> None:
        assert solution('Star,*k') is False

    def test_both_kind_of(self) -> None:
        assert solution(r'Little *!,L*\*!') is True

    def test_escape_missing(self) -> None:
        assert solution(r'A star,\*') is False

    def test_plain_quasi(self) -> None:
        assert solution('Hello,elp') is False

    def test_anything(self) -> None:
        assert solution('Hello,*') is True

    def test_anything_empty(self) -> None:
        assert solution(',*') is True
