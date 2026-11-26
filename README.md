# Mini C Compiler in Python — Tiny C Language

Pipeline: Tiny C source -> Lexical analysis -> Syntax & semantic analysis -> TAC -> optional bytecode -> VM execution -> Program output.

Separate modules: lexer.py, parser.py, semantic.py, syntax_analysis.py, intermediate_code.py, virtual_machine.py, main.py. Sample input: example.tc.

Run:
```bash
python main.py
python main.py example.tc
python -m unittest -v
```
No external packages are required. This is an educational subset of Tiny C.
# Mini-Compiler-for-Tiny-C-Language
A Python-based Mini C Compiler for the Tiny C language, implementing Lexical Analysis, Syntax Analysis, Semantic Analysis, Intermediate Code Generation (TAC), Bytecode Generation, and Virtual Machine Execution. Displays the compilation process and program output in the terminal.
