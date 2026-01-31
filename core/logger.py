import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("/home/pi4/iot_core/iot_core.log"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("iot_core")
