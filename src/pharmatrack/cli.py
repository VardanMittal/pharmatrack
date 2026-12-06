from pharmatrack.inputs import ask_text, ask_expiry, ask_quantity, ask_yes_no
from pharmatrack.models import Batch, Medicine
from pharmatrack.inventory import Inventory
from pharmatrack.formatting import format_stock
from datetime import date


def add_batch_flow(inventory: Inventory, today: date, input_fn=input):
    name = ask_text("Enter the name of the medicine ", input_fn)
    strength = ask_text("Enter the strength of the medicine ", input_fn)
    batch_number = ask_text("Enter the batch number of the medicine ", input_fn)
    expiry_date = ask_expiry("Enter the expiry for the batch ", input_fn)
    if expiry_date <= today:
        if not ask_yes_no("The expiry date has passed. Add anyway? (yes/no)", input_fn):
            print("Inventory updation cancelled")
            return

    quantity = ask_quantity("Enter the quantity ", input_fn)

    batch = Batch(Medicine(name, strength), batch_number, expiry_date, quantity)

    try:
        inventory.add_batch(batch)
    except ValueError as e:
        print(f"Could not add batch: {e}")
        return
    print("Batch is added to the inventory...")


def list_flow(inventory: Inventory, today: date):
    batches = inventory.list_batches()
    if batches == []:
        print("No stock till now, please add some batches first.")
        return
    print(format_stock(batches))


def search_flow(inventory: Inventory, today: date, input_fn=input):
    name = ask_text("Enter the name of the medicine ", input_fn)
    batches = inventory.search_by_name(name)
    if len(batches) == 0:
        print("No medicine found")
        return
    print(format_stock(batches))


def expiring_soon_flow(inventory: Inventory, today: date, input_fn=input):
    days = ask_quantity("Show medicines expiring within how many days?", input_fn)
    expiring_batches = inventory.expiring_within(days, today)
    if len(expiring_batches) == 0:
        print(f"No medicine expires in the next {days} days")
        return
    print(f"Expiring in the next {days} days")
    print(format_stock(expiring_batches))


def run_menu(inventory: Inventory, today_fn=date.today, input_fn=input):
    while True:
        today = today_fn()
        print("0. Exit the program")
        print("1. Add medicine")
        print("2. List medicines")
        print("3. Search medicines by name")
        print("4. Expiring soon")
        user_input = input_fn("Choose an option:").strip()

        if user_input == "0":
            print("Goodbye, stopping the program")
            return
        elif user_input == "1":
            add_batch_flow(inventory, today, input_fn)
        elif user_input == "2":
            list_flow(inventory, today)
        elif user_input == "3":
            search_flow(inventory, today, input_fn)
        elif user_input == "4":
            expiring_soon_flow(inventory, today, input_fn)
        else:
            print("Please enter a valid option.")
