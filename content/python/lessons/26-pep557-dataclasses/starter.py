class Prescription:
    def __init__(self, rx_id, drug, refills=0):
        self.rx_id = rx_id
        self.drug = drug
        self.refills = refills

    def __repr__(self):
        return f"Prescription(rx_id={self.rx_id!r}, drug={self.drug!r}, refills={self.refills!r})"

    def __eq__(self, other):
        if not isinstance(other, Prescription):
            return NotImplemented
        return (self.rx_id, self.drug, self.refills) == (other.rx_id, other.drug, other.refills)
