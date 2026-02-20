import pytest
from student_solution import task4
from io import StringIO
import sys

def run_io_fun(input_str):
    old_in = sys.stdin
    old_out = sys.stdout
    sys.stdin = StringIO(input_str)
    sys.stdout = StringIO()
    try:
        task4()
        output = sys.stdout.getvalue().strip()
        # возвращаем float, последняя цифра в выводе — сумма
        last_line = output.splitlines()[-1]
        value = last_line.split()[-1]
        return float(value)
    finally:
        sys.stdin = old_in
        sys.stdout = old_out

def test_payment():
    assert run_io_fun("56.77\n11\n") == 624.47
    assert run_io_fun("77.25\n75\n") == 5793.75
    assert run_io_fun("100\n2\n") == 200.0