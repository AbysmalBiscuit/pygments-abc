"""ABC by Lev Velykoivanenko.

A Pygments style for the ABC theme (licensed under GPLv3).

Copyright (C) 2021-2025 Lev Velykoivanenko
"""

__version__ = "0.1.0"
__all__: list[str] = ["ABCStyle"]

from dataclasses import dataclass
from typing import ClassVar

from pygments.style import Style
from pygments.token import (
    Comment,
    Error,
    Escape,
    Generic,
    Keyword,
    Literal,
    Name,
    Number,
    Operator,
    Other,
    Punctuation,
    String,
    Text,
    Token,
    Whitespace,
)


@dataclass(frozen=True)
class Colors:
    background: str = "#141F2E"
    default: str = "#f5f5f5"
    comment: str = "#7f7f7f"
    comment_multiline: str = "italic #7f7f7f"
    string: str = "#11cf45"
    documentation: str = "italic #50F050"
    number: str = "#ff9d00"
    keyword: str = "bold #558eff"
    type: str = "#91CCFF"
    builtin: str = "bold #aa00aa"
    builtin_nobold: str = "nobold #aa00aa"
    decorator: str = "nobold #FC7A00"
    preprocessor: str = "bold #FC7A00"
    function: str = "bold #f5f5f5"
    constant: str = "#ffee80"
    namespace: str = "#80ffbb"
    label: str = "bold #FC7A00"
    literal: str = "#A0FFA0"
    shebang: str = "italic #0088ff"
    error: str = "underline bold #FF8080"
    error_simple: str = "nounderline nobold #FF8080"
    diff_ignore: str = "#777777"
    diff_added_line: str = "#3ad900"
    diff_removed_line: str = "#ffee80"
    diff_changed_line: str = "#ff9d00"
    diff_diff_file: str = "bold #0088ff"
    diff_location: str = "#0088ff"
    diff_special_case: str = "bold #ff0044"
    emphasis: str = "italic #558eff"
    markup_bold: str = "bold #558eff"
    highlight: str = "bg:#375780 #f5f5f5"
    escape: str = "bold #83A6C1"
    line_numbers: str = "#808080"
    line_numbers_bg: str = "#282828"


# colors = {
#     "background": "#141F2E",
#     "default": "#f5f5f5",
#     "comment": "#7f7f7f",
#     "comment-multiline": "italic #7f7f7f",
#     "string": "#11cf45",
#     "documentation": "italic #50F050",
#     "number": "#ff9d00",
#     "keyword": "bold #558eff",
#     "type": "#91CCFF",
#     "builtin": "bold #aa00aa",
#     "builtin-nobold": "nobold #aa00aa",
#     "decorator": "nobold #FC7A00",
#     "preprocessor": "bold #FC7A00",
#     "function": "bold #f5f5f5",
#     "constant": "#ffee80",
#     "namespace": "#80ffbb",
#     "label": "bold #FC7A00",
#     "literal": "#A0FFA0",
#     "shebang": "italic #0088ff",
#     "error": "underline bold #FF8080",
#     "error-simple": "nounderline nobold #FF8080",
#     "diff:ignore": "#777777",
#     "diff:added-line": "#3ad900",
#     "diff:removed-line": "#ffee80",
#     "diff:changed-line": "#ff9d00",
#     "diff:diff-file": "bold #0088ff",
#     "diff:location": "#0088ff",
#     "diff:special-case": "bold #ff0044",
#     "emphasis": "italic #558eff",
#     "markup:bold": "bold #558eff",
#     "highlight": "bg:#375780 #f5f5f5",
#     "escape": "bold #83A6C1",
#     "line-numbers": "#808080",
#     "line-numbers-bg": "#282828",
# }


class ABCStyle(Style):
    """The ABC style."""

    styles: ClassVar = {
        Token: Colors.default,
        Text: Colors.default,
        Whitespace: "",
        Escape: Colors.escape,
        Error: Colors.error,
        Other: "",
        Keyword: Colors.keyword,
        Keyword.Constant: Colors.keyword,
        Keyword.Declaration: Colors.keyword,
        Keyword.Namespace: Colors.keyword,
        Keyword.Pseudo: Colors.keyword,
        Keyword.Reserved: Colors.keyword,
        Keyword.Type: Colors.type,
        Name: Colors.default,
        Name.Attribute: "",
        Name.Builtin: Colors.builtin,
        Name.Builtin.Pseudo: Colors.decorator,
        Name.Class: Colors.function,
        Name.Constant: Colors.constant,  # consider using keyword instead
        Name.Decorator: Colors.decorator,
        Name.Entity: Colors.escape,
        Name.Exception: Colors.builtin,
        Name.Function: Colors.function,
        Name.Function.Magic: Colors.builtin,
        Name.Property: "",
        Name.Label: Colors.label,
        Name.Namespace: Colors.namespace,
        Name.Other: "",
        Name.Tag: "",
        Name.Variable: Colors.default,
        Name.Variable.Class: "",
        Name.Variable.Global: "",
        Name.Variable.Instance: Colors.decorator,
        Name.Variable.Magic: Colors.builtin_nobold,
        Literal: Colors.literal,
        Literal.Date: "",
        String: Colors.string,
        String.Affix: Colors.string,
        String.Backtick: "",
        String.Char: "",
        String.Delimiter: "",
        String.Doc: Colors.documentation,
        String.Double: "",
        String.Escape: Colors.escape,
        String.Heredoc: Colors.keyword,
        String.Interpol: Colors.escape,
        String.Other: "",
        String.Regex: Colors.escape,
        String.Single: "",
        String.Symbol: "",
        Number: Colors.number,
        Number.Bin: "",
        Number.Float: "",
        Number.Hex: "",
        Number.Integer: "",
        Number.Integer.Long: "",
        Number.Oct: "",
        Operator: Colors.default,
        Operator.Word: Colors.keyword,
        Punctuation: Colors.default,
        Comment: Colors.comment,
        Comment.Hashbang: Colors.shebang,
        Comment.Multiline: Colors.comment_multiline,
        Comment.Preproc: Colors.preprocessor,
        Comment.PreprocFile: Colors.string,
        Comment.Single: "",
        Comment.Special: "",
        Generic: Colors.builtin_nobold,
        Generic.Deleted: Colors.diff_removed_line,
        Generic.Emph: Colors.emphasis,
        Generic.Error: Colors.error,
        Generic.Heading: Colors.diff_diff_file,
        Generic.Inserted: Colors.diff_added_line,
        Generic.Output: "",
        Generic.Prompt: "",
        Generic.Strong: Colors.markup_bold,
        Generic.Subheading: Colors.diff_location,
        Generic.Traceback: Colors.error_simple,
    }
    background_color: str = Colors.background
    highlight_color: str = Colors.highlight
    line_number_color: str = Colors.line_numbers
    line_number_background_color: str = Colors.line_numbers_bg
