# ape_07 — Análisis comparativo de algoritmos de sincronización

## Datos generales

- Asignatura: Sistemas Distribuidos
- Ciclo: 6to
- Unidad: Dos
- Práctica: 07
- Título: Análisis comparativo de algoritmos de sincronización
- Docente: José O. Guamán Q.
- Fecha: 10 y 13 de noviembre de 2026

## Objetivo

Analizar teóricamente los principales algoritmos de sincronización utilizados
en sistemas concurrentes y distribuidos, identificando características,
ventajas, desventajas, aplicaciones, eficiencia y escalabilidad.

## Contenido del reporte

El archivo `APE_7_grupo5.pdf` contiene:

- Concurrencia y sincronización.
- Sección crítica y exclusión mutua.
- Espera activa, deadlock y starvation.
- Algoritmo de Peterson.
- Algoritmo de Dekker.
- Semáforos.
- Monitores.
- Mutex.
- Spinlocks.
- Algoritmo distribuido de Lamport.
- Algoritmo de Ricart-Agrawala.
- Preguntas de control.
- Conclusiones, recomendaciones y reflexión crítica.

## Integrantes

- Isaac Cartuche
- Emilio Jaramillo
- Isabel Morocho

## Conceptos principales

### Concurrencia

Capacidad de gestionar múltiples tareas cuyo avance se solapa en el tiempo,
ya sea en paralelo real o aparente.

### Sección crítica

Fragmento de código donde un proceso accede o modifica un recurso compartido.
Debe controlarse para evitar corrupción o inconsistencia.

### Exclusión mutua

Solo un proceso puede estar dentro de la sección crítica para un recurso
determinado.

### Espera activa

El proceso permanece en un bucle comprobando una condición y consume CPU
mientras espera.

### Espera bloqueante

El proceso cede la CPU y queda suspendido hasta que recibe una señal o
notificación.

## Algoritmos

### Peterson

Solución de software para dos procesos. Usa dos banderas y una variable
`AFTERYOU`. Garantiza exclusión mutua, ausencia de deadlock y ausencia de
inanición.

### Dekker

Primera solución de software conocida para dos procesos. Usa dos banderas y
una variable `turn`. Es más compleja que Peterson y depende del modelo de
memoria.

### Semáforos

Variable entera con operaciones atómicas `wait`/`P` y `signal`/`V`. Permite
controlar uno o varios procesos, pero requiere uso correcto manual.

### Monitores

Encapsulan datos compartidos, operaciones y exclusión mutua automática.
Usan variables de condición para esperar y señalar eventos.

### Mutex

Semáforo binario con dueño. Solo el proceso/hilo que adquirió el lock puede
liberarlo. Se usa cuando la sección crítica puede dormir.

### Spinlocks

Espera activa mediante bucle. Consume CPU, pero es útil en secciones críticas
muy cortas o contextos donde no se puede dormir.

### Lamport distribuido

Usa relojes lógicos, cola local de solicitudes, mensajes `REQUEST`, `ACK` y
`RELEASE`. Requiere `3(N-1)` mensajes por entrada a sección crítica.

### Ricart-Agrawala

Optimiza Lamport eliminando `RELEASE` explícitos. Usa solicitudes y respuestas
diferidas. Requiere `2(N-1)` mensajes por entrada.

## Preguntas de control

1. ¿Qué es una condición de carrera?
2. ¿Qué se entiende por sección crítica?
3. ¿Cuál es el objetivo principal de la sincronización?
4. ¿Qué diferencia existe entre mutex y semáforo?
5. ¿Por qué los spinlocks consumen más CPU?
6. ¿Qué ventaja tienen los monitores respecto a los semáforos?
7. ¿Por qué Peterson solo funciona para dos procesos?
8. ¿Qué problema intenta resolver Lamport?
9. ¿Qué es un deadlock?
10. ¿Cuál algoritmo considera más eficiente y por qué?

Las respuestas se encuentran dentro del reporte PDF.
