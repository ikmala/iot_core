from threading import Thread
import time
import uvicorn

from core.state import init_state, get_state_snapshot
from core.collector_rs485 import start_polling
from outputs.mqtt_publisher import init_mqtt, publish
from core.logger import logger
from api.hmi import app

NODE_IDS = range(1, 13)


def mqtt_loop():
    while True:
        publish(get_state_snapshot())
        time.sleep(5)


def start_iot():
    init_state(NODE_IDS)

    Thread(target=start_polling, daemon=True).start()

    # 🔥 MQTT
    init_mqtt()
    Thread(target=mqtt_loop, daemon=True).start()

    logger.info("🧠 IoT CORE RUNNING + MQTT")


if __name__ == "__main__":
    start_iot()
    uvicorn.run(app, host="0.0.0.0", port=8000)
