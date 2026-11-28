from pharmatrack.models import Batch, Medicine


def batch_generator(name, batch_num, expiry, quantity, strength) -> Batch:
    med = Medicine(name, strength)
    return Batch(med, batch_num, expiry, quantity)
