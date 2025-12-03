# src/calculator/evaluator.py

def evaluate_expression(tokens):
    # This is a very basic evaluator that only handles simple addition/subtraction of numbers.
    # It does not handle operator precedence or parentheses yet.
    if not tokens:
        return 0

    result = float(tokens[0])
    i = 1
    while i < len(tokens):
        operator = tokens[i]
        number = float(tokens[i+1])

        if operator == '+':
            result += number
        elif operator == '-':
            result -= number
        # Add more operators later
        i += 2
    return result
