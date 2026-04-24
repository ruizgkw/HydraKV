from storage import AlmacenamientoDisco

class HydraDB:
    """
    Motor central en memoria de la base de datos HydraKV.
    Gestiona el acceso ultra-rápido (O(1)) a los datos mediante estructuras Hash
    y delega la persistencia física al módulo de almacenamiento.
    """
    def __init__(self, db_file: str = "hydradb.json") -> None:
        """Inicializa el motor e hidrata la memoria RAM desde el disco físico."""
        self.disco = AlmacenamientoDisco(db_file)
        self._datos = self.disco.obtener_todo()

    def set(self, key: str, value: any) -> None:
        """
        Almacena o actualiza un valor asociado a una clave en memoria
        y sincroniza la persistencia en disco de manera segura.
        """
        self._datos[key] = value
        self.disco.guardar_todo(self._datos)

    def get(self, key: str) -> any:
        """
        Recupera un valor en tiempo constante O(1).
        Lanza KeyError explícito si la clave no existe (Filosofía Fail-Fast).
        """
        if key not in self._datos:
            raise KeyError(f"La clave '{key}' no existe en HydraDB.")
        return self._datos[key]

    def delete(self, key: str) -> bool:
        """
        Elimina un registro de la memoria y actualiza el disco duro.
        Lanza KeyError si se intenta eliminar una clave inexistente.
        """
        if key not in self._datos:
            raise KeyError(f"La clave '{key}' no existe en HydraDB.")
        del self._datos[key]
        self.disco.guardar_todo(self._datos)
        return True
