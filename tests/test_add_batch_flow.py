from pharmatrack.cli import add_batch_flow
from pharmatrack.inventory import Inventory
from pharmatrack.models import Batch, Medicine
from pharmatrack.parsing import parse_expiry
from datetime import date


def script_helper(answer):
    it = iter(answer)
    return lambda prompt="": next(it)


def test_valid_entry_adds_batch_and_confirms(capsys):
    today = date(2026, 12, 3)
    inventory = Inventory()

    add_batch_flow(
        inventory, today, script_helper(["Dolo", "500mg", "01Rd5G", "12/2026", "90"])
    )

    out = capsys.readouterr().out

    assert inventory.list_batches()[0] == Batch(
        Medicine("Dolo", "500mg"), "01Rd5G", parse_expiry("12/2026"), 90
    )
    assert "added" in out


def test_past_expiry_declined_adds_nothing(capsys):
    today = date(2026, 12, 3)
    inventory = Inventory()

    add_batch_flow(
        inventory,
        today,
        script_helper(["Dolo", "500mg", "01Rd5G", "11/2026", "No", "90"]),
    )
    out = capsys.readouterr().out
    assert len(inventory.list_batches()) == 0
    assert "cancelled" in out


def test_past_expiry_confirmed_adds_batch(capsys):
    today = date(2026, 12, 3)
    inventory = Inventory()

    add_batch_flow(
        inventory,
        today,
        script_helper(["Dolo", "500mg", "01Rd5G", "11/2026", "yes", "90"]),
    )

    out = capsys.readouterr().out

    assert inventory.list_batches()[0] == Batch(
        Medicine("Dolo", "500mg"), "01Rd5G", parse_expiry("11/2026"), 90
    )
    assert "added" in out


def test_conflicting_expiry_shows_message_and_does_not_crash(capsys):
    today = date(2026, 12, 3)
    inventory = Inventory()

    add_batch_flow(
        inventory, today, script_helper(["Dolo", "500mg", "01Rd5G", "12/2026", "90"])
    )
    add_batch_flow(
        inventory, today, script_helper(["Dolo", "500mg", "01Rd5G", "12/2027", "90"])
    )

    out = capsys.readouterr().out
    assert inventory.list_batches()[0].expiry_date == parse_expiry("12/2026")
    assert "stored expiry" in out


def test_invalid_name_shows_message_and_ask_again(capsys):
    today = date(2026, 12, 3)
    inventory = Inventory()

    add_batch_flow(
        inventory,
        today,
        script_helper(["", "Dolo", "500mg", "01Rd5G", "12/2026", "90"]),
    )

    out = capsys.readouterr().out

    assert "Please type something" in out
    assert "added" in out
