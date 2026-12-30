import json
import time
import random
import math
from datetime import datetime
import paho.mqtt.client as mqtt

# CONFIGURAR parámetros MQTT
BROKER = "localhost"
PUERTO = 1883
VEHICULOS = ["VH-001", "VH-002", "VH-003"]

def on_connect(cliente, datos_usuario, flags, codigo_respuesta, *args):
    fecha_actual = datetime.now().isoformat()
    # Si codigo_respuesta es un objeto ReasonCode (paho-mqtt v2), se convierte a int o str
    rc = getattr(codigo_respuesta, "value", codigo_respuesta)
    print(f"[{fecha_actual}] Conectado al broker MQTT (rc={rc})")

def simular_gps(id_vehiculo):
    base_lat = -2.1709
    base_lng = -79.9224
    latitud = base_lat + random.uniform(-0.01, 0.01)
    longitud = base_lng + random.uniform(-0.01, 0.01)
    velocidad = random.uniform(20, 80)
    return {
        "lat": round(latitud, 6),
        "lng": round(longitud, 6),
        "speed": round(velocidad, 1)
    }

def simular_temperatura(id_vehiculo):
    temperatura = random.uniform(-5, 8)
    return {
        "temperature": round(temperatura, 1),
        "unit": "celsius"
    }

def simular_combustible(id_vehiculo):
    combustible = random.uniform(10, 100)
    return {
        "fuel_level": round(combustible, 1),
        "unit": "percent"
    }

def principal():
    # Soporte compatible para paho-mqtt v1 y v2
    try:
        from paho.mqtt.enums import CallbackAPIVersion
        cliente = mqtt.Client(CallbackAPIVersion.VERSION2)
    except (ImportError, AttributeError):
        cliente = mqtt.Client()

    cliente.on_connect = on_connect

    try:
        cliente.connect(BROKER, PUERTO, 60)
    except Exception as e:
        print(f"Error conectando al broker MQTT en {BROKER}:{PUERTO} -> {e}")
        return

    cliente.loop_start()
    print("Iniciando simulador de sensores IoT...")

    try:
        while True:
            for vehiculo in VEHICULOS:
                timestamp = datetime.now().isoformat()

                # -------- GPS --------
                gps = simular_gps(vehiculo)
                datos_gps = {
                    "vehicle_id": vehiculo,
                    "timestamp": timestamp,
                    **gps
                }
                cliente.publish(f"flota/{vehiculo}/gps", json.dumps(datos_gps))

                # -------- Temperatura --------
                temp = simular_temperatura(vehiculo)
                datos_temp = {
                    "vehicle_id": vehiculo,
                    "timestamp": timestamp,
                    **temp
                }
                cliente.publish(f"flota/{vehiculo}/temperatura", json.dumps(datos_temp))

                # -------- Combustible --------
                fuel = simular_combustible(vehiculo)
                datos_fuel = {
                    "vehicle_id": vehiculo,
                    "timestamp": timestamp,
                    **fuel
                }
                cliente.publish(f"flota/{vehiculo}/combustible", json.dumps(datos_fuel))

                print(f"[{timestamp}] Datos publicados para {vehiculo}")

            time.sleep(5)

    except KeyboardInterrupt:
        print("\nDeteniendo simulador...")
        cliente.loop_stop()
        cliente.disconnect()
        print("Simulador detenido correctamente.")

if __name__ == "__main__":
    principal()
