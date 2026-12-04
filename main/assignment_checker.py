from main.grade import Grade


class AssignmentChecker():

    assignments_needed_for_a = "7"
    assignments_needed_for_b = "6"
    assignments_needed_for_c = "5"

    @staticmethod
    def check_completed_assignments(assignments_completed):
        match assignments_completed:
            case AssignmentChecker.assignments_needed_for_a:
                return Grade.A
            case AssignmentChecker.assignments_needed_for_b:
                return Grade.B
            case AssignmentChecker.assignments_needed_for_c:
                return Grade.C
            case _:
                return Grade.D_OR_F
    