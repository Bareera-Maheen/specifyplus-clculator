import pytest
from src.calculator.parser import parse_expression

def test_parse_simple_addition():
    # This test will initially fail as parse_expression is not yet implemented
    assert parse_expression("1 + 2") == ['1', '+', '2']

def test_parse_simple_subtraction():
    # This test will initially fail as parse_expression is not yet implemented
    assert parse_expression("5 - 3") == ['5', '-', '3']
