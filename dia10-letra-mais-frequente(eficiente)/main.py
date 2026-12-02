def letra_mais_frequente(texto):
    letras = {}

    for letra in texto.lower():
        if letra.isalpha():
            if letra in letras:
                letras[letra] += 1
            else:
                letras[letra] = 1

    maior_quantidade = 0
    chave_maior = None
    for chave, qtd in letras.items():
        if qtd > maior_quantidade:
            maior_quantidade = qtd
            chave_maior = chave
    return chave_maior, maior_quantidade


# testes
# texto = "ab cd ef gh"
texto = "banana"
chv, v = letra_mais_frequente(texto)
print(f"Letra com mais frequência: {chv} apareceu {v} vezes")
