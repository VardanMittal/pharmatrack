from pharmatrack.inputs import ask_text, ask_expiry, ask_quantity, ask_yes_no
from pharmatrack.models import Batch, Medicine
from pharmatrack.inventory import Inventory
from pharmatrack.formatting import format_stock
from datetime import date


def add_batch_flow(inventory: Inventory, today:date, input_fn=input):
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


def list_flow(inventory:Inventory, today:date):
    batches = inventory.list_batches()
    if batches == []:
        print("No stock till now, please add some batches first.")
        return
    print(format_stock(batches))

def search_flow(inventory:Inventory, today:date, input_fn = input):
    name = ask_text("Enter the name of the medicine ", input_fn)
    idx = inventory.find_by_name(name)
    if idx == -1:
        print(f"No batch with {name} found")
        return
    batches = [inventory.list_batches()[idx]]
    print(format_stock(batches))
