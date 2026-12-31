"""Lamport con cinco nodos lógicos y mensajes UDP."""

from __future__ import annotations

import socket
import threading
import time
from comunes import HOST, NODOS, json_bytes, json_cargar, puerto, registrar


LOCK = threading.Lock()
CONTADORES = {nodo: 0 for nodo in range(1, 6)}
DETENER = threading.Event()


def recibir(nodo_numero: int) -> None:
    nodo = NODOS[nodo_numero]
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((HOST, puerto(nodo.numero, 53010)))
        sock.settimeout(0.25)
        while not DETENER.is_set():
            try:
                datos, _ = sock.recvfrom(65535)
            except socket.timeout:
                continue
            mensaje = json_cargar(datos)
            with LOCK:
                CONTADORES[nodo_numero] = max(
                    CONTADORES[nodo_numero], mensaje["lamport"]
                ) + 1
                nuevo = CONTADORES[nodo_numero]
            registrar(
                "lamport.log",
                f"[Nodo {nodo_numero}] Recibe L={mensaje['lamport']} "
                f"de Nodo {mensaje['from']} -> nuevo L={nuevo} texto={mensaje['text']}",
            )


def enviar(origen: int, destino: int, texto: str) -> None:
    with LOCK:
        CONTADORES[origen] += 1
        marca = CONTADORES[origen]
    mensaje = {
        "tipo": "lamport",
        "from": origen,
        "from_ip": NODOS[origen].logical_ip,
        "to": destino,
        "lamport": marca,
        "text": texto,
    }
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.sendto(json_bytes(mensaje), (HOST, puerto(destino, 53010)))
    registrar(
        "lamport.log",
        f"[Nodo {origen}] Envía L={marca} a Nodo {destino} texto={texto}",
    )


def main() -> None:
    hilos = [
        threading.Thread(target=recibir, args=(nodo,), daemon=True)
        for nodo in range(1, 6)
    ]
    for hilo in hilos:
        hilo.start()
    time.sleep(0.3)
    destinos = {1: [2, 3, 4], 2: [3, 4, 5], 3: [4, 5, 1], 4: [5, 1, 2], 5: [1, 2, 3]}
    for origen in range(1, 6):
        for numero, destino in enumerate(destinos[origen], 1):
            enviar(origen, destino, f"N{origen}-M{numero}")
            time.sleep(0.05)
    time.sleep(0.5)
    DETENER.set()
    for hilo in hilos:
        hilo.join(timeout=1)


if __name__ == "__main__":
    main()
