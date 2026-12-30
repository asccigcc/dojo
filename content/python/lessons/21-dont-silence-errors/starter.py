import json


def load_settings(text):
    try:
        return json.loads(text)
    except Exception:
        pass
    return {}
