"""
    pygments.lexers.ursa
    ~~~~~~~~~~~~~~~~~~~~

    Lexer for Ursa.

    :copyright: Copyright 2006-2024 by the Pygments team.
    :license: BSD, see LICENSE for details.
"""

from pygments.lexer import bygroups, include, RegexLexer
from pygments.token import Comment, Operator, Keyword, Name, String, \
    Number, Punctuation, Whitespace
import pygments.unistring as uni

__all__ = ['CustomLexer']

URSA_IDENT_START = ('(?:[$_' + uni.combine('Lu', 'Ll', 'Lt', 'Lm', 'Lo', 'Nl') +
                  ']|\\\\u[a-fA-F0-9]{4})')
URSA_IDENT_PART = ('(?:[$' + uni.combine('Lu', 'Ll', 'Lt', 'Lm', 'Lo', 'Nl',
                                       'Mn', 'Mc', 'Nd', 'Pc') +
                 '\u200c\u200d]|\\\\u[a-fA-F0-9]{4})')
URSA_IDENT = URSA_IDENT_START + '(?:' + URSA_IDENT_PART + ')*'


class CustomLexer(RegexLexer):
    """
    For Ursa source code.
    """

    name = 'Ursa'
    url = 'https://ursalang.github.io'
    aliases = ['ursa', 'ursalang']
    filenames = ['*.ursa']
    mimetypes = ['application/x-ursa', 'text/x-ursa']

    tokens = {
        'commentsandwhitespace': [
            (r'\s+', Whitespace),
            (r'//.*?$', Comment.Single),
            (r'/\*', Comment.Multiline, 'comment'),
        ],
        'comment': [
            (r'[^*/]+', Comment.Multiline),
            (r'/\*', Comment.Multiline, '#push'),
            (r'\*/', Comment.Multiline, '#pop'),
            (r'[*/]', Comment.Multiline),
        ],
        'root': [
            (r'\A#! ?/.*?$', Comment.Hashbang),  # recognized by ursa
            include('commentsandwhitespace'),

            # Numeric literals
            (r'0b[01]+', Number.Bin),
            (r'0x[0-9a-fA-F]+', Number.Hex),
            (r'([0-9]*\.)?[0-9]+(e[-+]?[0-9]+)?i\b', Number),
            (r'[0-9]*\.[0-9]+(e[-+]?[0-9]+)?|[0-9]+e[-+]?[0-9]+', Number.Float),
            (r'[0-9]+', Number.Integer),

            (r'~|:|\\(?=\n)|'
             r'<<|>>>?|=>|==?|!=?|:=|(?:<=|>=|[-<>+*%&|^/])', Operator),
            (r'[{(\[;,]', Punctuation),
            (r'[})\].]', Punctuation),

            (r'(asm|await|break|continue|else|fn|gen|if|in|launch|loop|match|pub|return|yield)\b', Keyword),
            (r'(enum|struct|trait|typealias)(\s+)(' + URSA_IDENT + ')',
             bygroups(Keyword.Declaration, Whitespace, Name.Class)),
            (r'(enum|for|impl|let|struct|trait|typealias|var|use)\b', Keyword.Declaration),
            (r'(Any|Arith|Bool|Bytes|Complex|DirValue|Eq|Float32|Float|Fn|Gen|Int8|Int16|Int32|Int64|List|Map|Num|Option|Prompt|Result|Self|Step|Str|UInt8|UInt16|UInt32|UInt64|Void)\b', Keyword.Type),

            (r'(true|false|void)\b', Keyword.Constant),
            (r'(and|is|or|not)\b', Operator.Word),

            (r'(print|write|writeError|debug|pi|infinity|sqrt|exp|log|sin|cos|tan|asin|acos|atan2|atan|sinh|cosh|tanh|range|repeat|lines|readLine|readAll|random|randomInt|randomSeed|sleep|now|clock|exit|env|hostname|isTerminal|terminalSize)\b', Name.Builtin),

            # Match stuff like: function() {...}
            (r'([a-zA-Z_?.$][\w?.$]*)(?=\(\) \{)', Name.Other),

            # Raw strings: r"...", r#"..."#, r##"..."## etc.
            (r'(?s)r(#*)".*?"\1', String.Double),

            # Byte strings: b"..."
            (r'b"(\\\\|\\[^\\]|[^"\\])*"', String.Double),

            (URSA_IDENT, Name.Other),
            (r'"(\\\\|\\[^\\]|[^"\\])*"', String.Double),
        ],
    }
