from main.assignment_checker import AssignmentChecker


def test_assignments_needed_for_a_returns_a():
    assert AssignmentChecker.check_completed_assignments("7") == "A"

def test_assignments_needed_for_b_returns_b():
    assert AssignmentChecker.check_completed_assignments("6") == "B"

def test_assignments_needed_for_c_returns_c():
    assert AssignmentChecker.check_completed_assignments("5") == "C"

def test_assignments_needed_for_d_or_f_returns_d_or_f():
    assert AssignmentChecker.check_completed_assignments("4") == "D or F"
