from datetime import date

from pharmatrack.models import Batch


def format_expiry(expiry: date) -> str:
    month = expiry.month
    year = expiry.year
    return f"{month:02d}/{year}"


def format_row(batch: Batch) -> str:
    name = batch.medicine.name
    strength = batch.medicine.strength
    expiry = batch.expiry_date
    bno = batch.batch_number
    qantity = batch.quantity

    return f"| {name} | {strength} | {bno} | {format_expiry(expiry)} | {qantity} |"


def format_stock(batches: list[Batch]) -> str:
    header = "| Name | Strength | Batch Number | Expiry | Quantity |"
    rows = []
    if len(batches) != 0:
        for batch in batches:
            rows.append(format_row(batch))
        return "\n".join([header, *rows])
    return header
