from dataclasses import dataclass


@dataclass
class Prescription:
    rx_id: str
    drug: str
    refills: int = 0
