"""Servidor de archivo para la práctica APE 02."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import time
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
COMUNICACION = BASE / "comunicacion"
ENTRADA = COMUNICACION / "entrada_servidor.txt"
SALIDA = COMUNICACION / "salida_servidor.txt"
PROCESADOS = COMUNICACION / ".procesados.json"
LOCK = COMUNICACION / ".comunicacion.lock"


def escribir_atomico(ruta: Path, contenido: str) -> None:
    temporal = ruta.with_suffix(ruta.suffix + ".tmp")
    temporal.write_text(contenido, encoding="utf-8")
    os.replace(temporal, ruta)


def leer_bajo_lock(ruta: Path) -> str:
    with LOCK.open("a+", encoding="utf-8"):
        return ruta.read_text(encoding="utf-8") if ruta.exists() else ""


def escribir_bajo_lock(ruta: Path, contenido: str) -> None:
    with LOCK.open("a+", encoding="utf-8"):
        escribir_atomico(ruta, contenido)


def cargar_cache() -> dict[str, str]:
    if not PROCESADOS.exists():
        return {}
    try:
        datos = json.loads(PROCESADOS.read_text(encoding="utf-8"))
        return datos if isinstance(datos, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def guardar_cache(cache: dict[str, str]) -> None:
    escribir_atomico(PROCESADOS, json.dumps(cache, ensure_ascii=False, indent=2))


def procesar(texto: str, modo: str) -> str:
    if modo == "mayusculas":
        return texto.upper()
    if modo == "invertir":
        return texto[::-1]
    raise ValueError(f"Modo no válido: {modo}")


def separar_solicitud(contenido: str) -> tuple[str, str]:
    if "|" not in contenido:
        identificador = f"manual-{time.time_ns()}"
        return identificador, contenido
    identificador, mensaje = contenido.split("|", 1)
    return identificador.strip() or f"manual-{time.time_ns()}", mensaje


def ejecutar(modo: str, intervalo: float) -> None:
    COMUNICACION.mkdir(parents=True, exist_ok=True)
    ENTRADA.touch(exist_ok=True)
    SALIDA.touch(exist_ok=True)
    cache = cargar_cache()
    ultimo_contenido = ""

    print(f"[SERVIDOR] Activo. Entrada: {ENTRADA}")
    print(f"[SERVIDOR] Salida: {SALIDA}")
    print(f"[SERVIDOR] Modo: {modo}")

    try:
        while True:
            contenido = leer_bajo_lock(ENTRADA).strip()
            if contenido and contenido != ultimo_contenido:
                ultimo_contenido = contenido
                identificador, mensaje = separar_solicitud(contenido)
                firma = hashlib.sha256(mensaje.encode("utf-8")).hexdigest()

                if firma in cache:
                    resultado = cache[firma]
                    print(f"[SERVIDOR] Solicitud duplicada: {identificador}")
                else:
                    resultado = procesar(mensaje, modo)
                    cache[firma] = resultado
                    guardar_cache(cache)
                    print(f"[SERVIDOR] Procesado: {identificador}")

                escribir_bajo_lock(SALIDA, f"{identificador}|{resultado}\n")

            time.sleep(intervalo)
    except KeyboardInterrupt:
        print("\n[SERVIDOR] Detenido.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Servidor de archivo APE 02")
    parser.add_argument(
        "--modo",
        choices=("mayusculas", "invertir"),
        default="mayusculas",
    )
    parser.add_argument("--intervalo", type=float, default=0.25)
    argumentos = parser.parse_args()
    ejecutar(argumentos.modo, argumentos.intervalo)


if __name__ == "__main__":
    main()
