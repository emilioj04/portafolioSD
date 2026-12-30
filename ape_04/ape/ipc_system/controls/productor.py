# ipc_system/controls/productor.py
import multiprocessing
import time
import random

def productor_main(queue, cantidad_pedidos=None):
    """
    Generador de pedidos: Crea datos simulados de delivery y 
    los coloca en la cola IPC (multiprocessing.Queue).
    """
    contador = 1
    
    while True:
        # Generación de datos con el formato de Pedido
        pedido = {
            "id": f"PED-{1000 + contador}",
            "distancia": round(random.uniform(0.5, 15.0), 2),  # Distancia en Km
            "prioridad": random.choice(["Alta", "Media", "Baja"]),
            "timestamp": time.time()
        }
        
        print(f"[PRODUCTOR] Pedido generado: {pedido['id']} | Distancia: {pedido['distancia']} km | Prioridad: {pedido['prioridad']}")
        
        # Colocar el pedido en la cola IPC
        queue.put(pedido)
        
        contador += 1
        time.sleep(2)  # Simula el intervalo de tiempo entre cada pedido entrante

        # Si especificas un límite de pedidos, se detiene al alcanzarlo
        if cantidad_pedidos and contador > cantidad_pedidos:
            break