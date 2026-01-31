import json
import time
import paho.mqtt.client as mqtt
from core.logger import logger

MQTT_BROKER = "72.62.120.189"
MQTT_PORT = 1883
MQTT_USER = "iot_device"
MQTT_PASS = "proj3kl3l3"
MQTT_PREFIX = "iot/kolam"

_client = None
_connected = False

_last_sent = {}  # cache per node


def _on_connect(client, userdata, flags, rc):
    global _connected
    if rc == 0:
        _connected = True
        logger.info("✅ MQTT connected")
    else:
        logger.error(f"❌ MQTT connect failed rc={rc}")


def init_mqtt():
    global _client
    try:
        _client = mqtt.Client(client_id="pi4_iot_core")
        _client.username_pw_set(MQTT_USER, MQTT_PASS)
        _client.on_connect = _on_connect
        _client.connect(MQTT_BROKER, MQTT_PORT, 60)
        _client.loop_start()
    except Exception as e:
        logger.error(f"❌ MQTT init error: {e}")
        _client = None


def _is_changed(node_id, ph, temp):
    last = _last_sent.get(node_id)
    if last is None:
        return True

    return last["ph"] != ph or last["temp"] != temp


def publish(state):
    if not _client or not _connected:
        return

    try:
        ts = time.time()

        for node_id, data in state["kolam"].items():
            if data["ph"] is None:
                continue

            ph = round(data["ph"], 2)
            temp = round(data["temp"], 2)

            if not _is_changed(node_id, ph, temp):
                continue  # 🚫 tidak berubah

            payload = {
                "node_id": node_id,
                "ph": ph,
                "temp": temp,
                "timestamp": ts
            }

            topic = f"{MQTT_PREFIX}/{node_id}"
            _client.publish(topic, json.dumps(payload), qos=0, retain=False)

            _last_sent[node_id] = {
                "ph": ph,
                "temp": temp
            }

            logger.info(f"📤 MQTT update Node {node_id}")

    except Exception as e:
        logger.error(f"❌ MQTT publish error: {e}")
