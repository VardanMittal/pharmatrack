from pharmatrack.inputs import ask_text, ask_expiry, ask_quantity, ask_yes_no
from pharmatrack.models import Batch, Medicine
from pharmatrack.inventory import Inventory
from pharmatrack.expiry import days_to_expiry


def add_batch_flow(inventory: Inventory, today, input_fn=input):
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
