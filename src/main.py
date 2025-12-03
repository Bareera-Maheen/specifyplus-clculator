# src/main.py

import sys

from calculator.parser import parse_expression
from calculator.evaluator import evaluate_expression

def main():
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        # Placeholder for actual parsing and evaluation
        print(f"Processing expression: {expression}")
        # result = evaluate_expression(parse_expression(expression))
        # print(f"Result: {result}")
    else:
        print("Usage: python main.py \"<expression>\"")

if __name__ == "__main__":
    main()
