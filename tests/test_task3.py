import pytest
from student_solution import task3
from io import StringIO
import sys

def run_io_fun(input_str):
    old_in = sys.stdin
    old_out = sys.stdout
    sys.stdin = StringIO(input_str)
    sys.stdout = StringIO()
    try:
        task3()
        output = sys.stdout.getvalue().strip()
        # приводим к float для корректного сравнения чисел
        return float(output) if '.' in output else int(output)
    finally:
        sys.stdin = old_in
        sys.stdout = old_out

def test_add():
    assert run_io_fun("5\n+\n3\n") == 8
    assert run_io_fun("2\n+\n2.5\n") == 4.5

def test_sub():
    assert run_io_fun("7\n-\n3\n") == 4
    assert run_io_fun("10.5\n-\n3\n") == 7.5

def test_mul():
    assert run_io_fun("4\n*\n2\n") == 8
    assert run_io_fun("3\n*\n2.5\n") == 7.5

def test_div():
    assert run_io_fun("10\n/\n2\n") == 5
    assert run_io_fun("7.5\n/\n2.5\n") == 3