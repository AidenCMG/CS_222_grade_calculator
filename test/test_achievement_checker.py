from main.achievement_checker import AchievementChecker
from main.grade import Grade

def test_achievements_needed_for_a_returns_a():
    assert AchievementChecker.check_completed_achievements("6") == Grade.A

def test_achievements_needed_for_b_returns_b():
    assert AchievementChecker.check_completed_achievements("4") == Grade.B

def test_five_achievements_needed_for_b_returns_b():
    assert AchievementChecker.check_completed_achievements("5") == Grade.B

def test_achievements_needed_for_c_returns_c():
    assert AchievementChecker.check_completed_achievements("3") == Grade.C

def test_achievements_needed_for_d_or_f_returns_d_or_f():
    assert AchievementChecker.check_completed_achievements("2") == Grade.D_OR_F