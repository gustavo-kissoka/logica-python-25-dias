def elementos_comuns(lista1, lista2):
    resultado = []

    for elemento in lista1:
        existe_na_segunda = False

        for outro_elemento in lista2:
            if elemento == outro_elemento:
                existe_na_segunda = True
                break

        if existe_na_segunda:
            ja_existe_no_resultado = False

            for elemento_resultado in resultado:
                if elemento == elemento_resultado:
                    ja_existe_no_resultado = True
                    break

            if not ja_existe_no_resultado:
                resultado.append(elemento)

    return resultado


# testando...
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

# com elementos identicos nas duas listas
print(elementos_comuns(["a"], ["a", "a"]))
# [a]