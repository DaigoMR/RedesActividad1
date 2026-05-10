import socket
import time

def iniciar_servidor():
    # Configuración del socket: AF_INET (IPv4), SOCK_STREAM (TCP)
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Permitir reutilizar el puerto inmediatamente después de cerrar el script
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    puerto = 8000
    servidor.bind(('localhost', puerto))
    servidor.listen(5) # Cola de espera para conexiones entrantes
    
    print(f"Servidor escuchando en el puerto {puerto}...")
    print("Presiona Ctrl+C para detener el servidor.")

    try:
        while True:
            # El servidor se bloquea aquí esperando un cliente
            conexion, direccion = servidor.accept()
            print(f"\n[+] Conexión establecida desde {direccion}")
            
            # Simulación de carga de trabajo pesada
            print("Simulando procesamiento pesado (10 segundos)...")
            time.sleep(10)
            
            respuesta = "Procesamiento completado. Adios\n"
            conexion.sendall(respuesta.encode('utf-8'))
            
            # Cerramos la conexión actual antes de aceptar la siguiente
            conexion.close()
            print("[-] Conexión cerrada.")
            
    except KeyboardInterrupt:
        print("\nApagando el servidor...")
    finally:
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()