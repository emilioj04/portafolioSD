# ape_02 — Comunicación cliente-servidor con archivos

Implementación Python de la guía APE 02. Cliente y servidor son programas
independientes que se comunican mediante una carpeta compartida.

## Estructura

```text
ape_02/
├── servidor/
│   └── servidor.py
├── cliente/
│   └── cliente.py
├── comunicacion/
│   ├── entrada_servidor.txt
│   └── salida_servidor.txt
├── pruebas/
│   └── prueba_integracion.py
└── README.md
```

La carpeta `comunicacion` está fuera de `servidor` y `cliente`, como exige la
guía. Ambos programas conocen solamente las rutas de entrada y salida.

## Requisitos

- Python 3.8 o posterior.
- No requiere paquetes externos.

## Ejecutar

Abrir terminal 1:

```powershell
cd .\ape_02\servidor
python servidor.py --modo mayusculas
```

Abrir terminal 2:

```powershell
cd .\ape_02\cliente
python cliente.py "hola sistemas distribuidos"
```

El servidor puede cambiar a inversión:

```powershell
python servidor.py --modo invertir
```

También se puede ejecutar el cliente de forma interactiva:

```powershell
python cliente.py
```

## Flujo

1. El cliente genera un identificador único.
2. Escribe `identificador|mensaje` en `entrada_servidor.txt`.
3. El servidor revisa el archivo periódicamente.
4. Procesa el mensaje según `--modo`.
5. Escribe `identificador|resultado` en `salida_servidor.txt`.
6. El cliente espera el identificador correspondiente y muestra el resultado.

## Condiciones implementadas

- Ejecución continua del servidor.
- Lectura periódica del archivo de entrada.
- Manejo de archivo vacío.
- No reprocesamiento mediante caché persistente.
- Respuesta duplicada sin volver a procesar.
- Escritura atómica para evitar lectura parcial.
- Identificador único para relacionar solicitud y respuesta.
- Cliente desacoplado: no conoce la lógica interna del servidor.

## Prueba automática

```powershell
cd .\ape_02
python pruebas\prueba_integracion.py
```

La prueba inicia el servidor, envía tres mensajes y confirma que el cliente
recibe una respuesta.

## Evidencia manual

Para evidenciar el APE:

1. Ejecutar servidor y cliente.
2. Capturar `entrada_servidor.txt` mientras el cliente escribe.
3. Capturar `salida_servidor.txt` con el resultado.
4. Enviar al menos tres mensajes.
5. Capturar las tres respuestas en pantalla.

Guardar las capturas en `ape_02/evidencias/`.

## Preguntas de control

### ¿Qué significa desacoplamiento?

Cliente y servidor pueden desarrollarse y ejecutarse por separado. El cliente
solo conoce el formato de archivo compartido; no conoce cómo procesa el
servidor.

### Ventajas de desarrollar por separado

Mantenimiento, pruebas, responsabilidades claras y cambios independientes.

### Problemas al integrar sistemas independientes

Formato incompatible, tiempos distintos, archivos incompletos, conflictos de
escritura, errores de ruta y falta de sincronización.

### Si el servidor no está ejecutándose

El cliente escribe la solicitud, pero no recibe respuesta hasta que el servidor
inicia y procesa el archivo.

### Cómo se simula la comunicación

Mediante archivos compartidos: el cliente escribe entrada y lee salida; el
servidor lee entrada y escribe salida.

### Limitaciones frente a comunicación real

No hay conexión persistente, control de red, entrega garantizada, seguridad,
concurrencia robusta ni respuesta inmediata real.

### Mejorar sincronización

Usar sockets, colas, mensajería, base de datos con transacciones o una API con
identificadores y confirmaciones.

### Múltiples clientes

El modelo simple puede perder solicitudes si varios clientes escriben al mismo
tiempo. Cada cliente usa identificador, pero la entrada sigue siendo un único
archivo. Para concurrencia real se necesita cola o base de datos.
