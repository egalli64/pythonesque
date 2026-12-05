"""
Fluent Python (Second Edition) by Luciano Ramalho
https://www.oreilly.com/library/view/fluent-python-2nd/9781492056348/

Original code: https://github.com/fluentpython/example-code-2e/
My playground: https://github.com/egalli64/pythonesque/ fluent folder
"""
from e10_prime import is_prime


class TestIsPrime:
    def test_0(self):
        assert is_prime(0) is False

    def test_1(self):
        assert is_prime(1) is False

    def test_2(self):
        assert is_prime(2) is True

    def test_million(self):
        assert is_prime(1_000_003) is True

    def test_billion(self):
        assert is_prime(1_000_000_007) is True

    def test_large(self):
        assert is_prime(5_000_111_000_222_021) is True
