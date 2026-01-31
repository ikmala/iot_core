SERIAL_PORT = "/dev/ttyUSB0"
BAUDRATE = 115200

NODE_IDS = range(1, 13)

POLL_DELAY_NODE = 0.3
POLL_DELAY_CYCLE = 2

PH_LIMIT = {
    "warn_low": 6.8,
    "warn_high": 8.0,
    "alarm_low": 6.5,
    "alarm_high": 8.5,
}

TEMP_LIMIT = {
    "warn_low": 26,
    "warn_high": 30,
    "alarm_low": 24,
    "alarm_high": 32,
}
