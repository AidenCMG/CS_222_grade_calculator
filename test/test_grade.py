from main.grade import Grade

def test_grade_prints_A_accurately():
    assert str(Grade.A) == "A"

def test_grade_prints_B_accurately():
    assert str(Grade.B) == "B"

def test_grade_prints_C_accurately():
    assert str(Grade.C) == "C"

def test_grade_prints_D_or_F_accurately():
    assert str(Grade.D_OR_F) == "D/F"