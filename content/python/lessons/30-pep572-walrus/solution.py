import re


def member_ids(lines):
    return [int(match.group(1)) for line in lines if (match := re.search(r"m(\d+)", line))]


def read_chunks(chunks):
    pending = list(chunks)
    result = []
    while pending and (chunk := pending.pop(0)):
        result.append(chunk.upper())
    return result
