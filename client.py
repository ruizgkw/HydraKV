import socket

def enviar_comando(comando_texto: str, host: str = '127.0.0.1', port: int = 65432) -> None:
    """
    Establece una conexión TCP con el servidor HydraKV, despacha un
    comando en formato texto y muestra la respuesta del motor.
    """
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    try:
        cliente.connect((host, port))
        
        # Envío del comando serializado a bytes
        cliente.sendall(comando_texto.encode('utf-8'))
        
        # Recepción y decodificación de la respuesta
        respuesta_cruda = cliente.recv(1024)
        print(f"[Servidor] -> {respuesta_cruda.decode('utf-8')}")
        
    except ConnectionRefusedError:
        print(f"[ERROR] Conexión rechazada. Verifique que el servidor esté activo en {host}:{port}")
    finally:
        cliente.close()

if __name__ == "__main__":
    # Batería de Pruebas (Test Suite)
    print("\n--- Ejecutando Prueba: Comando SET ---")
    enviar_comando("SET arquitecto Daniel")
    
    print("\n--- Ejecutando Prueba: Comando GET ---")
    enviar_comando("GET arquitecto")
    
    print("\n--- Ejecutando Prueba: Comando Inválido (Test de Defensa) ---")
    enviar_comando("HOLA arquitecto")
