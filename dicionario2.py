academico1 = {"nome": "Ana", "idade": 20, "curso": "Sistemas da Informação"}
academico2 = {"nome": "Maria", "idade": 22, "curso": "Engenharia de Software"}
print("Dicionário original:", academico1)

print("get():", academico1.get("nome"))
print("keys():", academico1.keys())
print("values():", academico1.values())
print("items():", academico1.items())

academico1.update({"idade": 21, "semestre": 3})
print("update():", academico1)