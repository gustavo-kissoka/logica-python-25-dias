# Dia 16 - Parênteses Balanceados (versão eficiente)

Este projeto verifica se parênteses `()`, retos `[]` e chavetas `{}` estão
corretamente fechados e na ordem certa.

A versão eficiente usa uma **pilha**. Diferentemente da versão do dia 15, não
usa `replace()` nem loops aninhados.

## Regras do desafio

- Usar uma função que devolva `True` ou `False`.
- Ignorar todos os caracteres que não sejam `(`, `)`, `[`, `]`, `{` ou `}`.
- Usar uma pilha.
- Não usar `replace()`.
- Não usar loops aninhados.

## Exemplos

| Texto | Resultado |
|---|---|
| `"()"` | `True` |
| `"([]{})"` | `True` |
| `"([)]"` | `False` |
| `"(("` | `False` |
| `")("` | `False` |
| `"a(b)c"` | `True` |
| `""` | `True` |
| `"{[()]}"` | `True` |
| `"((((()))))"` | `True` |
| `"("` | `False` |
| `"}{"` | `False` |

## Código

```python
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
```

## Explicação detalhada

### 1. Criar a pilha

```python
pilha = []
```

A pilha guarda os delimitadores de abertura encontrados:

- `(`
- `[`
- `{`

Uma pilha funciona pelo princípio **LIFO**: o último elemento acrescentado é o
primeiro a ser removido.

### 2. Criar o mapa dos pares

```python
pares = {
    ")": "(",
    "]": "[",
    "}": "{",
}
```

Cada chave é um delimitador de fechamento. O valor associado é o delimitador
de abertura correspondente.

Exemplo:

```python
pares[")"]
# "("
```

### 3. Percorrer o texto

```python
for caractere in texto:
```

O loop percorre o texto uma vez, da esquerda para a direita.

### 4. Guardar delimitadores de abertura

```python
if caractere in "([{":
    pilha.append(caractere)
```

Quando o caractere é `(`, `[` ou `{`, ele é acrescentado ao fim da pilha.

### 5. Verificar delimitadores de fechamento

```python
elif caractere in pares:
```

Quando o caractere é `)`, `]` ou `}`, o código verifica se ele corresponde ao
último delimitador de abertura.

### 6. Detetar fechamento inválido

```python
if not pilha or pilha[-1] != pares[caractere]:
    return False
```

Esta condição devolve `False` em dois casos:

- a pilha está vazia: apareceu um fechamento sem abertura;
- o topo da pilha não corresponde ao fechamento atual.

Exemplo:

```text
"([)]"
```

Quando `)` aparece, o topo da pilha é `[`. Como `[` não corresponde a `)`, a
função devolve `False`.

### 7. Remover o par correto

```python
pilha.pop()
```

Quando o fechamento corresponde ao topo da pilha, o delimitador de abertura é
removido.

### 8. Confirmar que a pilha ficou vazia

```python
return len(pilha) == 0
```

Se a pilha estiver vazia, todos os delimitadores foram fechados corretamente.

Se a pilha tiver elementos, existem delimitadores de abertura sem fechamento.

## Funcionamento passo a passo

Para `"{[()]}"`:

1. `{` é colocado na pilha.
2. `[` é colocado na pilha.
3. `(` é colocado na pilha.
4. `)` corresponde ao topo `(` e é removido.
5. `]` corresponde ao topo `[` e é removido.
6. `}` corresponde ao topo `{` e é removido.
7. A pilha fica vazia.
8. A função devolve `True`.

Para `")("`:

1. `)` aparece quando a pilha está vazia.
2. A função devolve `False` imediatamente.

## Casos especiais

### Texto vazio

```python
parenteses_balanceados("")
# True
```

A pilha começa vazia e permanece vazia.

### Apenas texto

```python
parenteses_balanceados("abc")
# True
```

Os caracteres que não são delimitadores são ignorados.

### Abertura sem fechamento

```python
parenteses_balanceados("(")
# False
```

No final, a pilha contém `(`.

### Fechamento sem abertura

```python
parenteses_balanceados("}{")
# False
```

O primeiro `}` aparece com a pilha vazia.

## Diferença entre o dia 15 e o dia 16

### Versão não eficiente - dia 15

O dia 15:

- mantém os delimitadores numa string;
- usa `replace()` para remover pares adjacentes;
- repete até não haver alterações;
- pode fazer várias passagens pela string.

Exemplo:

```python
"({[]})"
```

Pode precisar de várias remoções:

```text
"({[]})"
"({})"
"()"
""
```

### Versão eficiente - dia 16

O dia 16:

- usa uma pilha;
- percorre o texto uma vez;
- compara cada fechamento com o topo da pilha;
- remove o topo quando existe correspondência.

Esta versão evita `replace()` e não usa loops aninhados.

## Complexidade

### Tempo

- O texto é percorrido uma única vez.
- Cada operação na pilha demora tempo constante em média.
- A complexidade é `O(n)`.

### Memória

- A pilha guarda, no máximo, uma entrada por abertura: `O(n)`.
- O dicionário `pares` tem tamanho constante.
- A memória adicional é `O(n)`.