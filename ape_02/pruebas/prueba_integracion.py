"""Prueba básica del flujo servidor-cliente mediante archivos."""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path


BASE = Path(__file__).resolve().parents[1]
COMUNICACION = BASE / "comunicacion"
ENTRADA = COMUNICACION / "entrada_servidor.txt"
SALIDA = COMUNICACION / "salida_servidor.txt"
SERVIDOR = BASE / "servidor" / "servidor.py"
CLIENTE = BASE / "cliente" / "cliente.py"


def ejecutar() -> None:
    COMUNICACION.mkdir(parents=True, exist_ok=True)
    ENTRADA.write_text("", encoding="utf-8")
    SALIDA.write_text("", encoding="utf-8")
    servidor = subprocess.Popen(
        [sys.executable, str(SERVIDOR), "--modo", "mayusculas", "--intervalo", "0.1"],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    time.sleep(0.5)
    try:
        for mensaje in ("hola", "sistemas distribuidos", "ape 02"):
            resultado = subprocess.run(
                [sys.executable, str(CLIENTE), mensaje, "--timeout", "5"],
                check=True,
                capture_output=True,
                text=True,
            )
            print(resultado.stdout.strip())
            if "Resultado:" not in resultado.stdout:
                raise AssertionError("El cliente no recibió respuesta.")
        print("PRUEBA INTEGRACIÓN: OK")
    finally:
        servidor.terminate()
        servidor.wait(timeout=5)


if __name__ == "__main__":
    ejecutar()
