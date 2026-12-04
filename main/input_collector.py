from main.display import Display


class InputCollector():

    def get_valid_input(valid_choices):
        while True:
            user_input = input().strip().lower()
            if user_input in valid_choices:
                return user_input
            else:
                Display.show_invalid_input_message(valid_choices)