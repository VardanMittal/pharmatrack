from pharmatrack.inventory import Inventory
from pharmatrack.cli import list_flow, search_flow
from datetime import date
from utilities import batch_generator


def test_batch_ordering(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    today = date(2026, 12, 4)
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
    today = date(2026, 12, 4)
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
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolo | 500mg | a | 12/2027 | 45 |",
        ]
    )
    out = capsys.readouterr().out
    assert expected in out


def test_medicine_not_found(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["perinorm"])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    out = capsys.readouterr().out

    assert "No medicine found" in out
    assert "| Name | Strength | Batch Number | Expiry | Quantity |" not in out


def test_empty_unstripped_inputs(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["", "DoLo"])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolo | 500mg | a | 12/2027 | 45 |",
        ]
    )

    out = capsys.readouterr().out
    assert "Please type something." in out
    assert expected in out


def test_messy_query(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter([" dolo  "])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolo | 500mg | a | 12/2027 | 45 |",
        ]
    )
    out = capsys.readouterr().out
    assert expected in out


def test_initial_letter_query(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["zer"])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| zerodol p | 500mg | b | 12/2026 | 56 |",
        ]
    )
    out = capsys.readouterr().out
    assert expected in out


def test_two_medicines_different_batch_and_expiry(capsys):
    A = batch_generator("Dolo", "B576hg", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Dolo", "A37Bgh", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["dolo"])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolo | 500mg | a37bgh | 12/2026 | 56 |",
            "| dolo | 500mg | b576hg | 12/2027 | 45 |",
        ]
    )
    out = capsys.readouterr().out
    assert expected in out


def test_internal_spaces(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["zerodol  p"])
    today = date(2026, 12, 4)

    fake_read = lambda prompt: next(val)

    search_flow(inventory, today, fake_read)

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| zerodol p | 500mg | b | 12/2026 | 56 |",
        ]
    )
    out = capsys.readouterr().out
    assert expected in out
