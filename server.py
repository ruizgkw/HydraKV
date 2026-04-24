import socket
from core import HydraDB

def iniciar_servidor(host: str = '127.0.0.1', port: int = 65432) -> None:
    """
    Inicializa el servidor TCP de HydraKV.
    
    Instancia el motor de base de datos en memoria y mantiene un ciclo 
    de escucha activa para recibir, parsear y ejecutar comandos de red 
    utilizando un protocolo de texto personalizado (SET, GET).
    """
    db = HydraDB()
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Previene el error 'Address already in use' al reiniciar el servidor
    servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    servidor.bind((host, port))
    servidor.listen()
    
    print(f"[INFO] Servidor HydraKV escuchando en {host}:{port}...")
    
    while True:
        conexion, direccion = servidor.accept()
        
        # Decodifica la carga útil (payload) de la red
        peticion_cruda = conexion.recv(1024).decode('utf-8')
        
        if peticion_cruda:
            print(f"[INFO] Comando recibido de {direccion}: {peticion_cruda}")
            
            partes = peticion_cruda.split()
            
            # Validación defensiva estructural
            if len(partes) < 2:
                respuesta = "Error: Faltan argumentos"
            else:
                comando = partes[0].upper()
                key = partes[1]
    
                # Enrutador de comandos (Command Router)
                if comando == "GET":
                    respuesta = db.get(key)
                
                elif comando == "SET":
                    if len(partes) == 3:
                        valor = partes[2]
                        db.set(key, valor)
                        respuesta = "OK"
                    else:
                        respuesta = "Error: El comando SET requiere un valor"
            
                else:
                    respuesta = "Error: Comando no reconocido"
            
            # Codificar la respuesta final a bytes y despachar
            conexion.sendall(respuesta.encode('utf-8'))
            
        conexion.close()

if __name__ == "__main__":
    iniciar_servidor()
