from main.grade import Grade


class AchievementChecker():

    achievements_needed_for_a = "6"
    achievements_needed_for_b = "4"
    achievements_needed_for_c = "3"

    def check_completed_achievements(achievements_completed):

        match achievements_completed:
            case AchievementChecker.achievements_needed_for_a:
                return Grade.A               
            case AchievementChecker.achievements_needed_for_b:
                return Grade.B
            case AchievementChecker.achievements_needed_for_c:
                return Grade.C
            case _:
                return Grade.D_OR_F