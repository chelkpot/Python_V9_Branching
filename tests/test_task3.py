import io
import sys
from student_solution import task3

def run_io_fun(s):
    sys.stdin = io.StringIO(s)
    sys.stdout = io.StringIO()
    task3()
    return sys.stdout.getvalue().strip()

def test_add():
    assert run_io_fun("5\n+\n3\n") == "8"

def test_mul():
    assert run_io_fun("4\n*\n2\n") == "8"

def test_div():
    assert run_io_fun("8\n/\n2\n") == "4.0"