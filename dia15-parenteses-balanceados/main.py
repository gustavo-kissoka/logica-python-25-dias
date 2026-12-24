def parenteses_balanceados(texto):
    dl = "".join(
        c
        for c in texto
        if c in "()[]{}"
    )

    while True:
        tamanho_anterior = len(dl)

        dl = dl.replace("()", "")
        dl = dl.replace("[]", "")
        dl = dl.replace("{}", "")

        if len(dl) == tamanho_anterior:
            break

    return len(dl) == 0


print(parenteses_balanceados("()"))  # True
print(parenteses_balanceados("([]{})"))  # True
print(parenteses_balanceados("([)]"))  # False
print(parenteses_balanceados("(("))  # False
print(parenteses_balanceados(")("))  # False
print(parenteses_balanceados("a(b)c"))  # True
print(parenteses_balanceados(""))  # True