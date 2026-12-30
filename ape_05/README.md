# Ape05 — MQTT y sensores IoT

Práctica de publicación MQTT. Mosquitto funciona como broker y
`simulador_sensores.py` publica datos GPS, temperatura y combustible de tres
vehículos.

## Requisitos

- Docker Desktop
- Python 3.8 o posterior
- Paquete `paho-mqtt`

## Ejecutar

Iniciar Mosquitto:

```powershell
cd .\ape_05
docker compose up -d
```

Instalar el cliente MQTT:

```powershell
py -m pip install paho-mqtt
```

Ejecutar el simulador:

```powershell
py simulador_sensores.py
```

El simulador publica cada 5 segundos en:

```text
flota/VH-001/gps
flota/VH-001/temperatura
flota/VH-001/combustible
```

La misma estructura se usa para `VH-002` y `VH-003`.

## Comprobación

1. Confirmar que Docker muestra `mosquitto_broker` activo.
2. Ejecutar el simulador.
3. Ver mensajes como `[fecha] Datos publicados para VH-001`.
4. Suscribirse al broker con un cliente MQTT y comprobar que llegan mensajes.

Ejemplo de suscripción:

```powershell
docker exec mosquitto_broker mosquitto_sub -t "flota/#" -v
```

Detener:

```powershell
Ctrl+C
docker compose down
```
