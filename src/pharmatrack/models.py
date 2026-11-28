from dataclasses import dataclass
from datetime import date


@dataclass
class Medicine:
    name: str
    strength: str

    def __post_init__(self):
        self.name = " ".join(self.name.split()).lower()
        self.strength = " ".join(self.strength.split()).lower()


@dataclass
class Batch:
    medicine: Medicine
    batch_number: str
    expiry_date: date
    quantity: int

    def __post_init__(self):
        self.batch_number = "".join(self.batch_number.split()).lower()
