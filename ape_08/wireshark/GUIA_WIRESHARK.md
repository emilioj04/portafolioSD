# Guía exacta de Wireshark — APE 08

## 1. Instalar

1. Instalar Wireshark para Windows.
2. Marcar `Npcap` durante la instalación.
3. Activar `Install Npcap in WinPcap API-compatible Mode`.
4. Reiniciar Windows si lo solicita.

## 2. Abrir capturas estáticas

Abrir Wireshark:

```text
Archivo -> Abrir
```

Seleccionar:

```text
c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08\capturas\cristian.pcap
c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08\capturas\berkeley.pcap
c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08\capturas\lamport.pcap
c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08\capturas\vectores.pcap
```

## 3. Filtros

Cristian UDP:

```text
udp.port >= 51010 && udp.port <= 51014
```

Berkeley TCP:

```text
tcp.port >= 52010 && tcp.port <= 52014
```

Lamport UDP:

```text
udp.port >= 53010 && udp.port <= 53014
```

Vectores UDP:

```text
udp.port >= 54010 && udp.port <= 54014
```

Payload:

```text
udp.payload
tcp.payload
```

## 4. Captura live de tráfico real

1. Abrir Wireshark.
2. Seleccionar `Adapter for loopback traffic capture` o `Npcap Loopback Adapter`.
3. Pulsar el botón azul de inicio.
4. Ejecutar:

```powershell
cd /d c:\Users\usuario\Desktop\Universidad\6to\distribuidos\portafolioSD\ape_08
py -3 cristian.py --modo todo
```

5. Detener captura.
6. Aplicar filtro:

```text
ip.addr == 127.0.0.1 && udp.port >= 51010 && udp.port <= 51014
```

7. Guardar:

```text
Archivo -> Guardar como -> cristian_live.pcapng
```

Repetir para Berkeley:

```powershell
py -3 berkeley.py --modo todo
```

Filtro:

```text
ip.addr == 127.0.0.1 && tcp.port >= 52010 && tcp.port <= 52014
```

Repetir para Lamport:

```powershell
py -3 lamport.py
```

Filtro UDP:

```text
ip.addr == 127.0.0.1 && udp.port >= 53010 && udp.port <= 53014
```

Repetir para vectores:

```powershell
py -3 vectores.py
```

Filtro UDP:

```text
ip.addr == 127.0.0.1 && udp.port >= 54010 && udp.port <= 54014
```

## 5. Capturas requeridas

Cristian:

1. Seleccionar solicitud UDP.
2. Capturar `Frame.time`.
3. Seleccionar respuesta UDP.
4. Capturar `Frame.time`.
5. Calcular RTT = t_respuesta - t_solicitud.
6. Abrir `Data`/`Payload` y capturar `t1_ms`, `server_time_ms`.

Berkeley:

1. Capturar solicitud del coordinador.
2. Capturar respuesta de cada esclavo.
3. Capturar mensaje de ajuste.
4. Capturar `clock_ms` y `offset_ms`.

Lamport:

1. Capturar un mensaje enviado.
2. Capturar el mensaje recibido.
3. Capturar `lamport` antes y después.
4. Mostrar que `L_recibido` aumenta al recibir.

Vectores:

1. Abrir `vectores.pcap`.
2. Capturar paquete N2 -> N3 con vector `[0,1,0,0,0]`.
3. Capturar paquete N1 -> N3 con vector `[1,0,0,0,0]`.
4. Capturar resultado N3 `[1,1,2,0,0]`.
5. Explicar que ambos vectores son concurrentes.

## 6. IO Graph

1. Abrir captura.
2. `Statistics -> IO Graph`.
3. X-axis: Time.
4. Y-axis: Packets/Tick.
5. Filtro:

```text
ip.addr == 127.0.0.1
```

6. Añadir otra gráfica con:

```text
udp || tcp
```

7. Capturar picos y variación de latencia.
