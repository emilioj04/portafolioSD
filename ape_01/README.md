# ape_01 — Análisis colaborativo de arquitecturas

## Datos generales

- Asignatura: Sistemas Distribuidos
- Ciclo: 6to
- Unidad: Envío de mensajes distribuido
- Práctica: 01
- Título: Análisis colaborativo de las arquitecturas principales
- Docente: José O. Guamán Q.
- Fecha: 29 de septiembre y 2 de octubre de 2026

## Objetivo

Analizar de manera colaborativa las arquitecturas cliente-servidor,
peer-to-peer, multicapa y microservicios. La práctica identifica
características, ventajas, desventajas, escalabilidad, tolerancia a fallos,
casos de uso y selección técnica para un caso de estudio.

## Arquitecturas comparadas

| Arquitectura | Estructura | Ventajas | Desventajas | Escalabilidad |
|---|---|---|---|---|
| Cliente-servidor | Cliente solicita; servidor central procesa y responde | Gestión centralizada, mantenimiento directo, recursos compartidos | Punto único de falla, saturación del servidor | Vertical o horizontal |
| Peer-to-peer | Nodos iguales actúan como cliente y servidor | Compartición directa, menor dependencia central, tolerancia parcial | Dirección difícil, volatilidad, seguridad y duplicación | Alta y global |
| Multicapa | Presentación, lógica de negocio y datos, con más capas si se requiere | Separación de responsabilidades, mantenimiento y pruebas independientes | Latencia por pasos, complejidad y sobrecarga | Escala por capa |
| Microservicios | Servicios pequeños independientes comunicados por red/API | Despliegue independiente, libertad tecnológica y resiliencia | Complejidad operativa, monitoreo, seguridad y consistencia | Horizontal y granular |

## Caso de estudio

Para una planta de recepción de materia prima en un ingenio azucarero, se
seleccionó una arquitectura multicapa con nodo servidor-cliente local,
habilitada para operación síncrona y asincrónica.

La solución mantiene una estación local que recibe datos de pesaje y actúa
como servidor frente a las estaciones de planta. También actúa como cliente
frente al Data Center central. Si falla el enlace WAN, la planta registra
transacciones en una base local y sincroniza después cuando vuelve la red.

## Criterios técnicos

- Transparencia: el usuario no necesita conocer dónde está el recurso.
- Escalabilidad: aumentar recursos de un servidor o agregar nodos.
- Tolerancia a fallos: continuar parcialmente cuando falla un componente.
- Disponibilidad: mantener operación durante cortes de comunicación.
- Mantenimiento: separar responsabilidades para modificar cada parte.
- Costo: reutilizar infraestructura LAN existente.

## Preguntas de control

### ¿Qué es un sistema distribuido?

Está formado por varios equipos que trabajan juntos y se comunican mediante
una red. Sus características principales son compartición de recursos,
concurrencia, comunicación, escalabilidad, tolerancia a fallos y
transparencia.

### Cliente-servidor vs peer-to-peer

Cliente-servidor centraliza el servicio: los clientes solicitan y el servidor
responde. P2P permite que cada nodo actúe como cliente y servidor, compartiendo
recursos directamente.

### Rol del middleware

El middleware se ubica entre el sistema operativo y las aplicaciones. Facilita
comunicación, coordinación, intercambio de datos y acceso a servicios,
ocultando parte de la complejidad distribuida.

### Arquitectura de tres capas

- Presentación: recibe acciones del usuario y muestra resultados.
- Lógica de negocio: procesa reglas y operaciones.
- Datos: almacena y administra información.

Separarlas mejora mantenimiento, pruebas, actualización y escalabilidad.

### Microservicios

Ventajas: despliegue independiente, escalabilidad granular, libertad
tecnológica y mantenimiento por servicio. Desafíos: comunicación, monitoreo,
seguridad, consistencia de datos y despliegue complejo.

### BitTorrent

P2P es adecuado porque los usuarios comparten partes del archivo directamente,
distribuyendo la carga y evitando depender completamente de un servidor
central.

### Transparencia

La transparencia oculta al usuario la distribución física de recursos. Ejemplos:
ubicación, acceso, replicación y concurrencia.

### Si falla el servidor central

P2P puede continuar entre nodos, aunque algunos servicios pueden verse
afectados. Cliente-servidor pierde el servicio central salvo que exista
replicación o recuperación.

## Conclusión

Ninguna arquitectura es universalmente superior. La elección depende del
contexto, presupuesto, cantidad de usuarios, disponibilidad, escalabilidad,
tolerancia a fallos, seguridad y mantenimiento. El diseño correcto equilibra
acoplamiento, costo, operación y necesidades del negocio.
