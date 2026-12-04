from main.exam_checker import ExamChecker
from main.grade import Grade

def test_score_needed_for_a_returns_a():
    assert ExamChecker.check_final_exam("1") == Grade.A

def test_score_needed_for_b_returns_b():
    assert ExamChecker.check_final_exam(".80") == Grade.B

def test_score_needed_for_c_returns_c():
    assert ExamChecker.check_final_exam(".60") == Grade.C

def test_score_needed_for_d_or_f_returns_d_or_f():  
    assert ExamChecker.check_final_exam("0") == Grade.D_OR_F