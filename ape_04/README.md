# Ape04 — Arquitectura distribuida

Este APE reúne ejercicios de IPC, TCP, gateway y procesamiento distribuido.
La fuente fue copiada sin su historial `.git`.

## Contenido

```text
ape_04/
├── ape/
│   ├── ipc_system/controls/
│   │   ├── productor.py
│   │   └── procesador.py
│   ├── servidores-system/
│   │   └── worker.py
│   ├── gateway/
│   │   ├── conexionAPI.py
│   │   └── pruebaConexionAPI.py
│   ├── gateway-system/
│   │   ├── gateway.py
│   │   └── agente_ia.py
│   └── main.py
└── RecursosDocente/
```

## Estado real del contenido

La revisión de la fuente muestra que:

- `worker.py` es ejecutable.
- `productor.py` y `procesador.py` contienen funciones, pero no tienen
  bloque `__main__`.
- `main.py`, `gateway-system/gateway.py` y
  `gateway-system/agente_ia.py` están vacíos.
- `gateway/conexionAPI.py` requiere una API externa y una clave configurada.

Por ello, este APE está **parcialmente completo**. No debe declararse al
100 % hasta integrar el flujo completo y probarlo.

## Ejecutar el worker

Requisitos: Python 3.8 o posterior.

Abrir una terminal:

```powershell
cd .\ape_04\ape\servidores-system
python worker.py 7001
```

Abrir otra terminal:

```powershell
cd .\ape_04\ape\servidores-system
python worker.py 7002
```

Los workers escuchan en los puertos 7001 y 7002. Para comprobar recepción,
enviar JSON por TCP desde otro cliente.

## Pendiente para completar

1. Implementar `main.py` como punto de entrada.
2. Integrar productor, cola IPC, procesador y memoria compartida.
3. Implementar el gateway TCP.
4. Configurar la API de IA mediante variables de entorno.
5. Ejecutar el flujo completo con workers 7001/7002.
6. Documentar la prueba de extremo a extremo.
