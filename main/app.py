from main.achievement_checker import AchievementChecker
from main.assignment_checker import AssignmentChecker
from main.display import Display
from main.exam_checker import ExamChecker
from main.final_grade_calculator import FinalGradeCalculator
from main.grade import Grade
from main.input_collector import InputCollector
from main.project_checker import ProjectChecker


class Main():

    @staticmethod
    def run():
       category_grades = [
           Main.get_assignment_grade(),
           Main.get_achievement_grade(),
           Main.get_self_assessment_result(),
           Main.get_project_grade(),
           Main.get_final_project_grade(),
           Main.get_final_exam_grade()
       ]
       final_grade = FinalGradeCalculator.calculate_final_grade(category_grades)
       Display.show_final_grade(final_grade)

    @staticmethod
    def get_assignment_grade():
        Display.show_assignment_prompt()
        valid_choices = {"0", "1", "2", "3", "4", "5", "6", "7"}
        assignments_completed = InputCollector.get_valid_input(valid_choices)
        grade = AssignmentChecker.check_completed_assignments(assignments_completed)
        return grade

    @staticmethod
    def get_achievement_grade():
        Display.show_achievement_prompt()
        valid_choices = {"0", "1", "2", "3", "4", "5", "6"}
        achievements_completed = InputCollector.get_valid_input(valid_choices)
        grade = AchievementChecker.check_completed_achievements(achievements_completed)
        return grade

    @staticmethod
    def get_self_assessment_result():
        Display.show_mid_semester_self_assessment_prompt()
        valid_choices = {"y", "n"}
        response = InputCollector.get_valid_input(valid_choices)
        if response == "y":
            return Grade.A
        elif response == "n":
            return Grade.D_OR_F
    
    @staticmethod
    def get_project_grade():
        project_prompts = [
            Display.show_project_1_iteration_1_prompt,
            Display.show_project_1_iteration_2_prompt,
            Display.show_final_project_iteration_1_prompt,
            Display.show_final_project_iteration_2_prompt,
        ]
        project_grades = []
        for show_prompt in project_prompts:
            show_prompt()
            valid_choices = {"m", "p", "s", "u"}
            level_achieved = InputCollector.get_valid_input(valid_choices)
            grade = ProjectChecker.check_project(level_achieved)
            project_grades.append(grade)
            category_grade = FinalGradeCalculator.calculate_project_grade(project_grades)
        return category_grade

    @staticmethod
    def get_final_project_grade():
        Display.show_final_project_iteration_3_prompt()
        valid_choices = {"m", "p", "s", "u"}
        level_achieved = InputCollector.get_valid_input(valid_choices)
        grade = ProjectChecker.check_project(level_achieved)
        return grade

    @staticmethod
    def get_final_exam_grade():
        Display.show_final_exam_prompt()
        valid_choices = {"1", ".80", ".60", "0"}
        score_for_final_exam = InputCollector.get_valid_input(valid_choices)
        grade = ExamChecker.check_final_exam(score_for_final_exam)
        return grade

if __name__ == "__main__":
    Main.run()