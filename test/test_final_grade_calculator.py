from main.final_grade_calculator import FinalGradeCalculator
from main.grade import Grade

def test_calculate_final_grade_returns_lowest_grade():
    category_grades = [Grade.A, Grade.B, Grade.C, Grade.D_OR_F]
    assert FinalGradeCalculator.calculate_final_grade(category_grades) == Grade.D_OR_F

def test_calculate_project_grade_returns_A_when_all_grades_are_A():
    project_grades = [Grade.A, Grade.A, Grade.A]
    assert FinalGradeCalculator.calculate_project_grade(project_grades) == Grade.A

def test_calculate_project_grade_returns_B_when_not_all_grades_are_A():
    project_grades = [Grade.A, Grade.B, Grade.A]
    assert FinalGradeCalculator.calculate_project_grade(project_grades) == Grade.B