# Shared warm-up data, loaded fresh before every warm-up rep (so mutating it is safe).
FILLS = [
    {"id": "rx1", "patient": "ana", "drug": "metformin", "day": 5, "cents": 1200},
    {"id": "rx2", "patient": "ben", "drug": "lisinopril", "day": 2, "cents": 800},
    {"id": "rx3", "patient": "ana", "drug": "atorvastatin", "day": 9, "cents": 1500},
    {"id": "rx4", "patient": "cy", "drug": "metformin", "day": 2, "cents": 1200},
    {"id": "rx5", "patient": "ben", "drug": "metformin", "day": 7, "cents": 1200},
]
WORDS = ["call", "sms", "call", "email", "call", "sms"]
NUMS = [5, 3, 8, 1, 9, 2]
TIMES = [90, 100, 105, 110, 400]
NURSES = ["ana", "ben", "cy"]
PERIODS = [(15, 20), (1, 10), (11, 12), (18, 25)]
SEQ = [3, 1, 4, 1, 5, 9, 2, 6, 5]
PLAN = {"m1": {"coverage": {"payer": "Aetna", "tier": 2}}}
LINES = ["100,m1,call", " 105 , m2 , sms ", "bad", "abc,m3,call", "90,m2,call", "120,m4,call,extra"]
MATRIX = [[1, 2, 3], [4, 5, 6]]
