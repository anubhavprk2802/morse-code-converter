from morse_code import MorseCode

def test_sos_morse_code():
    cls_ins = MorseCode()
    assert cls_ins.convert_str_to_morse_code("SOS") == "... --- ..."

def test_case_insensitive():
    cls_ins = MorseCode()
    case1 = cls_ins.convert_str_to_morse_code("HeLLo")
    case2 = cls_ins.convert_str_to_morse_code("HELLO")
    assert case1 == case2

def test_digit_morse_code():
    cls_ins = MorseCode()
    assert cls_ins.convert_str_to_morse_code("123") == ".---- ..--- ...--"

def test_spacing_morse_code():
    cls_ins = MorseCode()
    assert cls_ins.convert_str_to_morse_code("HI THERE") == ".... .. / - .... . .-. ."

def test_unknown_char():
    cls_ins = MorseCode()
    assert cls_ins.convert_str_to_morse_code("HI#") == ".... .. ?"

def test_blank_input():
    cls_ins = MorseCode()
    assert cls_ins.convert_str_to_morse_code("") == "Wrong/Blank Input! Please provide valid text."
