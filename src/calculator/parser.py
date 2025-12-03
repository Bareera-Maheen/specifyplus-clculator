import re

def parse_expression(expression):
    # This is a basic tokenizer; a full parser would build an AST
    tokens = re.findall(r'\d+|[+\-*/()]', expression)
    return tokens
