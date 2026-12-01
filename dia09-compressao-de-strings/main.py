def compressaoDeString(texto):
    if texto == "":
        return ""

    result = []
    contador = 1

    for i in range(1, len(texto)):
        if texto[i] == texto[i - 1]:
            contador += 1
        else:
            result.append(texto[i - 1] + str(contador))
            contador = 1

    result.append(texto[-1] + str(contador))

    return "".join(result)


# main
texto = "aabbccaa"

print(compressaoDeString(texto))
