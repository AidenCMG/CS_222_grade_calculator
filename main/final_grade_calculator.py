from main.grade import Grade


class FinalGradeCalculator:

    def calculate_final_grade(category_grades):
        return min(category_grades)

    def calculate_project_grade(project_grades):
        if all(grade == Grade.A for grade in project_grades):
            return Grade.A
        else:
            return Grade.B    
            
        
