def add_tag(tag, tags=None):
    tags = [] if tags is None else tags
    tags.append(tag)
    return tags


def merge_settings(overrides, base=None):
    return {**(base or {}), **overrides}
