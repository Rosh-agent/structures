# lista de diccionarios
estudiantes = [
    {"nombre": "Juan", "edad": 18, "carrera": "Ingeniería"},
    {"nombre": "María", "edad": 20, "carrera": "Medicina"},
    {"nombre": "Pedro", "edad": 19, "carrera": "Derecho"},
    {"nombre": "Ana", "edad": 21, "carrera": "Arquitectura"}
]

# print(estudiantes[0]["nombre"])

estudian_uleam = [e for e in estudiantes if e["carrera"] == "Ingeniería"]
print(estudian_uleam)
estu_sotf_joven = [e for e in estudiantes if e["carrera"]
                   == "Ingeniería" and e["edad"] < 20]
print(estu_sotf_joven)
