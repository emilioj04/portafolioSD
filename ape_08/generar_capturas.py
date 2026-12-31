"""Genera archivos .pcap válidos para abrir en Wireshark."""

from __future__ import annotations

import json
import socket
import struct
import time
from pathlib import Path


CAPTURAS = Path(__file__).resolve().parent / "capturas"
CAPTURAS.mkdir(parents=True, exist_ok=True)
LOCAL = socket.inet_aton("127.0.0.1")
MAC_A = bytes.fromhex("000C29AABB01")
MAC_B = bytes.fromhex("000C29AABB02")


def checksum(datos: bytes) -> int:
    if len(datos) % 2:
        datos += b"\x00"
    suma = sum(struct.unpack("!%dH" % (len(datos) // 2), datos))
    suma = (suma >> 16) + (suma & 0xFFFF)
    suma += suma >> 16
    return (~suma) & 0xFFFF


def ip_header(protocolo: int, payload: bytes, src=LOCAL, dst=LOCAL) -> bytes:
    total = 20 + len(payload)
    cabecera = struct.pack(
        "!BBHHHBBH4s4s",
        0x45,
        0,
        total,
        0,
        0,
        64,
        protocolo,
        0,
        src,
        dst,
    )
    return struct.pack(
        "!BBHHHBBH4s4s",
        0x45,
        0,
        total,
        0,
        0,
        64,
        protocolo,
        checksum(cabecera),
        src,
        dst,
    )


def udp(src_port: int, dst_port: int, payload: bytes) -> bytes:
    return struct.pack("!HHHH", src_port, dst_port, 8 + len(payload), 0) + payload


def tcp(src_port: int, dst_port: int, seq: int, payload: bytes) -> bytes:
    cabecera = struct.pack(
        "!HHIIBBHHH",
        src_port,
        dst_port,
        seq,
        0,
        5 << 4,
        0x18,
        8192,
        0,
        0,
    )
    return cabecera + payload


def frame(payload: bytes, tipo=0x0800) -> bytes:
    return MAC_A + MAC_B + struct.pack("!H", tipo) + payload


def escribir_pcap(nombre: str, paquetes: list[tuple[int, bytes]]) -> None:
    ruta = CAPTURAS / nombre
    with ruta.open("wb") as archivo:
        archivo.write(struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, 65535, 1))
        for numero, paquete in paquetes:
            ts = int(time.time()) + numero
            archivo.write(struct.pack("<IIII", ts, numero * 12345, len(paquete), len(paquete)))
            archivo.write(paquete)
    print(f"[CAPTURA] {ruta}")


def paquete_udp(src_port: int, dst_port: int, datos: dict) -> bytes:
    payload = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    udp_bytes = udp(src_port, dst_port, payload)
    return frame(ip_header(17, udp_bytes) + udp_bytes)


def paquete_tcp(src_port: int, dst_port: int, seq: int, datos: dict) -> bytes:
    payload = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    tcp_bytes = tcp(src_port, dst_port, seq, payload)
    return frame(ip_header(6, tcp_bytes) + tcp_bytes)


def generar() -> None:
    cristian = []
    for numero in range(1, 5):
        request = {
            "tipo": "cristian_solicitud",
            "nodo": numero + 1,
            "logical_ip": f"192.168.1.{10 + numero}",
            "t1_ms": 1700000000000 + numero * 100,
        }
        response = {
            "tipo": "cristian_respuesta",
            "nodo": 1,
            "server_time_ms": 1700000000000 + numero * 100 + 20,
        }
        cristian.extend(
            [
                (len(cristian) + 1, paquete_udp(51010 + numero, 51010, request)),
                (len(cristian) + 2, paquete_udp(51010, 51010 + numero, response)),
            ]
        )
    escribir_pcap("cristian.pcap", cristian)

    berkeley = []
    for numero in range(2, 6):
        berkeley.append(
            (
                len(berkeley) + 1,
                paquete_tcp(52010, 52010 + numero - 1, 100, {
                    "tipo": "berkeley_solicitud",
                    "coordinador": 1,
                }),
            )
        )
        berkeley.append(
            (
                len(berkeley) + 2,
                paquete_tcp(52010 + numero - 1, 52010, 200, {
                    "tipo": "berkeley_respuesta",
                    "nodo": numero,
                    "clock_ms": 1700000000000 + numero * 1000,
                }),
            )
        )
    for numero in range(2, 6):
        berkeley.append(
            (
                len(berkeley) + 1,
                paquete_tcp(52010, 52010 + numero - 1, 300, {
                    "tipo": "berkeley_ajuste",
                    "nodo": numero,
                    "offset_ms": 100 - numero * 10,
                }),
            )
        )
    escribir_pcap("berkeley.pcap", berkeley)

    lamport = []
    for numero in range(1, 16):
        origen = ((numero - 1) % 5) + 1
        destino = (origen % 5) + 1
        lamport.append(
            (
                numero,
                paquete_udp(53010 + origen - 1, 53010 + destino - 1, {
                    "tipo": "lamport",
                    "from": origen,
                    "to": destino,
                    "lamport": numero,
                    "text": f"N{origen}-M{numero}",
                }),
            )
        )
    escribir_pcap("lamport.pcap", lamport)

    vectores = [
        (1, paquete_udp(54011, 54012, {
            "tipo": "vector",
            "from": 2,
            "to": 3,
            "vector": [0, 1, 0, 0, 0],
            "text": "N2 -> N3",
        })),
        (2, paquete_udp(54010, 54012, {
            "tipo": "vector",
            "from": 1,
            "to": 3,
            "vector": [1, 0, 0, 0, 0],
            "text": "N1 -> N3 mientras N2 viaja",
        })),
        (3, paquete_udp(54012, 54012, {
            "tipo": "vector_resultado",
            "from": 3,
            "vector": [1, 1, 2, 0, 0],
            "text": "Nodo 3 recibió ambos vectores concurrentes",
        })),
    ]
    escribir_pcap("vectores.pcap", vectores)


if __name__ == "__main__":
    generar()
