def elementos_comuns(lista1, lista2):
    elementos_da_segunda = set(lista2)
    ja_adicionados = set()
    resultado = []

    for elemento in lista1:
        if elemento in elementos_da_segunda and elemento not in ja_adicionados:
            resultado.append(elemento)
            ja_adicionados.add(elemento)

    return resultado


# TESTANDO
print(elementos_comuns(["a", "b", "c"], ["b", "c", "d"]))
# ["b", "c"]

print(elementos_comuns(["a", "b", "c", "b"], ["b", "c", "d"]))
# ["b", "c"]

print(elementos_comuns(["x", "y"], ["a", "b"]))
# []

print(elementos_comuns([], ["a"]))
# []

print(elementos_comuns(["c", "a", "b"], ["b", "a"]))
# ["a", "b"]

print(elementos_comuns(["a"], ["a", "a"]))
# ["a"]
