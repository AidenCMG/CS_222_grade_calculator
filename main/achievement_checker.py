from main.grade import Grade


class AchievementChecker():

    achievements_needed_for_a = "6"
    achievements_needed_for_b = "4"
    achievements_needed_for_c = "3"

    def check_completed_achievements(achievements_completed):

        if achievements_completed == AchievementChecker.achievements_needed_for_a:
            return Grade.A
        elif achievements_completed >= AchievementChecker.achievements_needed_for_b:
            return Grade.B
        elif achievements_completed >= AchievementChecker.achievements_needed_for_c:
            return Grade.C
        else:
            return Grade.D_OR_F 
         