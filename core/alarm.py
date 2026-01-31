from core.config_runtime import ph_limit, temp_limit


def ph_status(ph):
    if ph is None:
        return "UNKNOWN"

    if ph < ph_limit["alarm_low"] or ph > ph_limit["alarm_high"]:
        return "ALARM"

    if ph < ph_limit["warn_low"] or ph > ph_limit["warn_high"]:
        return "WARNING"

    return "NORMAL"


def temp_status(temp):
    if temp is None:
        return "UNKNOWN"

    if temp < temp_limit["alarm_low"] or temp > temp_limit["alarm_high"]:
        return "ALARM"

    if temp < temp_limit["warn_low"] or temp > temp_limit["warn_high"]:
        return "WARNING"

    return "NORMAL"
