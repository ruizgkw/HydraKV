"""
Punto de entrada local para HydraKV.
Este archivo actúa como cliente de pruebas para instanciar el motor y
validar la persistencia y la filosofía Fail-Fast localmente.
Para pruebas de red, utilice client.py y server.py.
"""
from core import HydraDB

def test_local_db() -> None:
    print("[INFO] Iniciando motor HydraKV local...")
    db = HydraDB()

    # Operaciones O(1) en RAM con respaldo en disco
    print("[INFO] Guardando usuario local...")
    db.set("usuario_local", "Daniel")
    
    print(f"[INFO] Leyendo usuario: {db.get('usuario_local')}")

    # Validación de tolerancia a fallos (Fail Fast)
    print("\n[INFO] Intentando leer una clave inexistente para probar Fail Fast...")
    try:
        db.get("usuario_fantasma")
    except KeyError as e:
        print(f"[ERROR ESPERADO] {e}")

if __name__ == "__main__":
    test_local_db()
