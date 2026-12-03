def limpar(texto):
    limpo = ""
    for c in texto:
        if c.isalpha():
            limpo += c.lower()
    return limpo


def contar(texto):
    d = {}
    for letra in texto:
        if letra in d:
            d[letra] += 1
        else:
            d[letra] = 1
    return d


def anagramas(t1, t2):
    t1_limpo = limpar(t1)
    t2_limpo = limpar(t2)

    if len(t1_limpo) != len(t2_limpo):
        return False

    d1 = contar(t1_limpo)
    d2 = contar(t2_limpo)

    return d1 == d2


print(anagramas("Dormitory", "Dirty room"))
print(anagramas("amor", "roma"))
print(anagramas("aab", "abb"))
