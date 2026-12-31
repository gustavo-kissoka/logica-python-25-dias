def maior_substring_sem_repetidos(texto):
    maior_substring = ""

    for inicio in range(len(texto)):
        substring_atual = ""

        for indice in range(inicio, len(texto)):
            caractere = texto[indice]

            if caractere in substring_atual:
                break

            substring_atual += caractere

            if len(substring_atual) > len(maior_substring):
                maior_substring = substring_atual

    return maior_substring

# TESTES
print(maior_substring_sem_repetidos("abcabcbb"))  # abc
print(maior_substring_sem_repetidos("bbbbb"))  # b
print(maior_substring_sem_repetidos("pwwkew"))  # wke
print(maior_substring_sem_repetidos(""))  # ""
print(maior_substring_sem_repetidos("abcdef"))  # abcdef