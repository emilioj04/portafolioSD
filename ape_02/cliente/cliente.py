"""Cliente de archivo para la práctica APE 02."""

from __future__ import annotations

import argparse
import os
import time
import uuid
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
COMUNICACION = BASE / "comunicacion"
ENTRADA = COMUNICACION / "entrada_servidor.txt"
SALIDA = COMUNICACION / "salida_servidor.txt"
LOCK = COMUNICACION / ".comunicacion.lock"


def escribir_atomico(ruta: Path, contenido: str) -> None:
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(contenido, encoding="utf-8")
    os.replace(temporal, ruta)


def escribir_bajo_lock(ruta: Path, contenido: str) -> None:
    with LOCK.open("a+", encoding="utf-8"):
        escribir_atomico(ruta, contenido)


def leer_bajo_lock(ruta: Path) -> str:
    with LOCK.open("a+", encoding="utf-8"):
        return ruta.read_text(encoding="utf-8") if ruta.exists() else ""


def esperar_respuesta(identificador: str, timeout: float, intervalo: float) -> str:
    limite = time.monotonic() + timeout
    while time.monotonic() < limite:
        contenido = leer_bajo_lock(SALIDA).strip()
        if contenido.startswith(f"{identificador}|"):
            return contenido.split("|", 1)[1]
        time.sleep(intervalo)
    raise TimeoutError(
        f"No llegó respuesta para {identificador} en {timeout} segundos."
    )


def enviar(mensaje: str, timeout: float, intervalo: float, espera: float) -> str:
    COMUNICACION.mkdir(parents=True, exist_ok=True)
    ENTRADA.touch(exist_ok=True)
    SALIDA.touch(exist_ok=True)
    identificador = uuid.uuid4().hex[:12]
    escribir_bajo_lock(ENTRADA, f"{identificador}|{mensaje}\n")
    print(f"[CLIENTE] Solicitud enviada: {identificador}")
    time.sleep(espera)
    return esperar_respuesta(identificador, timeout, intervalo)


def main() -> None:
    parser = argparse.ArgumentParser(description="Cliente de archivo APE 02")
    parser.add_argument("mensaje", nargs="?", help="Mensaje a enviar")
    parser.add_argument("--timeout", type=float, default=10.0)
    parser.add_argument("--intervalo", type=float, default=0.2)
    parser.add_argument("--espera", type=float, default=0.5)
    argumentos = parser.parse_args()
    mensaje = argumentos.mensaje
    if mensaje is None:
        mensaje = input("Ingrese el mensaje: ")
    if not mensaje.strip():
        print("[CLIENTE] El mensaje no puede estar vacío.")
        return

    try:
        respuesta = enviar(
            mensaje.strip(),
            argumentos.timeout,
            argumentos.intervalo,
            argumentos.espera,
        )
        print(f"[CLIENTE] Resultado: {respuesta}")
    except TimeoutError as error:
        print(f"[CLIENTE] {error}")


if __name__ == "__main__":
    main()
