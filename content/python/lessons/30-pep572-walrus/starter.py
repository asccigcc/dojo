import re


def member_ids(lines):
    ids = []
    for line in lines:
        match = re.search(r"m(\d+)", line)
        if match:
            ids.append(int(match.group(1)))
    return ids


def read_chunks(chunks):
    pending = list(chunks)
    result = []
    chunk = pending.pop(0) if pending else None
    while chunk:
        result.append(chunk.upper())
        chunk = pending.pop(0) if pending else None
    return result
