from pharmatrack.inventory import Inventory
from pharmatrack.models import Batch, Medicine
from pharmatrack.cli import list_flow, search_flow
from datetime import date


def batch_generator(name, batch_num, expiry, quantity, strength) -> Batch:
    med = Medicine(name, strength)
    return Batch(med, batch_num, expiry, quantity)


def test_batch_ordering(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    today = date(2026,12,4)
    expected = "\n".join(
            [
                "| Name | Strength | Batch Number | Expiry | Quantity |",
                "| zerodol p | 500mg | b | 12/2026 | 56 |",
                "| dolo | 500mg | a | 12/2027 | 45 |",
            ]
        )
    list_flow(inventory, today)
    out = capsys.readouterr().out

    assert expected in out


def test_empty_inventory(capsys):
    inventory = Inventory()
    today = date(2026,12,4)
    list_flow(inventory, today)
    out = capsys.readouterr().out
    assert "No stock" in out

# Search flow tests for the applications

def test_medicine_found(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["dolo"])
    today=date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory,today, fake_read)

    expected = "\n".join(
                [
                    "| Name | Strength | Batch Number | Expiry | Quantity |",
                    "| dolo | 500mg | a | 12/2027 | 45 |",
                ]
            )
    out = capsys.readouterr().out
    assert expected in out
