import time
import serial
from core.logger import logger
from core.state import update_kolam
from core.alarm import ph_status, temp_status
from core.config import SERIAL_PORT, BAUDRATE

RECONNECT_DELAY = 3  # detik
READ_DELAY = 0.01    # kecil tapi penting


def parse_and_update(line: str):
    try:
        parts = [p.strip() for p in line.split(",")]

        if len(parts) != 5:
            logger.warning(f"[DROP] Kolom !=5 → {parts}")
            return

        node_id = int(parts[0])

        if node_id < 1 or node_id > 12:
            logger.warning(f"[SKIP] Node {node_id} di luar range (1–12)")
            return

        temp = float(parts[1])
        ph = float(parts[3])

        update_kolam(
            node_id=node_id,
            ph=ph,
            temp=temp,
            ph_status=ph_status(ph),
            temp_status=temp_status(temp)
        )

        logger.info(
            f"[Node {node_id}] pH={ph:.2f} Temp={temp:.2f}"
        )

    except Exception as e:
        logger.warning(f"[PARSE ERROR] {repr(line)} ({e})")



def start_polling():
    buffer = ""

    while True:
        ser = None
        try:
            logger.info("🔌 Mencoba konek RS485...")

            ser = serial.Serial(
                port=SERIAL_PORT,
                baudrate=BAUDRATE,
                timeout=0  # NON-BLOCKING
            )

            logger.info("✅ RS485 CSV reader aktif")

            while True:
                raw = ser.read(128)
                if not raw:
                    time.sleep(READ_DELAY)
                    continue

                try:
                    chunk = raw.decode("utf-8", errors="ignore")
                except Exception:
                    continue

                buffer += chunk

                while "\n" in buffer:
                    line, buffer = buffer.split("\n", 1)
                    line = line.strip()

                    if not line:
                        continue

                    # 🔍 DEBUG kalau perlu
                    # logger.info(f"[RAW] {repr(line)}")

                    parse_and_update(line)

        except serial.SerialException as e:
            logger.error(f"❌ RS485 disconnect: {e}")

        except Exception as e:
            logger.error(f"❌ RS485 error: {e}")

        finally:
            if ser:
                try:
                    ser.close()
                except Exception:
                    pass

            buffer = ""
            logger.info(f"⏳ Retry RS485 dalam {RECONNECT_DELAY}s...")
            time.sleep(RECONNECT_DELAY)
