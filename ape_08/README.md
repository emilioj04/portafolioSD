# ape_08 — Sincronización de relojes

Implementación local del APE 08. Una sola computadora simula cinco laptops
mediante cinco nodos lógicos. Las IPs lógicas son 192.168.1.10–192.168.1.14,
pero los sockets reales usan 127.0.0.1. Cada algoritmo usa un rango propio
para evitar conflictos: Cristian 51010–51014, Berkeley 52010–52014,
Lamport 53010–53014 y vectores 54010–54014.

## Archivos

```text
ape_08/
├── comunes.py
├── cristian.py
├── berkeley.py
├── lamport.py
├── vectores.py
├── ejecutar_todo.py
├── generar_capturas.py
├── capturas/
│   ├── cristian.pcap
│   ├── berkeley.pcap
│   ├── lamport.pcap
│   └── vectores.pcap
├── wireshark/
│   └── GUIA_WIRESHARK.md
├── preguntas_control.md
└── README.md
```

## Requisitos

- Windows 10/11
- Python 3.8 o posterior
- Wireshark con Npcap
- No requiere paquetes externos

## Comandos exactos

Abrir PowerShell en la carpeta:

```powershell
cd /d c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08
```

Ejecutar Cristian:

```powershell
py -3 cristian.py --modo todo
```

Ejecutar Berkeley:

```powershell
py -3 berkeley.py --modo todo
```

Ejecutar Lamport:

```powershell
py -3 lamport.py
```

Ejecutar vectores:

```powershell
py -3 vectores.py
```

Ejecutar todo:

```powershell
py -3 ejecutar_todo.py
```

Generar capturas estáticas:

```powershell
py -3 generar_capturas.py
```

## Ejecución por nodos

Cristian servidor:

```powershell
py -3 cristian.py --modo servidor
```

Cristian cliente nodo 2:

```powershell
py -3 cristian.py --modo cliente --nodo 2
```

Berkeley esclavo nodo 2:

```powershell
py -3 berkeley.py --modo esclavo --nodo 2
```

Berkeley coordinador:

```powershell
py -3 berkeley.py --modo coordinador
```

## Capturas Wireshark

Los archivos `.pcap` están en `capturas/`. Abrirlos con:

```text
Archivo -> Abrir -> cristian.pcap
Archivo -> Abrir -> berkeley.pcap
Archivo -> Abrir -> lamport.pcap
Archivo -> Abrir -> vectores.pcap
```

La guía completa está en `wireshark/GUIA_WIRESHARK.md`.
