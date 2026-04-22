import json
from threading import Lock
from pathlib import Path

class AlmacenamientoDisco:
    def __init__(self, ruta_archivo="hydradb.json"):
        directorio_base = Path(__file__).parent
        self.ruta_archivo = directorio_base / ruta_archivo
        self.candado = Lock()

    def obtener_todo(self):
        """Lee el disco, carga el JSON y lo devuelve como un diccionario."""

        try:
            with open(self.ruta_archivo, 'r') as file:
                datos = json.load(file)
        except FileNotFoundError:
            datos = {}
        return datos

    def guardar_todo(self, datos: dict):
        """Toma el diccionario que recibe como parámetro y lo sobreescribe en el disco."""
        with self.candado:
            with open(self.ruta_archivo, 'w') as file:
                json.dump(datos, file)
