# -*- coding: utf-8 -*-
"""
    pygments.styles.solarized
    ~~~~~~~~~~~~~~~~~~~~~~~~~

    SDC by Lev Velykoivanenko

    A Pygments style for the SDC theme (licensed under GPLv3).
    See: https://github.com/altercation/solarized
"""
__all__ = "SdcStyle"

from pygments.style import Style
from pygments.token import Comment, Error, Generic, Keyword, Literal, Name, Number, Operator, \
    Punctuation, String, Text, Token, Whitespace, Escape, Other

colors = {
    "background": "#141F2E",
    "default": "#f5f5f5",
    "comment": "#7f7f7f",
    "comment-multiline": "italic #7f7f7f",
    "string": "#11cf45",
    "documentation": "italic #50F050",
    "number": "#ff9d00",
    "keyword": "bold #558eff",
    "type": "#91CCFF",
    "builtin": "bold #aa00aa",
    "builtin-nobold": "nobold #aa00aa",
    "decorator": "nobold #FC7A00",
    "preprocessor": "bold #FC7A00",
    "function": "bold #f5f5f5",
    "constant": "#ffee80",
    "namespace": "#80ffbb",
    "label": "bold #FC7A00",
    "literal": "#A0FFA0",
    "shebang": "italic #0088ff",
    "error": "underline bold #FF8080",
    "error-simple": "nounderline nobold #FF8080",
    "diff:ignore": "#777777",
    "diff:added-line": "#3ad900",
    "diff:removed-line": "#ffee80",
    "diff:changed-line": "#ff9d00",
    "diff:diff-file": "bold #0088ff",
    "diff:location": "#0088ff",
    "diff:special-case": "bold #ff0044",
    "emphasis": "italic #558eff",
    "markup:bold": "bold #558eff",
    "highlight": "bg:#375780 #f5f5f5",
    "escape": "bold #83A6C1",
    "line-numbers": "#808080",
    "line-numbers-bg": "#282828",
}


class SdcStyle(Style):
    """
    The SDC style.
    """
    styles = {
        Token: colors["default"],

        Text: colors["default"],
        Whitespace: "",
        Escape: colors["escape"],
        Error: colors["error"],
        Other: "",

        Keyword: colors["keyword"],
        Keyword.Constant: colors["keyword"],
        Keyword.Declaration: colors["keyword"],
        Keyword.Namespace: colors["keyword"],
        Keyword.Pseudo: colors["keyword"],
        Keyword.Reserved: colors["keyword"],
        Keyword.Type: colors["type"],

        Name: colors["default"],
        Name.Attribute: "",
        Name.Builtin: colors["builtin"],
        Name.Builtin.Pseudo: colors["decorator"],
        Name.Class: colors["function"],
        Name.Constant: colors["constant"],  # consider using keyword instead
        Name.Decorator: colors["decorator"],
        Name.Entity: colors["escape"],
        Name.Exception: colors["builtin"],
        Name.Function: colors["function"],
        Name.Function.Magic: colors["builtin"],
        Name.Property: "",
        Name.Label: colors["label"],
        Name.Namespace: colors["namespace"],
        Name.Other: "",
        Name.Tag: "",
        Name.Variable: colors["default"],
        Name.Variable.Class: "",
        Name.Variable.Global: "",
        Name.Variable.Instance: colors["decorator"],
        Name.Variable.Magic: colors["builtin-nobold"],

        Literal: colors["literal"],
        Literal.Date: "",

        String: colors["string"],
        String.Affix: colors["string"],
        String.Backtick: "",
        String.Char: "",
        String.Delimiter: "",
        String.Doc: colors["documentation"],
        String.Double: "",
        String.Escape: colors["escape"],
        String.Heredoc: colors["keyword"],
        String.Interpol: colors["escape"],
        String.Other: "",
        String.Regex: colors["escape"],
        String.Single: "",
        String.Symbol: "",

        Number: colors["number"],
        Number.Bin: "",
        Number.Float: "",
        Number.Hex: "",
        Number.Integer: "",
        Number.Integer.Long: "",
        Number.Oct: "",

        Operator: colors["default"],
        Operator.Word: colors["keyword"],

        Punctuation: colors["default"],

        Comment: colors["comment"],
        Comment.Hashbang: colors["shebang"],
        Comment.Multiline: colors["comment-multiline"],
        Comment.Preproc: colors["preprocessor"],
        Comment.PreprocFile: colors["string"],
        Comment.Single: "",
        Comment.Special: "",

        Generic: "#AA00AA",
        Generic.Deleted: colors["diff:removed-line"],
        Generic.Emph: colors["emphasis"],
        Generic.Error: colors["error"],
        Generic.Heading: colors["diff:diff-file"],
        Generic.Inserted: colors["diff:added-line"],
        Generic.Output: "",
        Generic.Prompt: "",
        Generic.Strong: colors["markup:bold"],
        Generic.Subheading: colors["diff:location"],
        Generic.Traceback: colors["error-simple"],
    }
    background_color = colors["background"]
    highlight_color = colors["highlight"]
    line_number_color = colors["line-numbers"]
    line_number_background_color = colors["line-numbers-bg"]
