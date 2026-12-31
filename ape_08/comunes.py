"""Funciones comunes para la simulación APE 08."""

from __future__ import annotations

import json
import socket
import threading
import time
from dataclasses import dataclass
from pathlib import Path


HOST = "127.0.0.1"
BASE_PORT = 50010
LOGICAL_IPS = {
    1: "192.168.1.10",
    2: "192.168.1.11",
    3: "192.168.1.12",
    4: "192.168.1.13",
    5: "192.168.1.14",
}
BASE = Path(__file__).resolve().parent
LOGS = BASE / "logs"
CAPTURAS = BASE / "capturas"


@dataclass(frozen=True)
class Nodo:
    numero: int
    logical_ip: str
    port: int


NODOS = {
    numero: Nodo(numero, LOGICAL_IPS[numero], BASE_PORT + numero - 1)
    for numero in range(1, 6)
}


def puerto(nodo_numero: int, base: int) -> int:
    return base + nodo_numero - 1


def ahora_ms() -> int:
    return time.time_ns() // 1_000_000


def json_bytes(datos: dict) -> bytes:
    return json.dumps(datos, ensure_ascii=False, separators=(",", ":")).encode("utf-8")


def json_cargar(datos: bytes) -> dict:
    return json.loads(datos.decode("utf-8"))


def enviar_udp(destino: tuple[str, int], datos: dict, timeout: float = 2.0) -> dict:
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.settimeout(timeout)
        sock.sendto(json_bytes(datos), destino)
        respuesta, _ = sock.recvfrom(65535)
        return json_cargar(respuesta)


def enviar_tcp(destino: tuple[str, int], datos: dict, timeout: float = 3.0) -> dict:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        sock.connect(destino)
        sock.sendall(json_bytes(datos) + b"\n")
        buffer = b""
        while not buffer.endswith(b"\n"):
            bloque = sock.recv(4096)
            if not bloque:
                break
            buffer += bloque
        return json_cargar(buffer.strip())


def servidor_tcp(
    puerto: int,
    manejador,
    detener: threading.Event,
) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, puerto))
        servidor.listen()
        servidor.settimeout(0.25)
        while not detener.is_set():
            try:
                conexion, _ = servidor.accept()
            except socket.timeout:
                continue
            with conexion:
                buffer = b""
                while not buffer.endswith(b"\n"):
                    bloque = conexion.recv(4096)
                    if not bloque:
                        break
                    buffer += bloque
                if buffer:
                    respuesta = manejador(json_cargar(buffer.strip()))
                    conexion.sendall(json_bytes(respuesta) + b"\n")


def registrar(nombre: str, texto: str) -> None:
    LOGS.mkdir(parents=True, exist_ok=True)
    linea = f"{time.strftime('%Y-%m-%d %H:%M:%S')} {texto}\n"
    with (LOGS / nombre).open("a", encoding="utf-8") as archivo:
        archivo.write(linea)
    print(texto)
