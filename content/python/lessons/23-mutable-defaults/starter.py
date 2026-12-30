def add_tag(tag, tags=[]):
    tags.append(tag)
    return tags


def merge_settings(overrides, base={}):
    base.update(overrides)
    return base
