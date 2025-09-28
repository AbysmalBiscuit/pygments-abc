"""Test highlighting using theme.

Code based on: https://noudedata.com/2023/10/how-to-create-install-and-publish-a-new-pygments-style/"""

import pygments
import pytest

from pygments.lexers import PythonLexer
from pygments.formatters import TerminalTrueColorFormatter
from pytest import param

from pygments_abc.abc import ABCStyle


def highlight_abc(code: str) -> str:
    """Highlight code in true color (24-bit) with the ABCStyle."""
    return pygments.highlight(
        code=code,
        lexer=PythonLexer(),
        formatter=TerminalTrueColorFormatter(style=ABCStyle),
    )


@pytest.mark.parametrize(
    "code,expected",
    [
        param(
            "# This is a comment.",
            "\x1b[38;2;127;127;127m# This is a comment.\x1b[39m\n",
            id="Comment",
        ),
    ],
)
def test_highlighting_abc(code: str, expected: str) -> None:
    """The given code should highlight as expected."""
    print(repr(highlight_abc(code)))
    assert highlight_abc(code) == expected
