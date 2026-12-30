# servidores-system/worker.py
import socket
import json
import sys

def iniciar_worker(host="0.0.0.0", port=7001):
    """
    Nodo Trabajador (Worker): Servidor TCP que escucha en un puerto específico,
    recibe los pedidos asignados por la IA y simula su procesamiento.
    """
    # Crear el socket TCP/IP
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    try:
        server_socket.bind((host, port))
        server_socket.listen(5)
        print(f"==========================================")
        print(f"[WORKER] Servidor iniciado correctamente.")
        print(f"[WORKER] Escuchando en {host}:{port}...")
        print(f"==========================================")
    except Exception as e:
        print(f"[WORKER] Error al iniciar el servidor en el puerto {port}: {e}")
        return

    while True:
        try:
            # Esperar la conexión del Gateway TCP
            client_socket, client_address = server_socket.accept()
            print(f"\n[WORKER {port}] Conexión establecida desde {client_address[0]}:{client_address[1]}")

            # Recibir los datos transmitidos
            data = client_socket.recv(1024).decode('utf-8')
            
            if data:
                # Deserializar el objeto JSON recibido
                pedido = json.loads(data)
                
                print(f"------------------------------------------")
                print(f"[WORKER {port}]  ¡NUEVO PEDIDO RECIBIDO!")
                print(f" -> ID Pedido   : {pedido.get('id')}")
                print(f" -> Distancia   : {pedido.get('distancia')} km")
                print(f" -> Prioridad   : {pedido.get('prioridad')}")
                print(f" -> Urgente     : {pedido.get('urgente')}")
                print(f" -> Estado      : En proceso de despacho...")
                print(f"------------------------------------------")

            # Cerrar el socket con el cliente actual
            client_socket.close()

        except KeyboardInterrupt:
            print(f"\n[WORKER {port}] Deteniendo el servidor trabajador...")
            server_socket.close()
            break
        except Exception as e:
            print(f"[WORKER {port}] Error al procesar conexión: {e}")

if __name__ == "__main__":
    # Permite pasar el puerto como parámetro al ejecutar el script:
    # Ejemplo: python worker.py 7001  o  python worker.py 7002
    puerto_escucha = int(sys.argv[1]) if len(sys.argv) > 1 else 7001
    iniciar_worker(port=puerto_escucha)