from main.grade import Grade


class ExamChecker:

    score_needed_for_a = "1"
    score_needed_for_b = ".80"
    score_needed_for_c = ".60"
    
    @staticmethod
    def check_final_exam(score_for_final_exam):
        match score_for_final_exam:
            case ExamChecker.score_needed_for_a:
                return Grade.A
            case ExamChecker.score_needed_for_b:
                return Grade.B
            case ExamChecker.score_needed_for_c:
                return Grade.C
            case _:
                return Grade.D_OR_F