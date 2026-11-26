"""Main driver: Tiny C source -> tokens -> parser -> semantic table -> VM."""
import sys
from pathlib import Path
from lexer import tokenize, print_tokens, LexicalError
from semantic import SymbolTable, SemanticError, print_symbol_table
from parser import Parser, SyntaxErrorTinyC
from syntax_analysis import print_syntax_start, print_syntax_success
from virtual_machine import execute, RuntimeErrorTinyC
from intermediate_code import generate_tac, print_tac, print_bytecode

def read_source(path=None):
    if path:
        return Path(path).read_text(encoding="utf-8")
    return """// Sample Tiny C program
int a = 10;
int b = 3;
int result = a + b * 2;

printf(result);

while (a > 7) {
    printf(a);
    a = a - 1;
}
"""

def main():
    if len(sys.argv) > 2:
        print(f"Usage: python {Path(sys.argv[0]).name} [source-file]")
        raise SystemExit(1)
    try:
        source = read_source(sys.argv[1] if len(sys.argv) == 2 else None)
        tokens = tokenize(source)
        print_tokens(tokens)

        print_syntax_start()
        symbols = SymbolTable()
        parser = Parser(tokens, symbols)
        generator = parser.parse()
        print_syntax_success()

        print_symbol_table(symbols)
        tac = generate_tac(generator.code, symbols.names)
        print_tac(tac)
        print_bytecode(generator.code)
        print("\n============================================================")
        print("6. VIRTUAL MACHINE EXECUTION")
        print("============================================================")
        print("7. PROGRAM OUTPUT")
        print("============================================================")
        output = execute(generator.code, symbols.values)
        for value in output:
            print(value)

    except (OSError, LexicalError, SyntaxErrorTinyC, SemanticError, RuntimeErrorTinyC) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)

if __name__ == "__main__":
    main()
