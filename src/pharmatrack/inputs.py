from pharmatrack.parsing import parse_expiry
from datetime import date


def ask_quantity(prompt: str, read=input) -> int:
    while True:
        user_input = read(prompt).strip()
        try:
            quantity = int(user_input)
        except ValueError:
            print("Please enter a valid number.")
            continue
        if quantity > 0:
            return quantity
        print("Quantity must be at least 1.")


def ask_text(prompt: str, read=input) -> str:
    while True:
        user_input = read(prompt).strip()
        if user_input != "":
            return user_input
        print("Please type something.")


def ask_expiry(prompt: str, read=input) -> date:
    while True:
        user_input = read(prompt).strip()
        try:
            return parse_expiry(user_input)
        except ValueError:
            print("Type month and year, like 03/2027.")


def ask_yes_no(prompt: str, read=input) -> bool:
    while True:
        user_input = read(prompt).lower().strip()
        if user_input in ["y", "yes"]:
            return True
        elif user_input in ["n", "no"]:
            return False
        print("Type y for yes or n for no.")
