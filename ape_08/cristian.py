"""Cristian con cinco nodos lógicos en una sola PC."""

from __future__ import annotations

import argparse
import socket
import threading
from comunes import HOST, NODOS, ahora_ms, json_bytes, json_cargar, puerto, registrar


def servidor(detener: threading.Event) -> None:
    nodo = NODOS[1]
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.bind((HOST, puerto(nodo.numero, 51010)))
        sock.settimeout(0.25)
        while not detener.is_set():
            try:
                datos, direccion = sock.recvfrom(65535)
            except socket.timeout:
                continue
            solicitud = json_cargar(datos)
            respuesta = {
                "tipo": "cristian_respuesta",
                "nodo": 1,
                "logical_ip": nodo.logical_ip,
                "server_time_ms": ahora_ms(),
                "request_id": solicitud.get("request_id"),
            }
            sock.sendto(json_bytes(respuesta), direccion)
            registrar("cristian.log", f"[Nodo 1] Respuesta enviada {respuesta}")


def cliente(nodo_numero: int) -> None:
    nodo = NODOS[nodo_numero]
    t1 = ahora_ms()
    solicitud = {
        "tipo": "cristian_solicitud",
        "nodo": nodo_numero,
        "logical_ip": nodo.logical_ip,
        "request_id": f"c-{nodo_numero}-{t1}",
        "t1_ms": t1,
    }
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(2)
        sock.sendto(json_bytes(solicitud), (HOST, puerto(1, 51010)))
        datos, _ = sock.recvfrom(65535)
    t3 = ahora_ms()
    respuesta = json_cargar(datos)
    rtt = t3 - t1
    delay = rtt / 2
    adjusted = respuesta["server_time_ms"] + delay
    registrar(
        "cristian.log",
        f"[Nodo {nodo_numero}] t1={t1} t3={t3} RTT={rtt}ms "
        f"delay={delay:.2f}ms adjusted={adjusted:.2f}ms",
    )


def todo() -> None:
    detener = threading.Event()
    hilo = threading.Thread(target=servidor, args=(detener,), daemon=True)
    hilo.start()
    for nodo in range(2, 6):
        threading.Thread(target=cliente, args=(nodo,), daemon=True).start()
    threading.Event().wait(2)
    detener.set()
    hilo.join(timeout=1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modo", choices=("todo", "servidor", "cliente"), default="todo")
    parser.add_argument("--nodo", type=int, choices=(2, 3, 4, 5), default=2)
    args = parser.parse_args()
    if args.modo == "todo":
        todo()
    elif args.modo == "servidor":
        servidor(threading.Event())
    else:
        cliente(args.nodo)


if __name__ == "__main__":
    main()
