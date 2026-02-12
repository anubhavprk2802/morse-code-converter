import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
MORSE_CODE_FILE = BASE_DIR /'data' /'morse_code.json'

def read_morse_code_file() -> dict:
    """
    Creates a dictionary by reading JSON file.
    """
    with open(MORSE_CODE_FILE, 'r') as file:
        codes = json.load(file)
    return codes


class MorseCode:
    def __init__(self):
        self.morse_code_dict = read_morse_code_file()

    def convert_str_to_morse_code(self, user_input: str) -> str:
        """
        Return morse code string as output.
        """
        if user_input !="":
            morse_code = ""
            user_string = user_input.upper()
            for letter in user_string:
                try:
                    if morse_code == "":
                        morse_code += self.morse_code_dict[letter]
                    else:
                        morse_code += ' ' + self.morse_code_dict[letter]
                except KeyError:
                    morse_code += ' ?'
            return morse_code

        else:
            return "Wrong/Blank Input! Please provide valid text."
