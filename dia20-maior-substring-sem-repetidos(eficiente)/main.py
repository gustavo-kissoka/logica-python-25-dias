def maior_substring_sem_repetidos(txt):
    ultima_posicao = {}
    inicio_janela = 0
    melhor_inicio = 0
    melhor_comprimento = 0

    for indice, caractere in enumerate(txt):
        if (
            caractere in ultima_posicao
            and ultima_posicao[caractere] >= inicio_janela
        ):
            inicio_janela = ultima_posicao[caractere] + 1

        ultima_posicao[caractere] = indice

        comprimento_janela = indice - inicio_janela + 1
        if comprimento_janela > melhor_comprimento:
            melhor_inicio = inicio_janela
            melhor_comprimento = comprimento_janela

    return txt[melhor_inicio:melhor_inicio + melhor_comprimento]


# testes
print(maior_substring_sem_repetidos("abcabcbb"))
print(maior_substring_sem_repetidos("bbbbb"))
print(maior_substring_sem_repetidos("pwwkew"))
print(maior_substring_sem_repetidos(""))
print(maior_substring_sem_repetidos("abcdef"))
print(maior_substring_sem_repetidos("abba"))
print(maior_substring_sem_repetidos("dvdf"))
print(maior_substring_sem_repetidos(" "))
