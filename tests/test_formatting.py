from utilities import batch_generator

from pharmatrack.formatting import format_expiry, format_row, format_stock
from pharmatrack.inventory import Inventory
from pharmatrack.parsing import parse_expiry


def test_expiry_formatting_pads_single_digit_months():
    assert format_expiry(parse_expiry("02/2028")) == "02/2028"


def test_expiry_formatting_no_padding_required():
    assert format_expiry(parse_expiry("12/2028")) == "12/2028"


def test_batch_formatting():
    A = batch_generator("Zerodol P", "12DB4", parse_expiry("12/2027"), 45, "500 MG")
    assert format_row(A) == "| zerodol p | 500 mg | 12db4 | 12/2027 | 45 |"


def test_stock_formatting():
    A = batch_generator("Zerodol P", "12DB4", parse_expiry("12/2027"), 45, "500 MG")
    B = batch_generator("Dolokind", "456FK", parse_expiry("12/2026"), 4, "5 MG")
    C = batch_generator("Moxikind CV", "45TFG6", parse_expiry("2/2028"), 69, "625 MG")

    batches = [A, B, C]

    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| zerodol p | 500 mg | 12db4 | 12/2027 | 45 |",
            "| dolokind | 5 mg | 456fk | 12/2026 | 4 |",
            "| moxikind cv | 625 mg | 45tfg6 | 02/2028 | 69 |",
        ]
    )

    assert format_stock(batches) == expected


def test_stock_formatting_with_sooner_first_sort():
    A = batch_generator("Zerodol P", "12DB4", parse_expiry("12/2027"), 45, "500 MG")
    B = batch_generator("Dolokind", "456FK", parse_expiry("12/2026"), 4, "5 MG")
    C = batch_generator("Moxikind CV", "45TFG6", parse_expiry("2/2028"), 69, "625 MG")
    inventory = Inventory()
    inventory.add_batch(A)
    inventory.add_batch(B)
    inventory.add_batch(C)

    batches = inventory.list_batches()
    expected = "\n".join(
        [
            "| Name | Strength | Batch Number | Expiry | Quantity |",
            "| dolokind | 5 mg | 456fk | 12/2026 | 4 |",
            "| zerodol p | 500 mg | 12db4 | 12/2027 | 45 |",
            "| moxikind cv | 625 mg | 45tfg6 | 02/2028 | 69 |",
        ]
    )

    assert format_stock(batches) == expected


def test_format_empty_string():
    assert format_stock([]) == "| Name | Strength | Batch Number | Expiry | Quantity |"
