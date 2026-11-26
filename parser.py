"""Recursive-descent parser that generates stack-based intermediate code."""
from intermediate_code import CodeGenerator
from semantic import SemanticError

class SyntaxErrorTinyC(Exception):
    pass

class Parser:
    def __init__(self, tokens, symbols):
        self.tokens = tokens
        self.pos = 0
        self.symbols = symbols
        self.generator = CodeGenerator()

    def current(self):
        return self.tokens[self.pos]

    def match(self, kind):
        if self.current().type == kind:
            token = self.current()
            self.pos += 1
            return token
        return None

    def expect(self, kind, message):
        token = self.match(kind)
        if token is None:
            current = self.current()
            raise SyntaxErrorTinyC(f"Error at line {current.line}: {message}")
        return token

    def expression(self):
        self.comparison()

    def primary(self):
        token = self.current()
        if self.match("NUMBER"):
            self.generator.emit("PUSH", int(token.text))
        elif self.match("LPAREN"):
            self.expression()
            self.expect("RPAREN", "expected ')'")
        elif self.current().type == "IDENTIFIER":
            self.pos += 1
            variable_id = self.symbols.require(token.text, token.line)
            self.generator.emit("LOAD", variable_id)
        else:
            raise SyntaxErrorTinyC(
                f"Error at line {token.line}: expected a number, variable, or '('"
            )

    def unary(self):
        if self.match("MINUS"):
            self.generator.emit("PUSH", 0)
            self.unary()
            self.generator.emit("SUB", 0)
        else:
            self.primary()

    def term(self):
        self.unary()
        while self.current().type in ("MULTIPLY", "DIVIDE"):
            operator = self.current().type
            self.pos += 1
            self.unary()
            self.generator.emit("MUL" if operator == "MULTIPLY" else "DIV", 0)

    def additive(self):
        self.term()
        while self.current().type in ("PLUS", "MINUS"):
            operator = self.current().type
            self.pos += 1
            self.term()
            self.generator.emit("ADD" if operator == "PLUS" else "SUB", 0)

    def comparison(self):
        self.additive()
        comparisons = {
            "LESS_THAN": "LT", "GREATER_THAN": "GT",
            "LESS_EQUAL": "LE", "GREATER_EQUAL": "GE",
            "EQUAL": "EQ", "NOT_EQUAL": "NE",
        }
        while self.current().type in comparisons:
            operator = comparisons[self.current().type]
            self.pos += 1
            self.additive()
            self.generator.emit(operator, 0)

    def block(self):
        self.expect("LBRACE", "expected '{'")
        while self.current().type not in ("RBRACE", "EOF"):
            self.statement()
        self.expect("RBRACE", "expected '}'")

    def statement(self):
        if self.match("KEYWORD_INT"):
            name_token = self.expect("IDENTIFIER", "expected variable name")
            variable_id = self.symbols.declare(name_token.text, name_token.line)
            if self.match("ASSIGN"):
                self.expression()
                self.generator.emit("STORE", variable_id)
            self.expect("SEMICOLON", "expected ';' after declaration")

        elif self.current().type == "IDENTIFIER":
            name_token = self.current()
            self.pos += 1
            variable_id = self.symbols.require(name_token.text, name_token.line)
            self.expect("ASSIGN", "expected '=' in assignment")
            self.expression()
            self.generator.emit("STORE", variable_id)
            self.expect("SEMICOLON", "expected ';' after assignment")

        elif self.match("KEYWORD_PRINTF"):
            self.expect("LPAREN", "expected '(' after printf")
            self.expression()
            self.expect("RPAREN", "expected ')' after printf expression")
            self.expect("SEMICOLON", "expected ';' after printf")
            self.generator.emit("PRINT", 0)

        elif self.match("KEYWORD_IF"):
            self.expect("LPAREN", "expected '(' after if")
            self.expression()
            self.expect("RPAREN", "expected ')' after condition")
            false_jump = self.generator.emit("JZ", -1)
            self.statement()
            if self.match("KEYWORD_ELSE"):
                end_jump = self.generator.emit("JMP", -1)
                self.generator.patch(false_jump, len(self.generator.code))
                self.statement()
                self.generator.patch(end_jump, len(self.generator.code))
            else:
                self.generator.patch(false_jump, len(self.generator.code))

        elif self.match("KEYWORD_WHILE"):
            loop_start = len(self.generator.code)
            self.expect("LPAREN", "expected '(' after while")
            self.expression()
            self.expect("RPAREN", "expected ')' after condition")
            exit_jump = self.generator.emit("JZ", -1)
            self.statement()
            self.generator.emit("JMP", loop_start)
            self.generator.patch(exit_jump, len(self.generator.code))

        elif self.current().type == "LBRACE":
            self.block()
        else:
            token = self.current()
            raise SyntaxErrorTinyC(f"Error at line {token.line}: expected a statement")

    def parse(self):
        while self.current().type != "EOF":
            self.statement()
        self.generator.emit("HALT", 0)
        return self.generator
