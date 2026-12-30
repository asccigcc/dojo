def schedule_visit(patient, day, *, urgent=False, notify=True):
    kind = "urgent" if urgent else "routine"
    channel = "sms" if notify else "none"
    return f"{patient} day {day}: {kind}, notify by {channel}"
