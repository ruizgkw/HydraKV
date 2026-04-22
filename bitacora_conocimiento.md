# Bitácora de Conocimiento: Proyecto HydraKV

Este documento es un registro vivo de las lecciones, decisiones arquitectónicas y conceptos de ingeniería aprendidos durante la construcción de nuestro motor de base de datos Clave-Valor estructurado en Python.

## 🗺️ Roadmap del Proyecto (Fases de Arquitectura)
La construcción de HydraKV está planificada en los siguientes hitos de ingeniería:
- [x] **Fase 1:** Motor central en Memoria y Estructuras de Datos (O(1)).
- [x] **Fase 2:** Persistencia de Datos y Serialización en Disco (JSON).
- [x] **Fase 3:** Refactorización, Modularidad y Separación de Intereses.
- [x] **Fase 4:** Seguridad Transaccional y Concurrencia (Multi-hilos).
- [ ] **Fase 5:** Arquitectura Cliente-Servidor (Interfaz de Red/TCP/API).

---

## Fase 1: Motor en Memoria y Estructuras de Datos
**Estado:** *Completado*

### Conceptos Aplicados y Lecciones Aprendidas:

**1. Estructuras de Datos y Complejidad Algorítmica (Big O):**
- Utilizamos **Diccionarios (`{}`)** nativos de Python. Los diccionarios implementan *Tablas Hash* (Hash Maps) internamente.
- Esto nos garantiza un tiempo de acceso de **O(1)** (Tiempo Constante). Es decir, el tiempo de búsqueda o borrado es el mismo sin importar la cantidad de elementos en memoria, garantizando alto rendimiento.

**2. Programación Orientada a Objetos (POO):**
- Encapsulamos la memoria (`self._datos = {}`) dentro del constructor `__init__`.
- Al usar `self`, aseguramos que cada "instancia" construida a partir de la clase `HydraDB` obtenga su propio entorno de memoria privada e independiente, previniendo fuga o cruce de datos entre bases.

**3. Programación Defensiva y "Fail Fast":**
- En lugar de devolver un silencio elegante pero engañoso (Fail Silently) cuando una consulta es errónea, implementamos el principio de **Fail Fast**.
- Los métodos lanzan de manera explícita un `KeyError` (mediante la excepción nativa) al comprobar `if key not in self._datos`.
- Esta arquitectura obliga a que el cliente implemente manejo de errores explícito (bloques `try-except`), produciendo un código superior y más confiable para entornos de producción.

---

## Fase 2: Persistencia de Datos y Serialización en Disco
**Estado:** *Completado*

### Conceptos Aplicados y Lecciones Aprendidas:

**1. Persistencia vs Volatilidad:**
- Identificamos que la memoria RAM (donde viven los diccionarios) elimina irrevocablemente los datos al terminar de correr el proceso.
- Entendimos la necesidad de volcar ese estado de la memoria a un archivo persistente en el disco físico.

**2. Serialización con JSON (JavaScript Object Notation):**
- Usamos `json.dump()` para "traducir" (serializar) nuestro diccionario en ejecución a formato de texto estructurado universal, guardándolo en `hydradb.json`.
- Usamos `json.load()` para hacer ingeniería inversa y deserializar el texto de vuelta al compilador de Python de forma nativa al arrancar nuestro motor desde `__init__`.

**3. Arquitectura Eficiente de Entrada/Salida (I/O I/O):**
- Aprendimos la regla de oro: Leer y escribir en el disco físico de tu PC es inmensamente más lento que interactuar con la memoria RAM.
- **El Diseño:** Ordenamos que el volcado desde el disco se lea *una sola vez* al instanciar (arranque). Los métodos de alta recurrencia como el de lectura (`get`) continúan apuntando netamente a la RAM garantizando nuestro **O(1)**. Únicamente tocamos el disco en métodos transaccionales como `set` y `delete`.

**4. Prevención de Errores Críticos (Fallback) e Indentación**
- Se blindó el arranque utilizando el bloque `try...except FileNotFoundError` en nuestra arquitectura de carga, inicializando limpiamente tu base de datos si el JSON aún no existe.
- Se repasó a fuego la naturaleza de **Indentación** que rige a la lógica posicional de Python, experimentando cómo el poner una línea al nivel de un método vs al nivel de una clase rompe por completo la semántica estructurada (el famoso `NameError: self is not defined`).

---

## Fase 3: Refactorización, Modularidad y Separación de Intereses
**Estado:** *Completado*

### Conceptos Aplicados y Lecciones Aprendidas:

**1. Principio de Responsabilidad Única (SRP):**
- Identificamos que nuestro motor `core.py` se estaba convirtiendo en una "God Class", gestionando a la vez lógicas rápidas en la memoria RAM y lidios transaccionales con disco duro y JSON.
- Extrajimos de forma quirúrgica el manejo del formato y sistema de archivos hacia un módulo independiente (`storage.py`), garantizando que cada pieza haga una sola cosa y la haga perfecto.

**2. Composición sobre la Marcha:**
- Enlazar los módulos no se hizo mezclando código, sino instanciando. Dentro del `__init__` de  `core.py` creamos el objeto  `self.disco = AlmacenamientoDisco()`.
- En todos nuestros viejos flujos (`set`, `delete`), simplemente despachamos el comando unívoco `self.disco.guardar_todo(self._datos)`. El origen no necesita saber "cómo" se guarda, solo avisa que hay que guardarlo.

**3. Eliminación de Código Espagueti:**
- Esta Separación de Intereses (Separation of Concerns) blinda nuestro proyecto para el futuro. Si el día de mañana queremos añadir encriptación, compresión zip o cambiar la persistencia SQLite, solo operaremos `storage.py` manteniendo nuestro `core.py` sin riesgo de colapso.

---

## Fase 4: Seguridad Transaccional y Concurrencia
**Estado:** *Completado*

### Conceptos Aplicados y Lecciones Aprendidas:

**1. Identificación de Condiciones de Carrera (Race Conditions):**
- Comprendimos el riesgo crítico de la concurrencia: Si múltiples usuarios (hilos) intentan leer y escribir en `hydradb.json` en el mismo milisegundo, el archivo se sobreescribe y los datos se corrompen o se pierden para siempre.

**2. Exclusión Mutua (Locks / Candados):**
- Implementamos la clase `Lock` nativa de la librería `threading` de Python.
- Creamos un "candado" a nivel de instancia (`self.candado = Lock()`) en nuestro módulo especialista en almacenamiento.
- Al envolver la escritura física con la directiva `with self.candado:`, le indicamos a Python que garantice un control de tráfico: nadie más puede escribir en el disco hasta que el hilo actual termine su trabajo y suelte la llave.

**3. Análisis de Cuellos de Botella (I/O Bottleneck):**
- Dedujimos un principio fundamental de la escalabilidad: Aunque el candado asegura la integridad de los datos, genera una "fila de espera" dictada por la velocidad del disco físico (milisegundos).
- Esto nos proporcionó la base teórica para comprender cómo arquitecturas colosales (como Redis) logran esquivar este cuello de botella aplicando "Snapshotting" (tomas de estado en memoria pura y volcados asíncronos en segundo plano).

---
*Nota de la arquitectura: Este archivo será actualizado continuamente a medida que resolvamos los problemas técnicos del proyecto.*
