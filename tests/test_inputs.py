from pharmatrack.inputs import ask_quantity, ask_text, ask_expiry, ask_yes_no
from pharmatrack.parsing import parse_expiry


def test_ask_quantity_valid_input():
    val = iter(["5"])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


def test_ask_quantity_alphabet_then_valid_input():
    val = iter(["abc", "5"])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


def test_ask_quantity_zero_then_valid_input():
    val = iter(["0", "5"])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


def test_ask_quantity_negative_then_valid_input():
    val = iter(["-5", "5"])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


def test_ask_quantity_empty_then_whole_number():
    val = iter(["", "5"])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


def test_ask_quantity_padded_input():
    val = iter([" 5 "])
    fake_read = lambda prompt: next(val)
    assert ask_quantity("How many? ", read=fake_read) == 5


## Test for ask_test


def test_ask_text_for_valid_input():
    val = iter(["Paracetamol"])
    fake_read = lambda prompt: next(val)
    assert ask_text("Name of the medicine? ", read=fake_read) == "Paracetamol"


def test_ask_text_empty_then_valid_input():
    val = iter(["", "Paracetamol"])
    fake_read = lambda prompt: next(val)
    assert ask_text("Name of the medicine? ", read=fake_read) == "Paracetamol"


def test_ask_text_spaces_then_valid_input():
    val = iter(["  ", "Paracetamol"])
    fake_read = lambda prompt: next(val)
    assert ask_text("Name of the medicine? ", read=fake_read) == "Paracetamol"


def test_ask_text_padded_valid_input():
    val = iter(["   Paracetamol  "])
    fake_read = lambda prompt: next(val)
    assert ask_text("Name of the medicine? ", read=fake_read) == "Paracetamol"


## test for ask_expiry


def test_ask_valid_expiry():
    val = iter(["03/2027"])
    fake_read = lambda prompt: next(val)
    assert ask_expiry("Enter expiry date ", read=fake_read) == parse_expiry("03/2027")


def test_ask_random_string_then_valid_expiry():
    val = iter(["abc", "03/2027"])
    fake_read = lambda prompt: next(val)
    assert ask_expiry("Enter expiry date ", read=fake_read) == parse_expiry("03/2027")


def test_ask_invalid_date_then_valid_expiry():
    val = iter(["13/2027", "03/2027"])
    fake_read = lambda prompt: next(val)
    assert ask_expiry("Enter expiry date ", read=fake_read) == parse_expiry("03/2027")


def test_ask_empty_string_then_valid_expiry():
    val = iter(["", "03/2027"])
    fake_read = lambda prompt: next(val)
    assert ask_expiry("Enter expiry date ", read=fake_read) == parse_expiry("03/2027")


def test_ask_padded_valid_expiry():
    val = iter([" 03/2027 "])
    fake_read = lambda prompt: next(val)
    assert ask_expiry("Enter expiry date ", read=fake_read) == parse_expiry("03/2027")


# Test ask_yes_no


def test_ask_yes_no_for_y():
    val = iter(["y"])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is True


def test_ask_yes_no_for_n():
    val = iter(["n"])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is False


def test_ask_yes_no_for_YES():
    val = iter(["YES"])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is True


def test_ask_yes_no_for_padded_no():
    val = iter(["  n  "])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is False


def test_ask_yes_no_for_maybe_then_y():
    val = iter(["maybe", "y"])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is True


def test_ask_yes_no_for_empty_then_n():
    val = iter(["", "n"])
    fake_read = lambda prompt: next(val)
    assert ask_yes_no("Confirm ?", read=fake_read) is False
