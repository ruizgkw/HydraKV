# 🐉 HydraKV

**HydraKV** es un motor de base de datos Clave-Valor estructurado y diseñado puramente en Python. 
Ha sido construido para emular y comprender la arquitectura interna, velocidad y gestión que rigen a motores comerciales hiper-rápidos como **Redis**.

## 🚀 Características Principales

* **Velocidad en Memoria O(1):** Todas las lecturas y escrituras se resuelven en la RAM garantizando una complejidad de tiempo matemático constante, sin importar si hay 10 o 10 millones de registros.
* **Persistencia Robusta:** Implementa volcado físico inteligente hacia el disco duro mediante un formato JSON universal.
* **Tolerancia a Fallos (Fail Fast):** Filosofía defensiva activa (con el lanzamiento de excepciones como `KeyError`) obligando a los clientes de la base a implementar manejo de errores robustos en producción.
* **Seguridad Transaccional (Thread-Safe):** Inyección de cerrojos lógicos (`threading.Lock`) para proteger el motor contra *Race Conditions*, previniendo la corrupción de archivos ante múltiples peticiones simultáneas.
* **Principios SOLID:** Lógica desacoplada en módulos especialistas (`storage.py` y `core.py`), blindando la base de datos contra código espagueti mediante la "Separación de Intereses" (SoC).

## 🛠️ Instalación y Uso Básico

Dado que es un módulo nativo, solo necesitas clonarlo en tu directorio e importarlo:

```python
from core import HydraDB

# Instanciación (Lee el disco e inicializa la memoria automáticamente)
db = HydraDB()

# Escritura (Guarda en RAM O(1) y hace respaldo Thread-Safe a disco)
db.set("usuario_001", "Daniel")

# Lectura ultra rápida (Directo de la RAM)
nombre = db.get("usuario_001")
print(nombre)

# Borrado seguro
db.delete("usuario_001")
```

## 🗺️ Roadmap de Arquitectura

- [x] **Fase 1:** Motor central en Memoria y Estructuras de Datos (O(1)).
- [x] **Fase 2:** Persistencia de Datos y Serialización en Disco (JSON).
- [x] **Fase 3:** Refactorización, Modularidad y Separación de Intereses.
- [x] **Fase 4:** Seguridad Transaccional y Concurrencia (Multi-hilos).
- [ ] **Fase 5:** Arquitectura Cliente-Servidor (Interfaz de Red/TCP/API).

---
*Desarrollado y mantenido con estándares de ingeniería de software Backend.*
