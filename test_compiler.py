import unittest
from lexer import tokenize
from semantic import SymbolTable, SemanticError
from parser import Parser
from virtual_machine import execute

class CompilerTests(unittest.TestCase):
    def compile_run(self, source):
        symbols = SymbolTable()
        parser = Parser(tokenize(source), symbols)
        generator = parser.parse()
        return execute(generator.code, symbols.values)

    def test_sample_output(self):
        source = open("example.tc", encoding="utf-8").read()
        self.assertEqual(self.compile_run(source), [16, 10, 9, 8])

    def test_if_else(self):
        self.assertEqual(self.compile_run(
            "int x=5; if(x>3) printf(1); else printf(0);"
        ), [1])

    def test_undeclared(self):
        with self.assertRaises(SemanticError):
            self.compile_run("x=5;")

    def test_duplicate(self):
        with self.assertRaises(SemanticError):
            self.compile_run("int x; int x;")

if __name__ == "__main__":
    unittest.main()
