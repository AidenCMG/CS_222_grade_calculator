from main.project_checker import ProjectChecker
from main.grade import Grade

def test_project_checker_returns_A_for_master():
    assert ProjectChecker.check_project("m") == Grade.A

def test_project_checker_returns_A_for_proficient():
    assert ProjectChecker.check_project("p") == Grade.A

def test_project_checker_returns_A_for_starter():
    assert ProjectChecker.check_project("s") == Grade.A

def test_project_checker_returns_B_for_unassessable():
    assert ProjectChecker.check_project("u") == Grade.B

def test_final_project_checker_returns_A_for_master():
    assert ProjectChecker.check_final_project("m") == Grade.A

def test_final_project_checker_returns_B_for_proficient():
    assert ProjectChecker.check_final_project("p") == Grade.B

def test_final_project_checker_returns_C_for_starter():
    assert ProjectChecker.check_final_project("s") == Grade.C

def test_final_project_checker_returns_D_or_F_for_unassessable():
    assert ProjectChecker.check_final_project("u") == Grade.D_OR_F