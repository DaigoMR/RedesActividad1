import socket
import threading
import time

def manejar_cliente(conexion, direccion):
    """
    Esta función es el 'trabajador'. 
    Cada hilo ejecutará esta función de forma independiente.
    """
    print(f"\n[+] Hilo trabajador iniciado para {direccion}")
    
    # Aquí es donde ocurre la pausa pesada
    print(f"[{direccion}] Procesando datos (10 segundos)...")
    time.sleep(10)
    
    respuesta = f"Hola {direccion}, procesamiento concurrente terminado.\n"
    conexion.sendall(respuesta.encode('utf-8'))
    
    conexion.close()
    print(f"[-] Conexión con {direccion} finalizada.")

def iniciar_servidor():
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    puerto = 8000
    servidor.bind(('0.0.0.0', puerto))
    servidor.listen(10) # Aumentamos un poco la cola de espera
    
    print(f"Servidor CONCURRENTE escuchando en el puerto {puerto}...")

    try:
        while True:
            # El hilo principal se queda aquí esperando conexiones
            conexion, direccion = servidor.accept()
            print(f"\n[!] Nueva conexión recibida. Delegando a un hilo...")
            
            # CREAMOS EL HILO:
            # target es la función que va a ejecutar
            # args son los datos que le pasamos a esa función
            hilo = threading.Thread(target=manejar_cliente, args=(conexion, direccion))
            
            # Iniciamos el hilo (el trabajador empieza a correr)
            hilo.start()
            
            # El bucle 'while' vuelve arriba de inmediato para el siguiente accept()
            # sin esperar a que el hilo termine.
            
    except KeyboardInterrupt:
        print("\nApagando servidor concurrente...")
    finally:
        servidor.close()

if __name__ == "__main__":
    iniciar_servidor()