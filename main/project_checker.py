from main.grade import Grade


class ProjectChecker():

    starter = "s"
    proficient = "p"
    master = "m"

    @staticmethod
    def check_project(project_level):
        match project_level:
            case ProjectChecker.master | ProjectChecker.proficient | ProjectChecker.starter:
                return Grade.A
            case _:
                return Grade.B

    @staticmethod
    def check_final_project(final_project_level):
        match final_project_level:
            case ProjectChecker.master:
                return Grade.A
            case ProjectChecker.proficient:
                return Grade.B
            case ProjectChecker.starter:
                return Grade.C
            case _:
                return Grade.D_OR_F