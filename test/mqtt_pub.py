import json
import random
import time
from datetime import datetime
import paho.mqtt.publish as publish

BROKER = "localhost"
PORT = 1883
TOPIC = "xvdata/inode2/json"

while True:
    payload = {
        "ts": int(time.time()),
        "name": "prop_modbus1_1",
        "value": round(random.uniform(0.01, 1.0), 3),
    }

    print(f"📡 Sending {json.dumps(payload)}")

    publish.single(TOPIC, payload=json.dumps(payload), hostname=BROKER, port=PORT)

    time.sleep(5)
