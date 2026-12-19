def palindromo(texto):
    # limpa o texto
    texto_limpo = "".join(
        c
        for c in texto.casefold()
        if c.isalnum()
    )

    esq = 0
    drt = len(texto_limpo) - 1

    # uma unica passagem

    while esq < drt:
        if texto_limpo[esq] != texto_limpo[drt]:
            return False

        esq += 1
        drt -= 1

    return True


print(palindromo("A base do teto desaba"))  # True

print(palindromo("A man, a plan, a canal: Panama"))  # True
