from pharmatrack.cli import run_menu
from datetime import date
from pharmatrack.inventory import Inventory


def main():
    inventory = Inventory()
    run_menu(inventory, date.today, input)


if __name__ == "__main__":
    main()
