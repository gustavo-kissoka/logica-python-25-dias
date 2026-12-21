def primeiro_caractere_unico(texto):
    letras = [
        caractere
        for caractere in texto.casefold()
        if caractere.isalpha()
    ]

    contagens = {}

    for caractere in letras:
        contagens[caractere] = contagens.get(caractere, 0) + 1

    for caractere in letras:
        if contagens[caractere] == 1:
            return caractere

    return None


print(primeiro_caractere_unico("abacabad"))  # c
print(primeiro_caractere_unico("swiss"))  # w
print(primeiro_caractere_unico("aabb"))  # None
print(primeiro_caractere_unico("Aa bB c"))  # c
print(primeiro_caractere_unico(""))  # None
print(primeiro_caractere_unico("a"))  # a