class Display():

    def show_assignment_prompt():
        print("Enter number of completed assignments: ")

    def show_achievement_prompt():
        print("Enter number of completed achievments: ")

    def show_mid_semester_self_assessment_prompt():
        print("Did you complete the mid-semester self-assessment? (Y/N): ")

    def show_project_1_iteration_1_prompt():
        print("Select grade on project 1 iteration 1 (M/P/S/U): ")

    def show_project_1_iteration_2_prompt():
        print("Select grade on project 2 iteration 2 (M/P/S/U): ")

    def show_final_project_iteration_1_prompt():
        print("Select grade on final project iteration 1 (M/P/S/U): ") 

    def show_final_project_iteration_2_prompt():
        print("Select grade on final project iteration 2 (M/P/S/U): ") 

    def show_final_project_iteration_3_prompt():
         print("Select grade on final project iteration 3 (M/P/S/U): ") 

    def show_final_exam_prompt():
         print("Enter score for final exam (1/.80/.60/0): ") 

    def show_final_grade(final_grade):
        print(f"Final Course Grade: {final_grade}")

    def show_invalid_input_message(valid_choices):
        print(f"Invalid input. Please enter one of the following: {', '.join(valid_choices)}")
