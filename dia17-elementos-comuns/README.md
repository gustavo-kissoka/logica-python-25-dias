# Dia 17 - Elementos Comuns

Este projeto encontra os elementos que aparecem em duas listas ao mesmo tempo.

O resultado:

- é uma lista nova;
- não contém elementos repetidos;
- segue a ordem da primeira lista.

## Regras do desafio

- Usar uma função que recebe duas listas.
- Devolver uma lista nova.
- Não repetir elementos no resultado.
- Seguir a ordem da primeira lista.
- Não usar `set()`.
- Não usar dicionários.
- Podem existir loops aninhados.

## Exemplos

| Primeira lista | Segunda lista | Resultado |
|---|---|---|
| `["a", "b", "c"]` | `["b", "c", "d"]` | `["b", "c"]` |
| `["a", "b", "c", "b"]` | `["b", "c", "d"]` | `["b", "c"]` |
| `["x", "y"]` | `["a", "b"]` | `[]` |
| `[]` | `["a"]` | `[]` |
| `["c", "a", "b"]` | `["b", "a"]` | `["a", "b"]` |

## Código

```python
def elementos_comuns(lista1, lista2):
    resultado = []

    for elemento in lista1:
        existe_na_segunda = False

        for outro_elemento in lista2:
            if elemento == outro_elemento:
                existe_na_segunda = True
                break

        if existe_na_segunda:
            ja_existe_no_resultado = False

            for elemento_resultado in resultado:
                if elemento == elemento_resultado:
                    ja_existe_no_resultado = True
                    break

            if not ja_existe_no_resultado:
                resultado.append(elemento)

    return resultado
```

## Explicação detalhada

### 1. Criar a lista de resultado

```python
resultado = []
```

O resultado começa vazio. A função acrescenta elementos apenas quando eles
existem nas duas listas e ainda não foram adicionados.

### 2. Percorrer a primeira lista

```python
for elemento in lista1:
```

Cada elemento da primeira lista é considerado pela ordem em que aparece.

Esta ordem é importante: o resultado deve seguir a primeira lista.

### 3. Procurar na segunda lista

```python
existe_na_segunda = False
```

Antes da procura, assume-se que o elemento não existe na segunda lista.

```python
for outro_elemento in lista2:
    if elemento == outro_elemento:
        existe_na_segunda = True
        break
```

O segundo loop compara o elemento atual com cada elemento da segunda lista.

Quando encontra uma igualdade:

- `existe_na_segunda` passa a `True`;
- `break` termina a procura porque já não é necessário continuar.

### 4. Procurar repetidos no resultado

```python
if existe_na_segunda:
    ja_existe_no_resultado = False
```

Só é necessário verificar repetidos se o elemento existir nas duas listas.

```python
for elemento_resultado in resultado:
    if elemento == elemento_resultado:
        ja_existe_no_resultado = True
        break
```

Este loop verifica se o elemento já foi colocado no resultado.

O `break` termina a procura assim que encontra uma igualdade.

### 5. Adicionar o elemento

```python
if not ja_existe_no_resultado:
    resultado.append(elemento)
```

O elemento é acrescentado somente se:

- existir na segunda lista;
- ainda não estiver no resultado.

### 6. Devolver a lista nova

```python
return resultado
```

A função devolve uma nova lista, sem modificar as listas recebidas.

## Ordem do resultado

O resultado segue a ordem da primeira lista.

Exemplo:

```python
elementos_comuns(["c", "a", "b"], ["b", "a"])
```

Os elementos comuns são `a` e `b`.

Na primeira lista, `a` aparece antes de `b`. Por isso, o resultado é:

```python
["a", "b"]
```

Não é `["b", "a"]`, porque essa seria a ordem da segunda lista.

## Funcionamento passo a passo

Para:

```python
["a", "b", "c", "b"]
["b", "c", "d"]
```

1. `a` não existe na segunda lista.
2. O primeiro `b` existe e ainda não está no resultado.
3. `b` é acrescentado.
4. `c` existe e é acrescentado.
5. O segundo `b` existe, mas já está no resultado.
6. O segundo `b` não é acrescentado novamente.
7. O resultado é `["b", "c"]`.

## Casos especiais

### Primeira lista vazia

```python
elementos_comuns([], ["a"])
# []
```

O loop da primeira lista não é executado.

### Segunda lista vazia

```python
elementos_comuns(["a"], [])
# []
```

Nenhum elemento encontra correspondência na segunda lista.

### Nenhum elemento comum

```python
elementos_comuns(["x", "y"], ["a", "b"])
# []
```

O resultado permanece vazio.

## Complexidade

Para listas com tamanhos `n` e `m`:

- A primeira lista é percorrida uma vez.
- Para cada elemento, a segunda lista pode ser percorrida: `O(n × m)`.
- O resultado pode ser percorrido para detetar repetidos: `O(n²)` no pior caso.

Portanto, a complexidade de tempo desta primeira versão pode ser
`O(n × m + n²)`.

A memória adicional é `O(n)`, porque o resultado pode guardar todos os
elementos da primeira lista.