def primeiro_caractere_unico(texto):
    letras = [
        caractere
        for caractere in texto.casefold()
        if caractere.isalpha()
    ]

    for indice, caractere in enumerate(letras):
        aparece_mais_de_uma_vez = False

        for outro_indice, outro_caractere in enumerate(letras):
            if indice != outro_indice and caractere == outro_caractere:
                aparece_mais_de_uma_vez = True
                break

        if not aparece_mais_de_uma_vez:
            return caractere

    return None


print(primeiro_caractere_unico("abacabad"))  # c
print(primeiro_caractere_unico("swiss"))  # w
print(primeiro_caractere_unico("aabb"))  # None
print(primeiro_caractere_unico("Aa bB c"))  # c