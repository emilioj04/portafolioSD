# Portafolio — Sistemas Distribuidos

**Estudiante:** Emilio Ramiro Jaramillo  
**Correo:** emilio.jaramillo@unl.edu.ec  
**Asignatura:** Sistemas Distribuidos  
**Ciclo:** 6to  
**Carrera:** Computación  
**Universidad:** Universidad Nacional de Loja  
**Docente:** José O. Guamán Q.

Este repositorio reúne las actividades práctico-experimentales de Sistemas
Distribuidos organizadas por número de APE. Cada carpeta conserva el trabajo
correspondiente y, cuando existe, su README específico.

## Organización

```text
portafolioSD/
├── ape_01/  Arquitecturas principales
├── ape_02/  Comunicación cliente-servidor con archivos
├── ape_03/  Cruce de vehículos y concurrencia
├── ape_04/  Arquitectura distribuida e IPC
├── ape_05/  MQTT y sensores IoT
├── ape_06/  Evidencia en video
├── ape_07/  Análisis comparativo de algoritmos de sincronización
├── ape_08/  Sincronización de relojes — desarrollo local pendiente
├── ape_09/  Exclusión mutua distribuida
└── README.md
```

## Resumen de actividades

| APE | Actividad | Contenido principal | Estado |
|---|---|---|---|
| [ape_01](./ape_01/) | Análisis colaborativo de arquitecturas | Cliente-servidor, P2P, multicapa, microservicios, caso de estudio y preguntas de control | Teoría |
| [ape_02](./ape_02/) | Comunicación cliente-servidor con archivos | Servidor Python, cliente Python, carpeta compartida, identificación de solicitudes y prueba de integración | Ejecutable |
| [ape_03](./ape_03/) | Cruce de vehículos | Backend Spring Boot, frontend web, Docker Compose y control de concurrencia | Ejecutable |
| [ape_04](./ape_04/) | Arquitectura distribuida e IPC | Workers TCP, productor/procesador IPC y gateway | Parcial |
| [ape_05](./ape_05/) | MQTT y sensores IoT | Broker Mosquitto y simulador de GPS, temperatura y combustible | Ejecutable |
| [ape_06](./ape_06/) | Evidencia APE 5 y 6 | README con enlace oficial de YouTube; el MP4 local no se publica | Evidencia |
| [ape_07](./ape_07/) | Análisis comparativo de algoritmos de sincronización | PDF con investigación sobre concurrencia, exclusión mutua, Peterson, Dekker, semáforos, monitores, mutex, spinlocks, Lamport y Ricart-Agrawala | Reporte PDF |
| ape_08 | Sincronización de relojes | Cristian, Berkeley, Lamport y vectores de tiempo, análisis con Wireshark y cinco nodos simulados | Desarrollo local pendiente |
| [ape_09](./ape_09/) | Exclusión mutua distribuida | Simulación de servidor centralizado, Ricart-Agrawala simplificado y anillo de token | Ejecutable |

## APE 01 — Arquitecturas

Analiza las arquitecturas cliente-servidor, peer-to-peer, multicapa y
microservicios. Compara estructura, ventajas, desventajas, escalabilidad,
tolerancia a fallos y casos reales. También desarrolla un caso de estudio
para una planta de recepción de materia prima con operación síncrona,
asincrónica y persistencia local.

## APE 02 — Cliente-servidor con archivos

Implementa un servidor y un cliente independientes que se comunican mediante
archivos compartidos. El cliente escribe solicitudes y el servidor procesa
mensajes, evita reprocesamiento y escribe respuestas. Incluye prueba de
integración con tres mensajes.

## APE 03 — Cruce de vehículos

Simula el cruce seguro de vehículos en un puente de un solo carril. El
backend controla acceso concurrente y evita que vehículos en direcciones
opuestas entren simultáneamente. Se ejecuta con Docker Compose.

## APE 04 — Arquitectura distribuida e IPC

Incluye workers TCP, productor/procesador mediante cola IPC y archivos de
gateway. Algunos archivos principales están vacíos; por ello el APE se
considera parcial hasta completar el flujo extremo a extremo.

## APE 05 — MQTT

Inicia un broker Mosquitto y ejecuta un simulador de sensores que publica
datos GPS, temperatura y combustible de tres vehículos mediante MQTT.

## APE 06 — Evidencia audiovisual

La evidencia del APE 5 y 6 se entrega mediante el enlace de YouTube incluido
en `ape_06/README.md`. El archivo MP4 local está ignorado y no se publica.

## APE 07 — Análisis comparativo

El reporte `APE_7_grupo5.pdf` analiza concurrencia, sincronización, sección
crítica, exclusión mutua, espera activa, deadlock, Peterson, Dekker,
semáforos, monitores, mutex, spinlocks, algoritmo distribuido de Lamport,
Ricart-Agrawala y preguntas de control. El reporte fue elaborado por Isaac
Cartuche, Emilio Jaramillo e Isabel Morocho.

## APE 08 — Sincronización de relojes

La guía de la práctica 8 trabaja cuatro algoritmos:

- Cristian: servidor de tiempo UTC, RTT, delay y ajuste del reloj cliente.
- Berkeley: coordinador, promedio de cinco relojes y difusión de offsets.
- Lamport: reloj lógico entero y orden causal de eventos.
- Vectores de tiempo: vector de cinco posiciones para detectar concurrencia.

La práctica requiere cinco laptops/PCs, switch LAN, IPs estáticas, Python,
Sockets y Wireshark. Para desarrollo en una sola computadora, el APE 08 se
implementará localmente con cinco nodos lógicos, diferentes puertos y
localhost. Cada nodo representará una laptop virtual. La captura de Wireshark
se realizará sobre la interfaz loopback/Npcap y se generarán archivos `.pcap`
para Cristian, Berkeley, Lamport y Vectores.

El APE 08 está en desarrollo local y no se publica todavía.

## APE 09 — Exclusión mutua

Simulación didáctica de servidor centralizado, Ricart-Agrawala simplificado
y anillo de token. Compara esperas e inactividad sin abrir procesos ni usar
red real.

## Requisitos generales

- Git
- Python 3.8 o posterior
- Docker Desktop para APE 03 y APE 05
- Wireshark/Npcap para el análisis del APE 08
- Java/Maven solo si se ejecuta el backend de APE 03 fuera de Docker

## Publicación

El repositorio público está conectado a:

```text
https://github.com/emilioj04/portafolioSD
```

El archivo MP4 del APE 06 no se publica. El enlace de YouTube permanece como
acceso oficial a la evidencia.
