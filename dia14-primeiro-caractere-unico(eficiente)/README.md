# Dia 14 - Primeiro Caractere Único (versão eficiente)

Este projeto encontra o primeiro caractere que aparece apenas uma vez num texto,
utilizando um dicionário para contar as ocorrências.

## Regras do desafio

- Usar uma função que devolva o caractere único ou `None`.
- Considerar apenas letras.
- Ignorar diferenças entre maiúsculas e minúsculas.
- Usar um dicionário para guardar as contagens.
- Não usar loops aninhados.
- Não usar `Counter`.

## Exemplos

| Texto | Resultado |
|---|---|
| `"abacabad"` | `"c"` |
| `"swiss"` | `"w"` |
| `"aabb"` | `None` |
| `"Aa bB c"` | `"c"` |
| `""` | `None` |
| `"a"` | `"a"` |


## Explicação detalhada

### 1. Filtrar apenas as letras

```python
letras = [
    caractere
    for caractere in texto.casefold()
    if caractere.isalpha()
]
```

Esta parte cria uma lista chamada `letras` contendo apenas letras.

#### `texto.casefold()`

Converte o texto para uma forma minúscula.

Exemplo:

```python
"Aa bB c".casefold()
# "aa bb c"
```

Assim, `A` e `a` são tratados como o mesmo caractere.

#### `for caractere in texto.casefold()`

Percorre o texto convertido, um caractere de cada vez.

#### `if caractere.isalpha()`

Mantém apenas letras. Espaços, números, pontuação e outros símbolos são
descartados.

Para `"Aa bB c"`, a lista criada é:

```python
["a", "a", "b", "b", "c"]
```

### 2. Criar o dicionário de contagens

```python
contagens = {}
```

Este dicionário guarda quantas vezes cada letra aparece.

Cada chave será uma letra e cada valor será a quantidade de ocorrências.

Exemplo:

```python
{
    "a": 2,
    "b": 2,
    "c": 1
}
```

### 3. Contar as ocorrências

```python
for caractere in letras:
    contagens[caractere] = contagens.get(caractere, 0) + 1
```

Este loop percorre a lista `letras` uma vez.

Para cada caractere:

1. `contagens.get(caractere, 0)` procura a contagem atual.
2. Se a letra ainda não existir, devolve `0`.
3. Soma `1` à contagem.
4. Guarda o novo valor no dicionário.

Exemplo para o primeiro `a`:

```python
contagens.get("a", 0) + 1
# 0 + 1
# 1
```

No segundo `a`, o valor atual é `1`, portanto:

```python
1 + 1
# 2
```

### 4. Encontrar o primeiro caractere único

```python
for caractere in letras:
    if contagens[caractere] == 1:
        return caractere
```

Este segundo loop percorre novamente a lista `letras`, na mesma ordem original.

Para cada letra, o código consulta o dicionário:

- Se a contagem for `1`, o caractere aparece apenas uma vez.
- A função devolve imediatamente esse caractere.
- Como a lista mantém a ordem original, o resultado é o primeiro único.

### 5. Devolver `None`

```python
return None
```

Se nenhum caractere tiver contagem `1`, a função devolve `None`.

## Funcionamento passo a passo

Para `"abacabad"`:

1. A lista criada é:

   ```text
   a b a c a b a d
   ```

2. O dicionário de contagens fica:

   ```python
   {
       "a": 4,
       "b": 2,
       "c": 1,
       "d": 1
   }
   ```

3. O segundo loop verifica a lista na ordem original.
4. `a` e `b` têm contagem maior que `1`.
5. `c` tem contagem `1`.
6. A função devolve `"c"`.

## Casos especiais

### Texto vazio

```python
primeiro_caractere_unico("")
# None
```

A lista `letras` fica vazia. Os loops não são executados e o resultado é
`None`.

### Uma única letra

```python
primeiro_caractere_unico("a")
# "a"
```

A letra aparece uma vez, portanto a contagem é `1`.

### Maiúsculas e minúsculas

```python
primeiro_caractere_unico("Aa")
# None
```

`A` e `a` são tratados como a mesma letra. Como a contagem é `2`, não existe
um caractere único.

### Espaços e pontuação

```python
primeiro_caractere_unico("A! b?")
# "a"
```

Os símbolos são ignorados e apenas as letras são contabilizadas.

## Eficiência

O algoritmo faz duas passagens pela lista `letras`.

### Tempo

- A filtragem percorre o texto uma vez: `O(n)`.
- O primeiro loop conta as letras: `O(n)`.
- O segundo loop procura o primeiro único: `O(n)`.
- O tempo total é `O(n)`.

Cada acesso ao dicionário é considerado uma operação média de tempo constante.

### Memória

- A lista `letras` ocupa `O(n)`.
- O dicionário guarda, no máximo, uma entrada por letra diferente: `O(n)`.
- A memória total é `O(n)`.

## Diferença da versão anterior

A versão do dia 13 compara cada caractere com todos os outros usando loops
aninhados.

Nesta versão:

- Cada letra é contada uma vez.
- O dicionário guarda a quantidade de ocorrências.
- O código não usa loops aninhados.
- O tempo passa de `O(n²)` para `O(n)`.