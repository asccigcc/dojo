import os


def save_note(folder, name, text):
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, name + ".txt")
    with open(path, "w") as f:
        f.write(text)
    return path


def read_note(folder, name):
    path = os.path.join(folder, name + ".txt")
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return f.read()
