"""Lexical analyzer for the Tiny C compiler."""
from dataclasses import dataclass

KEYWORDS = {
    "int": "KEYWORD_INT",
    "if": "KEYWORD_IF",
    "else": "KEYWORD_ELSE",
    "while": "KEYWORD_WHILE",
    "printf": "KEYWORD_PRINTF",
}
SINGLE = {
    "(": "LPAREN", ")": "RPAREN", "{": "LBRACE", "}": "RBRACE",
    ";": "SEMICOLON", "=": "ASSIGN", "+": "PLUS", "-": "MINUS",
    "*": "MULTIPLY", "/": "DIVIDE", "<": "LESS_THAN", ">": "GREATER_THAN",
}
DOUBLE = {
    "<=": "LESS_EQUAL", ">=": "GREATER_EQUAL",
    "==": "EQUAL", "!=": "NOT_EQUAL",
}

@dataclass(frozen=True)
class Token:
    type: str
    text: str
    line: int

class LexicalError(Exception):
    pass

def tokenize(source):
    tokens = []
    i, line = 0, 1
    n = len(source)

    def add(kind, text):
        tokens.append(Token(kind, text, line))

    while i < n:
        ch = source[i]
        if ch.isspace():
            if ch == "\n":
                line += 1
            i += 1
            continue

        if source.startswith("//", i):
            while i < n and source[i] != "\n":
                i += 1
            continue

        if source.startswith("/*", i):
            i += 2
            while i < n and not source.startswith("*/", i):
                if source[i] == "\n":
                    line += 1
                i += 1
            if i >= n:
                raise LexicalError(f"Error at line {line}: unterminated comment")
            i += 2
            continue

        if ch.isalpha() or ch == "_":
            start = i
            while i < n and (source[i].isalnum() or source[i] == "_"):
                i += 1
            word = source[start:i]
            add(KEYWORDS.get(word, "IDENTIFIER"), word)
            continue

        if ch.isdigit():
            start = i
            while i < n and source[i].isdigit():
                i += 1
            add("NUMBER", source[start:i])
            continue

        pair = source[i:i+2]
        if pair in DOUBLE:
            add(DOUBLE[pair], pair)
            i += 2
            continue

        if ch in SINGLE:
            add(SINGLE[ch], ch)
            i += 1
            continue

        raise LexicalError(f"Error at line {line}: invalid character '{ch}'")

    tokens.append(Token("EOF", "EOF", line))
    return tokens

def print_tokens(tokens):
    print("\n============================================================")
    print("1. LEXICAL ANALYSIS")
    print("============================================================")
    print(f"{'No.':<6} {'TOKEN TYPE':<18} {'LEXEME':<18} LINE")
    print("------------------------------------------------------------")
    for index, token in enumerate(tokens, 1):
        print(f"{index:<6} {token.type:<18} {token.text:<18} {token.line}")
    print(f"\nLexical analysis completed: {len(tokens) - 1} tokens recognized.")
