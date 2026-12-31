"""Vectores de tiempo con escenario diseñado para concurrencia."""

from __future__ import annotations

import socket
import threading
import time
from comunes import HOST, NODOS, json_bytes, json_cargar, puerto, registrar


VECTOR = [0, 0, 0, 0, 0]
LOCK = threading.Lock()
DETENER = threading.Event()


def recibir(nodo_numero: int) -> None:
    nodo = NODOS[nodo_numero]
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((HOST, puerto(nodo.numero, 54010)))
        sock.settimeout(0.25)
        while not DETENER.is_set():
            try:
                datos, _ = sock.recvfrom(65535)
            except socket.timeout:
                continue
            mensaje = json_cargar(datos)
            with LOCK:
                for indice in range(5):
                    VECTOR[indice] = max(VECTOR[indice], mensaje["vector"][indice])
                VECTOR[nodo_numero - 1] += 1
                nuevo = list(VECTOR)
            registrar(
                "vectores.log",
                f"[Nodo {nodo_numero}] Recibe de Nodo {mensaje['from']} "
                f"vector={mensaje['vector']} -> nuevo={nuevo}",
            )


def enviar(origen: int, destino: int, texto: str, vector: list[int] | None = None) -> None:
    if vector is None:
        with LOCK:
            VECTOR[origen - 1] += 1
            vector = list(VECTOR)
    mensaje = {
        "tipo": "vector",
        "from": origen,
        "from_ip": NODOS[origen].logical_ip,
        "to": destino,
        "vector": vector,
        "text": texto,
    }
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.sendto(json_bytes(mensaje), (HOST, puerto(destino, 54010)))
    registrar("vectores.log", f"[Nodo {origen}] Envía vector={vector} a Nodo {destino}")


def main() -> None:
    hilo3 = threading.Thread(target=recibir, args=(3,), daemon=True)
    hilo3.start()
    time.sleep(0.3)
    enviar(2, 3, "N2 -> N3", [0, 1, 0, 0, 0])
    time.sleep(0.01)
    enviar(1, 3, "N1 -> N3 mientras N2 viaja", [1, 0, 0, 0, 0])
    time.sleep(0.5)
    DETENER.set()
    hilo3.join(timeout=1)
    registrar(
        "vectores.log",
        "[ANÁLISIS] V2=[0,1,0,0,0] y V1=[1,0,0,0,0] son concurrentes.",
    )


if __name__ == "__main__":
    main()
