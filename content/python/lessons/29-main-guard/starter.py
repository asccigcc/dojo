import sys


def main(argv):
    names = argv[1:] or ["world"]
    return [f"hello {name}" for name in names]


for line in main(sys.argv):
    print(line)
