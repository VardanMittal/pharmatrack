from pharmatrack.inventory import Inventory
from datetime import date
from utilities import batch_generator
from pharmatrack.cli import expiring_soon_flow

def test_two_batches_expiring(capsys):
    A = batch_generator("Dolo", "A", date(2026, 12, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["45"])
    today = date(2026, 12, 5)
    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| zerodol p | 500mg | b | 12/2026 | 56 |",
            "| dolo | 500mg | a | 12/2026 | 45 |",
        ]
    )

    fake_read = lambda prompt: next(val)

    expiring_soon_flow(inventory, today, fake_read)
    out = capsys.readouterr().out

    assert expected in out

def test_nothing_expiring(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2027, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["45"])
    today = date(2026, 12, 5)
    
    fake_read = lambda prompt: next(val)

    expiring_soon_flow(inventory, today, fake_read)
    out = capsys.readouterr().out

    assert "No medicine expires in the next 45 days" in out 
    assert "| Name | Strength | Batch Number | Expiry | Quantity |" not in out

def test_exactly_at_the_boundary(capsys):
    A = batch_generator("Dolo", "A", date(2026, 12, 25), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 26), 56, "500mg")

    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["20"])
    today = date(2026, 12, 5)
    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolo | 500mg | a | 12/2026 | 45 |",
        ]
    )
    expected2 = "| zerodol p | 500mg | b | 12/2026 | 56 |"

    fake_read = lambda prompt: next(val)

    expiring_soon_flow(inventory, today, fake_read)
    out = capsys.readouterr().out

    assert expected in out
    assert expected2 not in out

def test_expiring_today_and_expired_batch(capsys):
    A = batch_generator("Dolo", "A", date(2026, 11, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 5), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["45"])
    today = date(2026, 12, 5)

    fake_read = lambda prompt: next(val)

    expiring_soon_flow(inventory, today, fake_read)
    out = capsys.readouterr().out

    assert "No medicine expires in the next 45 days" in out 
    assert "| Name | Strength | Batch Number | Expiry | Quantity |" not in out


def test_invalid_input_then_valid_input(capsys):
    A = batch_generator("Dolo", "A", date(2026, 12, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2027, 12, 5), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["abcd","45"])
    today = date(2026, 12, 5)

    fake_read = lambda prompt: next(val)
    expected = "\n".join(
            [
                "| Name | Strength | Batch Number | Expiry | Quantity |",
                "| dolo | 500mg | a | 12/2026 | 45 |"
            ]
        )
    expiring_soon_flow(inventory, today, fake_read)
    out = capsys.readouterr().out

    assert "Please enter a valid number." in out
    assert expected in out 
    