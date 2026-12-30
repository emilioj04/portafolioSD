# ape9 — Exclusión mutua distribuida

Simulación didáctica de tres algoritmos de exclusión mutua:

- Servidor centralizado.
- Ricart-Agrawala simplificado.
- Anillo de token.

El programa representa solicitudes, tiempos y entradas a la sección crítica.
No abre procesos ni usa red.

## Requisitos

- Python 3.8 o posterior.
- No requiere paquetes externos.

## Ejecutar

```powershell
cd .\ape_09
python algoritmos.py
```

Ejecutar solo el anillo:

```powershell
python algoritmos.py --algoritmo anillo --ejecuciones 30
```

Escenario agresivo:

```powershell
python algoritmos.py --algoritmo anillo --ejecuciones 30 --inactividad-agresor 0 --inactividad-otros 0.5
```

## Interpretar

La salida muestra nodo, solicitud, entrada, salida y espera. Después resume
los accesos por nodo. En el anillo, el token avanza y el nodo 0 no debe
acapararlo indefinidamente.

La simulación no modela fallas de nodos, pérdida del token ni ruptura del
anillo.
