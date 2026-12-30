def read_lines(path):
    f = open(path)
    lines = f.read().splitlines()
    f.close()
    return lines


def append_line(path, line):
    f = open(path, "a")
    f.write(line + "\n")
    f.close()
