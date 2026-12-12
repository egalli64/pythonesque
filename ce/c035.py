"""
CodeEval Email Validation - https://www.codeeval.com/open_challenges/35/

My repo: https://github.com/egalli64/pythonesque folder ce

Validate an email address through a regex.
"""
import re

# to support to quoted text in the local part: r'(^"[@\._a-zA-Z1-9]+"|[\+\._a-zA-Z1-9])+@[\._a-zA-Z1-9]+.[a-z]+$'
EMAIL_PATTERN = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def solution(email) -> str:
    return 'true' if re.match(EMAIL_PATTERN, email) else 'false'
