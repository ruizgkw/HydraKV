from core import HydraDB

db = HydraDB()

db.set("nombre", "Daniel")
db.get("nombre")
print(db.get("nombre"))

#prueba fail fast
try:
    db.get("apellido")
except KeyError as e:
    print(e)

#prueba delete
"""db.delete("nombre")
try:
    db.get("nombre")
except KeyError as e:
    print(e)"""

