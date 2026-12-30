# ipc_system/controls/procesador.py

def procesador_main(queue, memoria):
    """
    Procesamiento de pedidos: Extrae el pedido de la cola IPC,
    calcula la criticidad o reglas previas y lo almacena 
    en memoria compartida para que el Gateway lo lea.
    """
    while True:
        # Extraer el pedido de la cola IPC
        pedido = queue.get()

        if pedido is None:  # Señal para finalizar el proceso si fuera necesario
            break

        # Lógica de negocio para procesamiento de pedidos
        # Ejemplo: Definir si es un pedido urgente basado en distancia y prioridad
        es_distancia_larga = pedido["distancia"] > 10.0
        es_prioridad_alta = pedido["prioridad"] == "Alta"
        
        # Agregar banderas procesadas al diccionario del pedido
        pedido["urgente"] = es_prioridad_alta or es_distancia_larga
        pedido["estado"] = "PROCESADO"

        # Guardar en la memoria compartida para que el Gateway lo envíe
        memoria["data"] = pedido

        print(f"[IPC-Procesador] Pedido procesado: {pedido['id']} | Urgente: {pedido['urgente']}")