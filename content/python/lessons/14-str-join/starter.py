def csv_line(values):
    line = ""
    for index, value in enumerate(values):
        if index > 0:
            line += ","
        line += str(value)
    return line


def report(rows):
    text = ""
    for name, total in rows:
        text += f"{name}: {total}\n"
    return text
