"""
CodeEval Email Validation - https://www.codeeval.com/open_challenges/35/

My repo: https://github.com/egalli64/pythonesque folder ce
"""
import pytest

from c035 import solution


class TestCodeEval:
    def test_given_1(self) -> None:
        assert solution('foo@bar.com') == 'true'

    def test_given_2(self) -> None:
        assert solution('this is not an email id') == 'false'

    def test_given_3(self) -> None:
        assert solution('admin#codeeval.com') == 'false'

    def test_given_4(self) -> None:
        assert solution('good123@bad.com') == 'true'

    def test_bad_tail(self) -> None:
        assert solution('good123@bad.com!') == 'false'

    def test_dot(self) -> None:
        assert solution('tom.jones@example.com') == 'true'

    def test_dots(self) -> None:
        assert solution('hugo.de.vries@example.com') == 'true'

    def test_more_dots(self) -> None:
        assert solution('hugo.de.vries@my.example.com') == 'true'

    @pytest.mark.skip(reason="disabled support to quotation")
    def test_quoted(self) -> None:
        assert solution('"h@x"@example.com') == 'true'

    def test_quoted_bad(self) -> None:
        assert solution('is"h@x"bad@example.com') == 'false'

    def test_plus(self) -> None:
        assert solution('h+42@example.com') == 'true'
