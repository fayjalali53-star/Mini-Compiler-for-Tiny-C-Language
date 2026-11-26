"""Semantic analyzer and symbol table for Tiny C."""
class SemanticError(Exception):
    pass

class SymbolTable:
    def __init__(self):
        self.names = []
        self.values = []

    def find(self, name):
        try:
            return self.names.index(name)
        except ValueError:
            return -1

    def declare(self, name, line):
        if self.find(name) >= 0:
            raise SemanticError(f"Error at line {line}: SEMANTIC ERROR: variable already declared")
        if len(self.names) >= 256:
            raise SemanticError(f"Error at line {line}: too many variables")
        self.names.append(name)
        self.values.append(0)
        return len(self.names) - 1

    def require(self, name, line):
        index = self.find(name)
        if index < 0:
            raise SemanticError(f"Error at line {line}: SEMANTIC ERROR: use of undeclared variable")
        return index

def print_symbol_table(symbols):
    print("\n============================================================")
    print("3. SEMANTIC ANALYSIS")
    print("============================================================")
    print(f"{'INDEX':<6} {'IDENTIFIER':<20} {'DATA TYPE':<12} INITIAL VALUE")
    print("------------------------------------------------------------")
    for index, name in enumerate(symbols.names):
        print(f"{index:<6} {name:<20} {'int':<12} {symbols.values[index]}")
    print(f"\nSemantic analysis completed: {len(symbols.names)} variable(s) in symbol table.")
    print("Checks: duplicate declarations and use of undeclared variables.")
