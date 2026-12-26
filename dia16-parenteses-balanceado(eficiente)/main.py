def parenteses_balanceados(texto):
    pilha = []
    pares = {
        ")": "(",
        "]": "[",
        "}": "{",
    }

    for caractere in texto:
        if caractere in "([{":
            pilha.append(caractere)
        elif caractere in pares:
            if not pilha or pilha[-1] != pares[caractere]:
                return False
            pilha.pop()

    return len(pilha) == 0


# teste
print(parenteses_balanceados("()"))  # True
print(parenteses_balanceados("([]{})"))  # True
print(parenteses_balanceados("([)]"))  # False
print(parenteses_balanceados("(("))  # False
print(parenteses_balanceados(")("))  # False
print(parenteses_balanceados("a(b)c"))  # True
print(parenteses_balanceados(""))  # True
print(parenteses_balanceados("{[()]}"))  # True
print(parenteses_balanceados("((((()))))"))  # True
print(parenteses_balanceados("("))  # False
print(parenteses_balanceados("}{"))  # False
