import logging

logger = logging.getLogger(__name__)


def reconcile(payments):
    total = 0
    for payment in payments:
        if payment["cents"] < 0:
            logger.warning("skipping negative payment %s", payment["id"])
            continue
        total += payment["cents"]
    logger.info("reconciled %d payments", len(payments))
    return total
