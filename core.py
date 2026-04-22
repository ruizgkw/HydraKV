from storage import AlmacenamientoDisco


class HydraDB:
    """
    Motor central de la base de datos clave-valor.
    Fase 1: Manejo en memoria.
    """
    def __init__(self, db_file="hydradb.json"):
    # Instanciamos: "self.disco" es el objeto para persistencia de datos
        self.disco = AlmacenamientoDisco(db_file)
    
    # indicamos al objeto que nos traiga los datos y los metemos en nuestra memoria RAM
        self._datos = self.disco.obtener_todo()
    

    def set(self, key: str, value: any):
        """Almacena o actualiza un valor asociado a una clave."""
        self._datos[key] = value
        self.disco.guardar_todo(self._datos)

    def get(self, key: str):
        """Recupera un valor por su clave. ¿Qué pasa si no existe?"""
        # TODO: Implementar lógica, usaremos fail fast
        if key not in self._datos:
            raise KeyError(f"La clave '{key}' no existe en HydraDB.")
        return self._datos[key]
        
        

    def delete(self, key: str):
        """Elimina un valor por su clave. ¿Qué pasa si intentas borrar algo que no existe?"""
        if key not in self._datos:
            raise KeyError(f"La clave '{key}' no existe en HydraDB.")
        del self._datos[key]
        self.disco.guardar_todo(self._datos)
        return True
