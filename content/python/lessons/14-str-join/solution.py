def csv_line(values):
    return ",".join(str(value) for value in values)


def report(rows):
    return "".join(f"{name}: {total}\n" for name, total in rows)
