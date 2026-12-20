# Dia 13 - Primeiro Caractere Único

Este projeto encontra o primeiro caractere que aparece apenas uma vez num texto.

## Regras do desafio

- Usar uma função que devolve o caractere único ou `None`.
- Considerar apenas letras.
- Ignorar maiúsculas e minúsculas.
- Não usar dicionários.
- Não usar matemática.
- Podem existir loops aninhados.

## Exemplos

| Texto | Resultado |
|---|---|
| `"abacabad"` | `"c"` |
| `"swiss"` | `"w"` |
| `"aabb"` | `None` |
| `"Aa bB c"` | `"c"` |

## Explicação detalhada

### 1. Filtrar apenas letras

```python
letras = [
    caractere
    for caractere in texto.casefold()
    if caractere.isalpha()
]
```

Esta parte cria uma lista chamada `letras`.

#### `texto.casefold()`

Converte o texto para letras minúsculas.

Exemplo:

```python
"Aa bB c".casefold()
# "aa bb c"
```

Usar `casefold()` permite tratar maiúsculas e minúsculas como o mesmo
caractere.

#### `for caractere in texto.casefold()`

Percorre o texto convertido, um caractere de cada vez.

#### `if caractere.isalpha()`

Mantém apenas letras. Espaços, números, pontuação e outros símbolos são
descartados.

No exemplo `"Aa bB c"`, a lista criada é:

```python
["a", "a", "b", "b", "c"]
```

### 2. Percorrer cada caractere

```python
for indice, caractere in enumerate(letras):
```

Este loop percorre a lista `letras`.

- `indice` é a posição atual.
- `caractere` é a letra nessa posição.

O `enumerate()` permite saber em que posição cada letra aparece.

### 3. Preparar a verificação

```python
aparece_mais_de_uma_vez = False
```

Antes de verificar cada letra, assume-se que ela aparece apenas uma vez.

O valor muda para `True` se outra letra igual for encontrada.

### 4. Procurar uma ocorrência igual

```python
for outro_indice, outro_caractere in enumerate(letras):
```

Este segundo loop percorre novamente a lista `letras`.

Ele compara o caractere atual com todos os outros caracteres da lista.

### 5. Comparar posições e caracteres

```python
if indice != outro_indice and caractere == outro_caractere:
```

A condição possui duas partes:

- `indice != outro_indice`: garante que não estamos comparando o caractere com
  ele próprio.
- `caractere == outro_caractere`: verifica se os caracteres são iguais.

Se ambas as partes forem verdadeiras, o caractere aparece mais do que uma vez.

### 6. Marcar a repetição

```python
aparece_mais_de_uma_vez = True
break
```

Quando uma segunda ocorrência é encontrada:

- a variável passa a ser `True`;
- `break` termina o segundo loop, porque já não é necessário continuar a
  procurar.

### 7. Devolver o primeiro único

```python
if not aparece_mais_de_uma_vez:
    return caractere
```

Se o caractere não tiver sido marcado como repetido, ele é o primeiro
caractere único.

A função devolve esse caractere imediatamente.

### 8. Devolver `None`

```python
return None
```

Se todos os caracteres forem repetidos, o loop principal termina e a função
devolve `None`.

## Funcionamento passo a passo

Para `"abacabad"`:

1. O texto é convertido para minúsculas.
2. A lista criada contém:

   ```text
   a b a c a b a d
   ```

3. O primeiro `a` é comparado com os outros caracteres e aparece novamente.
4. O `b` também aparece novamente.
5. O `c` não encontra outra ocorrência igual.
6. A função devolve `"c"`.

Para `"aabb"`:

1. O `a` aparece duas vezes.
2. O `b` aparece duas vezes.
3. Nenhum caractere é único.
4. A função devolve `None`.

## Casos especiais

### Texto vazio

```python
primeiro_caractere_unico("")
# None
```

A lista de letras fica vazia e a função devolve `None`.

### Só espaços ou pontuação

```python
primeiro_caractere_unico("?! ")
# None
```

Depois do filtro, não sobra nenhuma letra.

### Maiúsculas

```python
primeiro_caractere_unico("Aa")
# None
```

`A` e `a` são tratados como o mesmo caractere. Como aparecem duas vezes, não
há um resultado único.

## Complexidade

### Tempo

Para uma lista com `n` letras:

- O filtro percorre o texto uma vez: `O(n)`.
- Cada letra pode ser comparada com todas as outras letras.
- O algoritmo utiliza loops aninhados.

Portanto, a complexidade de tempo é `O(n²)`.

### Memória

O código guarda uma lista com as letras:

- Complexidade de memória: `O(n)`.

## Restrições cumpridas

- Não usa dicionários.
- Não usa matemática.
- Usa loops aninhados.
- Ignora espaços, pontuação e outros símbolos.
- Ignora diferenças entre maiúsculas e minúsculas.
- Devolve o primeiro caractere único.
- Devolve `None` quando não existe nenhum.