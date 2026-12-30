import sys


def main(argv):
    names = argv[1:] or ["world"]
    return [f"hello {name}" for name in names]


if __name__ == "__main__":
    for line in main(sys.argv):
        print(line)
