import json
import logging

logger = logging.getLogger(__name__)


def load_settings(text):
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        logger.warning("ignoring invalid settings: %r", text[:40])
        return {}
