import ast

def parse_eval(expr):
    return ast.literal_eval(expr.split('#')[0].strip())
