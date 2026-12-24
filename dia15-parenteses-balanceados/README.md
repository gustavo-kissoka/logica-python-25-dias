# Dia 15 - Parênteses balanceados

Este projeto verifica se parênteses `()`, retos `[]` e chavetas `{}` estão
corretamente fechados e na ordem certa.

## Regras do desafio

- Usar uma função que devolva `True` ou `False`.
- Considerar apenas `()`, `[]` e `{}`.
- Ignorar qualquer outro caractere.
- Não usar uma lista como pilha.
- Usar `replace()` para remover pares adjacentes.

## Exemplos

| Texto | Resultado |
|---|---|
| `"()"` | `True` |
| `"([]{})"` | `True` |
| `"([)]"` | `False` |
| `"(("` | `False` |
| ")(" | `False` |
| `"a(b)c"` | `True` |
| `""` | `True` |

## Código

```python
def parenteses_balanceados(texto):
    delimitadores = "".join(
        caractere
        for caractere in texto
        if caractere in "()[]{}"
    )

    while True:
        tamanho_anterior = len(delimitadores)

        delimitadores = delimitadores.replace("()", "")
        delimitadores = delimitadores.replace("[]", "")
        delimitadores = delimitadores.replace("{}", "")

        if len(delimitadores) == tamanho_anterior:
            break

    return len(delimitadores) == 0
```

## Explicação detalhada

### 1. Manter apenas delimitadores

```python
delimitadores = "".join(
    caractere
    for caractere in texto
    if caractere in "()[]{}"
)
```

Esta parte percorre o texto e mantém apenas:

- parênteses: `(` e `)`;
- retos: `[` e `]`;
- chavetas: `{` e `}`.

O `join()` junta os caracteres aprovados numa nova string.

Exemplo:

```python
"a(b)c"
```

fica:

```text
"()"
```

### 2. Guardar o tamanho anterior

```python
tamanho_anterior = len(delimitadores)
```

Antes de tentar remover pares, o código guarda o comprimento atual da string.

Esse valor permite descobrir se alguma alteração aconteceu durante a passagem.

### 3. Remover pares adjacentes

```python
delimitadores = delimitadores.replace("()", "")
delimitadores = delimitadores.replace("[]", "")
delimitadores = delimitadores.replace("{}", "")
```

Cada `replace()` procura um par correto e remove todas as suas ocorrências.

Exemplos:

```python
"(())".replace("()", "")
# "()"

"[]{}".replace("[]", "")
# "{}"
```

### 4. Repetir enquanto houver alterações

```python
if len(delimitadores) == tamanho_anterior:
    break
```

Se o comprimento não mudou, não existem pares adjacentes para remover.

O loop termina.

Se o comprimento mudou, o loop repete e procura novos pares que tenham ficado
adjacentes após as remoções.

Exemplo para `"({[]})"`:

```text
"({[]})"
"({})"
"()"
""
```

### 5. Confirmar o resultado

```python
return len(delimitadores) == 0
```

Se a string ficou vazia, todos os delimitadores foram fechados corretamente.

Se sobra algum caractere, existem delimitadores sem correspondência ou fechados
pela ordem errada.

## Funcionamento passo a passo

Para `"([]{})"`:

1. O texto já contém apenas delimitadores.
2. `()` é removido.
3. `[]` é removido.
4. `{}` é removido.
5. A string fica vazia.
6. A função devolve `True`.

Para `"([)]"`:

1. Não existe `()` nem `[]` adjacente.
2. Nenhum par pode ser removido.
3. A string continua `"([)]"`.
4. A função devolve `False`.

## Casos especiais

### Texto vazio

```python
parenteses_balanceados("")
# True
```

Não existem delimitadores, portanto a string está balanceada.

### Apenas texto

```python
parenteses_balanceados("abc")
# True
```

Todos os caracteres são ignorados e a string de delimitadores fica vazia.

### Fechar antes de abrir

```python
parenteses_balanceados(")(")
# False
```

Não existem pares adjacentes corretos e sobra conteúdo após a tentativa de
remoção.

## Complexidade

### Tempo

A função pode repetir a remoção várias vezes.

Cada passagem usa três operações `replace()`. Em cada operação, o Python
procura pares na string.

No pior caso, a complexidade pode ser `O(n²)`, porque a string pode precisar
de várias passagens para remover pares internos.

### Memória

- `delimitadores` guarda uma nova string com os caracteres válidos: `O(n)`.
- Cada `replace()` cria uma nova string.
- A memória adicional é `O(n)`.
