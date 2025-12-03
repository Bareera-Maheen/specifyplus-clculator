import pytest
import subprocess
import sys

def test_cli_simple_addition():
    # This test will initially fail as main.py does not yet fully evaluate expressions
    command = [sys.executable, "src/main.py", "1+2"]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    assert "Result: 3" in result.stdout

def test_cli_simple_subtraction():
    # This test will initially fail as main.py does not yet fully evaluate expressions
    command = [sys.executable, "src/main.py", "5-3"]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    assert "Result: 2" in result.stdout
