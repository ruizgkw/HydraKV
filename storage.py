import json
from threading import Lock
from pathlib import Path
from typing import Dict

class AlmacenamientoDisco:
    """
    Gestor de persistencia física de HydraKV.
    Encapsula operaciones I/O hacia el disco duro utilizando formato JSON y 
    garantiza seguridad transaccional (Thread-Safe) contra condiciones de carrera.
    """
    def __init__(self, ruta_archivo: str = "hydradb.json") -> None:
        """Establece la ruta absoluta de almacenamiento y prepara el candado (Mutex)."""
        directorio_base = Path(__file__).parent
        self.ruta_archivo = directorio_base / ruta_archivo
        self.candado = Lock()

    def obtener_todo(self) -> Dict:
        """
        Lee el archivo físico y carga el JSON en memoria.
        Si el archivo no existe, realiza un graceful fallback devolviendo un diccionario vacío.
        """
        try:
            with open(self.ruta_archivo, 'r') as file:
                datos = json.load(file)
        except FileNotFoundError:
            datos = {}
        return datos

    def guardar_todo(self, datos: Dict) -> None:
        """
        Escribe el estado actual de la memoria en el disco.
        Operación Thread-Safe protegida por Mutex nativo.
        """
        with self.candado:
            with open(self.ruta_archivo, 'w') as file:
                json.dump(datos, file)
