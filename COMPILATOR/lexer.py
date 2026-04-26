import re
from errors import LexerError

TOKEN_SPEC = [
    ("FLOAT", r"\d+\.\d+"),
    ("INT", r"\d+"),
    ("BOOL", r"\btrue\b|\bfalse\b"),
    ("IF", r"\bif\b"),
    ("WHILE", r"\bwhile\b"),
    ("PRINT", r"\bprint\b"),
    ("TYPE", r"\bint\b|\bfloat\b|\bbool\b"),
    ("ID", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("OP", r"==|!=|<=|>=|&&|\|\||[+\-*/%<>=!]"),
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("SEMI", r";"),
    ("SKIP", r"[ \t\n]+"),
    ("MISMATCH", r"."),
]

class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}({self.value})"

def tokenize(code):
    tokens = []
    pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)

    for match in re.finditer(pattern, code):
        kind = match.lastgroup
        value = match.group()

        if kind == "SKIP":
            continue

        if kind == "MISMATCH":
            raise LexerError(f"Caracter necunoscut: {value}")

        tokens.append(Token(kind, value))

    tokens.append(Token("EOF", "EOF"))
    return tokens