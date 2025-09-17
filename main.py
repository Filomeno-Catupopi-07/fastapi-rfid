from fastapi import FastAPI
import paho.mqtt.client as mqtt
import json

app = FastAPI()
db = []

# MQTT Config
MQTT_BROKER = "broker.hivemq.com"
MQTT_TOPIC = "acesso/registro"

# Função chamada quando uma mensagem MQTT chega
def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    db.append(data)  # salva no "banco" temporário
    print("Novo acesso:", data)

# Configura cliente MQTT
mqtt_client = mqtt.Client()
mqtt_client.on_message = on_message
mqtt_client.connect(MQTT_BROKER, 1883, 60)
mqtt_client.subscribe(MQTT_TOPIC)
mqtt_client.loop_start()

# Endpoint FastAPI
@app.get("/api/acessos")
def listar_acessos():
    return db
