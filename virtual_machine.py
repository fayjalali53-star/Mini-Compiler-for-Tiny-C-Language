"""Stack virtual machine that executes generated Tiny C bytecode."""
class RuntimeErrorTinyC(Exception):
    pass

def execute(code, variables):
    stack = []
    pc = 0
    output = []
    while 0 <= pc < len(code):
        instruction = code[pc]
        pc += 1
        op, arg = instruction.op, instruction.arg

        if op == "PUSH":
            stack.append(arg)
        elif op == "LOAD":
            stack.append(variables[arg])
        elif op == "STORE":
            if not stack:
                raise RuntimeErrorTinyC("Runtime error: stack underflow")
            variables[arg] = stack.pop()
        elif op in ("ADD", "SUB", "MUL", "DIV", "LT", "GT", "LE", "GE", "EQ", "NE"):
            if len(stack) < 2:
                raise RuntimeErrorTinyC("Runtime error: stack underflow")
            b, a = stack.pop(), stack.pop()
            if op == "ADD": result = a + b
            elif op == "SUB": result = a - b
            elif op == "MUL": result = a * b
            elif op == "DIV":
                if b == 0:
                    raise RuntimeErrorTinyC("Runtime error: division by zero")
                result = int(a / b)  # C-style integer division, truncating toward zero
            elif op == "LT": result = int(a < b)
            elif op == "GT": result = int(a > b)
            elif op == "LE": result = int(a <= b)
            elif op == "GE": result = int(a >= b)
            elif op == "EQ": result = int(a == b)
            else: result = int(a != b)
            stack.append(result)
        elif op == "PRINT":
            if not stack:
                raise RuntimeErrorTinyC("Runtime error: stack underflow")
            output.append(stack.pop())
        elif op == "JMP":
            pc = arg
        elif op == "JZ":
            if not stack:
                raise RuntimeErrorTinyC("Runtime error: stack underflow")
            if stack.pop() == 0:
                pc = arg
        elif op == "HALT":
            break
        else:
            raise RuntimeErrorTinyC(f"Unknown instruction: {op}")
    return output
