# Dia 18 - Elementos Comuns (versão eficiente)

Este projeto encontra os elementos que aparecem nas duas listas. Usa conjuntos
(`set`) para testar rapidamente se um elemento está na segunda lista e para
evitar adicioná-lo mais de uma vez ao resultado.

O resultado é uma lista nova, sem repetidos, que mantém a ordem da primeira
lista.

## Regras do desafio

- A função recebe duas listas e devolve uma lista.
- O resultado não contém elementos repetidos.
- A ordem do resultado segue a primeira lista.
- Usar `set`.
- Fazer apenas um loop explícito, percorrendo a primeira lista.
- Não usar `&` nem `intersection()`.

## Exemplos

| Primeira lista | Segunda lista | Resultado |
|---|---|---|
| `["a", "b", "c"]` | `["b", "c", "d"]` | `["b", "c"]` |
| `["a", "b", "c", "b"]` | `["b", "c", "d"]` | `["b", "c"]` |
| `["x", "y"]` | `["a", "b"]` | `[]` |
| `[]` | `["a"]` | `[]` |
| `["c", "a", "b"]` | `["b", "a"]` | `["a", "b"]` |
| `["a"]` | `["a", "a"]` | `["a"]` |

## Código

```python
def elementos_comuns(lista1, lista2):
    elementos_da_segunda = set(lista2)
    ja_adicionados = set()
    resultado = []

    for elemento in lista1:
        if elemento in elementos_da_segunda and elemento not in ja_adicionados:
            resultado.append(elemento)
            ja_adicionados.add(elemento)

    return resultado
```

## Como funciona

### 1. Preparar um conjunto da segunda lista

```python
elementos_da_segunda = set(lista2)
```

O conjunto guarda os elementos da segunda lista sem duplicados. A principal
vantagem aqui é a rapidez média dos testes de pertença (`elemento in conjunto`),
em comparação com procurar o elemento percorrendo uma lista.

### 2. Preparar o conjunto de elementos já adicionados

```python
ja_adicionados = set()
```

Este conjunto regista os elementos comuns que já foram acrescentados ao
resultado. Assim, mesmo que um elemento apareça várias vezes em `lista1`, só é
adicionado uma vez.

### 3. Percorrer a primeira lista uma única vez

```python
for elemento in lista1:
```

Percorrer a primeira lista preserva a sua ordem no resultado. Para cada
elemento, a condição verifica:

```python
if elemento in elementos_da_segunda and elemento not in ja_adicionados:
```

- `elemento in elementos_da_segunda`: o elemento também existe na segunda
  lista;
- `elemento not in ja_adicionados`: ainda não foi acrescentado ao resultado.

Quando ambas as condições são verdadeiras, o elemento é adicionado à lista e
marcado no conjunto:

```python
resultado.append(elemento)
ja_adicionados.add(elemento)
```

### 4. Devolver a lista

```python
return resultado
```

O conjunto é usado para pesquisas rápidas, mas a função devolve uma lista, como
pedido. A lista original não é alterada.

## Porque o resultado mantém a ordem

O código percorre `lista1` da esquerda para a direita e só adiciona elementos
nesse percurso. A ordem interna dos conjuntos não é usada para construir a
resposta.

Por exemplo:

```python
elementos_comuns(["c", "a", "b"], ["b", "a"])
# ["a", "b"]
```

`c` não está na segunda lista. Entre os elementos comuns, `a` aparece antes de
`b` na primeira lista, por isso o resultado é `["a", "b"]`.

## Diferença em relação ao dia 17

### Dia 17

A versão inicial procura correspondências percorrendo a segunda lista e também
percorre o resultado para evitar duplicados. Isso usa loops aninhados e pode
precisar de muitas comparações para listas grandes.

### Dia 18

Esta versão:

- transforma a segunda lista num conjunto para pesquisar pertença rapidamente;
- usa outro conjunto para detetar elementos já adicionados;
- percorre explicitamente a primeira lista apenas uma vez;
- não usa `&` nem `intersection()`.

As operações de pertença em conjuntos são, em média, `O(1)`. Por isso, a
complexidade temporal média é `O(n + m)`, sendo `n` e `m` os tamanhos das listas.
No pior caso teórico, pesquisas num conjunto podem ser mais lentas devido a
colisões.

## Complexidade

- Tempo médio: `O(n + m)` — criar o conjunto da segunda lista e percorrer a
  primeira;
- Memória: `O(m + n)` no pior caso, para os conjuntos e a lista de resultado.

## Observação

Os elementos das listas precisam de ser hashable para poderem ser guardados num
`set`. Strings e números, usados habitualmente neste exercício, são hashable.

## Testes

Ao executar `main.py`, os exemplos imprimem:

```text
['b', 'c']
['b', 'c']
[]
[]
['a', 'b']
['a']
```