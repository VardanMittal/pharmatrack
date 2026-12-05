from dataclasses import dataclass
from datetime import date


@dataclass
class Medicine:
    name: str
    strength: str

    def __post_init__(self):
        self.name = normalize_text(self.name)
        self.strength = normalize_text(self.strength)


@dataclass
class Batch:
    medicine: Medicine
    batch_number: str
    expiry_date: date
    quantity: int

    def __post_init__(self):
        self.batch_number = "".join(self.batch_number.split()).lower()


normalize_text = lambda text: " ".join(text.split()).lower()
