from utilities import batch_generator
from datetime import date
from pharmatrack.inventory import Inventory
from pharmatrack.cli import run_menu

def test_exit_directly(capsys):
    val = iter(["0"])

    fake_read = lambda prompt:next(val)

    inventory = Inventory()

    today_fn = lambda : date(2026,12,6)

    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    assert "Goodbye, stopping the program" in out


def test_unknown_choice_then_exit(capsys):
    val = iter(["69","0"])
    
    fake_read = lambda prompt:next(val)

    inventory = Inventory()

    today_fn = lambda : date(2026,12,6)

    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    assert "Please enter a valid option" in out
    assert "Goodbye, stopping the program" in out

def test_adding_a_batch_through_menu(capsys):
    val = iter(["1","Dolo", "500mg", "a", "12/2027", "45","2", "0"])

    menu_cnt = 0
    def fake_read(prompt):
        nonlocal menu_cnt

        if prompt == "Choose an option:":
            menu_cnt += 1

        return next(val)

    inventory = Inventory()

    today_fn = lambda : date(2026,12,6)
    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    expected = "\n".join(
            [
                "| Name | Strength | Batch Number | Expiry | Quantity |",
                "| dolo | 500mg | a | 12/2027 | 45 |",
            ]
        )
    
    
    assert expected in out
    assert menu_cnt == 3
    assert "added" in out
    assert "Goodbye, stopping the program" in out

def test_choice_with_white_spaces(capsys):
    val = iter(["  0 "])

    fake_read = lambda prompt:next(val)

    inventory = Inventory()

    today_fn = lambda : date(2026,12,6)

    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    assert "Goodbye, stopping the program" in out

def test_search_in_the_flow(capsys):
    A = batch_generator("Dolo", "A", date(2027, 12, 19), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["3","dolo", "0"])
    today_fn = lambda : date(2026,12,6)

    fake_read = lambda prompt: next(val)

    run_menu(inventory, today_fn, fake_read)

    expected = "\n".join(
            [
                "| Name | Strength | Batch Number | Expiry | Quantity |",
                "| dolo | 500mg | a | 12/2027 | 45 |",
            ]
        )
    out = capsys.readouterr().out

    assert expected in out
    assert "Goodbye, stopping the program" in out

def test_expiry_flow_option(capsys):
    A = batch_generator("Dolo", "A", date(2026, 12, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")
    inventory = Inventory()

    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["4","45","0"])
    today_fn = lambda : date(2026,12,6)
    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| zerodol p | 500mg | b | 12/2026 | 56 |",
            "| dolo | 500mg | a | 12/2026 | 45 |",
        ]
    )

    fake_read = lambda prompt:next(val)
    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    
    assert expected in out
    assert "Goodbye, stopping the program" in out


def test_non_num_empty_inputs(capsys):
    val = iter(["abc","", "0"])
    err_cnt = 0
    fake_read = lambda prompt:next(val)

    inventory = Inventory()

    today_fn = lambda : date(2026,12,6)

    run_menu(inventory,today_fn,fake_read)
    out = capsys.readouterr().out
    assert out.count("Please enter a valid option.") == 2
    assert "Goodbye, stopping the program" in out

def test_changing_dates_with_expiry(capsys):
    A = batch_generator("Dolo", "A", date(2026, 12, 30), 45, "500mg")
    B = batch_generator("Zerodol P", "B", date(2026, 12, 18), 56, "500mg")

    inventory = Inventory()
    inventory.add_batch(A)
    inventory.add_batch(B)

    val = iter(["4", "12", "4", "12", "0"])

    dates = iter([
        date(2026, 12, 5),
        date(2026, 12, 6),
        date(2026, 12, 6)
    ])

    today_fn = lambda: next(dates)
    fake_read = lambda prompt: next(val)

    run_menu(inventory, today_fn, fake_read)

    out = capsys.readouterr().out

    assert "No medicine expires in the next 12 days" in out
    assert "| zerodol p | 500mg | b | 12/2026 | 56 |" in out
    assert "Goodbye, stopping the program" in out