from main.assignment_checker import AssignmentChecker
from main.grade import Grade


def test_assignments_needed_for_a_returns_a():
    assert AssignmentChecker.check_completed_assignments("7") == Grade.A

def test_assignments_needed_for_b_returns_b():
    assert AssignmentChecker.check_completed_assignments("6") == Grade.B

def test_assignments_needed_for_c_returns_c():
    assert AssignmentChecker.check_completed_assignments("5") == Grade.C

def test_assignments_needed_for_d_or_f_returns_d_or_f():
    assert AssignmentChecker.check_completed_assignments("4") == Grade.D_OR_F
