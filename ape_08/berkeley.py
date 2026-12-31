"""Berkeley con cinco nodos lógicos en una sola PC."""

from __future__ import annotations

import argparse
import threading
import time
from comunes import HOST, NODOS, ahora_ms, puerto, registrar, servidor_tcp, enviar_tcp


VIRTUAL_OFFSETS = {1: 0, 2: 120_000, 3: -180_000, 4: 300_000, 5: -60_000}


def reloj_virtual(nodo: int) -> int:
    return ahora_ms() + VIRTUAL_OFFSETS[nodo]


def servidor_esclavo(nodo_numero: int, detener: threading.Event) -> None:
    def manejar(solicitud: dict) -> dict:
        if solicitud["tipo"] == "berkeley_solicitud":
            respuesta = {
                "tipo": "berkeley_respuesta",
                "nodo": nodo_numero,
                "logical_ip": NODOS[nodo_numero].logical_ip,
                "clock_ms": reloj_virtual(nodo_numero),
            }
            registrar("berkeley.log", f"[Nodo {nodo_numero}] Respuesta {respuesta}")
            return respuesta
        if solicitud["tipo"] == "berkeley_ajuste":
            VIRTUAL_OFFSETS[nodo_numero] += solicitud["offset_ms"]
            registrar(
                "berkeley.log",
                f"[Nodo {nodo_numero}] Ajuste {solicitud['offset_ms']}ms",
            )
            return {"tipo": "berkeley_ack", "nodo": nodo_numero}
        raise ValueError("Solicitud desconocida")

    servidor_tcp(puerto(nodo_numero, 52010), manejar, detener)


def coordinador() -> None:
    relojes = {1: reloj_virtual(1)}
    for nodo in range(2, 6):
        respuesta = enviar_tcp(
            (HOST, puerto(nodo, 52010)),
            {"tipo": "berkeley_solicitud", "coordinador": 1},
        )
        relojes[nodo] = respuesta["clock_ms"]
    promedio = sum(relojes.values()) / len(relojes)
    offsets = {nodo: round(promedio - reloj) for nodo, reloj in relojes.items()}
    registrar("berkeley.log", f"[Coordinador] Relojes={relojes} promedio={promedio:.2f}")
    for nodo, offset in offsets.items():
        if nodo == 1:
            VIRTUAL_OFFSETS[1] += offset
        else:
            enviar_tcp(
                (HOST, puerto(nodo, 52010)),
                {"tipo": "berkeley_ajuste", "offset_ms": offset},
            )
        registrar("berkeley.log", f"[Coordinador] Nodo {nodo} offset={offset}ms")


def todo() -> None:
    detener = threading.Event()
    hilos = [
        threading.Thread(target=servidor_esclavo, args=(nodo, detener), daemon=True)
        for nodo in range(2, 6)
    ]
    for hilo in hilos:
        hilo.start()
    time.sleep(0.3)
    coordinador()
    detener.set()
    for hilo in hilos:
        hilo.join(timeout=1)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--modo", choices=("todo", "coordinador", "esclavo"), default="todo")
    parser.add_argument("--nodo", type=int, choices=(2, 3, 4, 5), default=2)
    args = parser.parse_args()
    if args.modo == "todo":
        todo()
    elif args.modo == "coordinador":
        coordinador()
    else:
        servidor_esclavo(args.nodo, threading.Event())


if __name__ == "__main__":
    main()
