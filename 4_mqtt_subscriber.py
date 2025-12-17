import paho.mqtt.client as mqtt
import csv
from datetime import datetime
import os

broker = "smartflood.cloud.shiftr.io"
port = 1883
username = "smartflood"
password = "9nRgpJWaKbr8EULi"

DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "mqtt_data.csv")

# Create folder & file if not exists
os.makedirs(DATA_DIR, exist_ok=True)
file_exists = os.path.isfile(FILE_PATH)

def on_connect(client, userdata, flags, reasonCode, properties):
    print("Connecté avec le code :", reasonCode)
    client.subscribe("salle/#")

def on_message(client, userdata, msg):
    timestamp = datetime.utcnow().isoformat()
    value = msg.payload.decode()

    print(f"{timestamp} | {msg.topic} → {value}")

    with open(FILE_PATH, mode="a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(["timestamp", "topic", "value"])

        writer.writerow([timestamp, msg.topic, value])

client = mqtt.Client(
    client_id="PC_Subscriber",
    callback_api_version=mqtt.CallbackAPIVersion.VERSION2
)
client.username_pw_set(username, password)
client.on_connect = on_connect
client.on_message = on_message

client.connect(broker, port)
client.loop_forever()
