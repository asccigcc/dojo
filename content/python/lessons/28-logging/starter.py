def reconcile(payments):
    total = 0
    for payment in payments:
        if payment["cents"] < 0:
            print("skipping negative payment", payment["id"])
            continue
        total += payment["cents"]
    print("reconciled", len(payments), "payments")
    return total
