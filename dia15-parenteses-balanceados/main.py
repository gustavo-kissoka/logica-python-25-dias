def parenteses_balanceados(texto):
    delimitadores = "".join(
        c
        for c in texto
        if c in "()[]{}"
    )

    while True:
        tamanho_anterior = len(delimitadores)

        delimitadores = delimitadores.replace("()", "")
        delimitadores = delimitadores.replace("[]", "")
        delimitadores = delimitadores.replace("{}", "")

        if len(delimitadores) == tamanho_anterior:
            break

    return len(delimitadores) == 0


print(parenteses_balanceados("()"))  # True
print(parenteses_balanceados("([]{})"))  # True
print(parenteses_balanceados("([)]"))  # False
print(parenteses_balanceados("(("))  # False
print(parenteses_balanceados(")("))  # False
print(parenteses_balanceados("a(b)c"))  # True
print(parenteses_balanceados(""))  # True
