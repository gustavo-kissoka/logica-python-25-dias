# Dia 19 - Maior Substring sem Repetidos

Este desafio encontra a maior substring contígua de um texto em que nenhum
caractere se repete.

Uma substring é um pedaço seguido do texto original. A função devolve a
substring, não apenas o seu comprimento.

## Regras do desafio

- Devolver a maior substring sem caracteres repetidos.
- Em caso de empate, devolver a primeira substring encontrada.
- Contar todos os caracteres, incluindo espaços.
- Maiúsculas e minúsculas são diferentes.
- Usar loops aninhados nesta primeira versão.
- Não usar `set` nem dicionários; apenas strings.

## Exemplos

| Texto | Resultado |
|---|---|
| `"abcabcbb"` | `"abc"` |
| `"bbbbb"` | `"b"` |
| `"pwwkew"` | `"wke"` |
| `""` | `""` |
| `"abcdef"` | `"abcdef"` |

> Para `"pwwkew"`, tanto `"wke"` como `"kew"` têm comprimento 3. Esta versão
> percorre as posições da esquerda para a direita e mantém a primeira substring
> de comprimento máximo que encontra: `"pw"` tem comprimento 2, e depois `"wke"`
> também tem comprimento 3. Portanto, o resultado correto é `"wke"`.

## Código

```python
def maior_substring_sem_repetidos(texto):
    maior_substring = ""

    for inicio in range(len(texto)):
        substring_atual = ""

        for indice in range(inicio, len(texto)):
            caractere = texto[indice]

            if caractere in substring_atual:
                break

            substring_atual += caractere

            if len(substring_atual) > len(maior_substring):
                maior_substring = substring_atual

    return maior_substring
```

## Explicação passo a passo

### 1. Guardar a melhor substring

```python
maior_substring = ""
```

No início ainda não foi encontrada nenhuma substring. A variável começa vazia.

### 2. Experimentar cada posição como início

```python
for inicio in range(len(texto)):
```

O primeiro loop escolhe cada posição do texto como ponto de partida para uma
substring.

### 3. Começar uma substring nova

```python
substring_atual = ""
```

Para cada posição inicial, a substring atual começa vazia.

### 4. Avançar a partir dessa posição

```python
for indice in range(inicio, len(texto)):
    caractere = texto[indice]
```

O segundo loop percorre o texto desde a posição inicial, um caractere de cada
vez.

### 5. Parar quando encontrar um repetido

```python
if caractere in substring_atual:
    break
```

Se o caractere já estiver na substring atual, acrescentá-lo criaria uma
repetição. O loop interno termina e o próximo início é testado.

### 6. Acrescentar o caractere

```python
substring_atual += caractere
```

Se o caractere ainda não apareceu, ele é acrescentado à substring atual.

Espaços e maiúsculas são tratados como quaisquer outros caracteres: por
exemplo, `"a"` e `"A"` são diferentes.

### 7. Atualizar a maior substring

```python
if len(substring_atual) > len(maior_substring):
    maior_substring = substring_atual
```

Se a substring atual for maior que a melhor encontrada até então, passa a ser a
nova resposta.

É usada a comparação `>` e não `>=`. Assim, uma substring posterior com o mesmo
comprimento não substitui a primeira, preservando o primeiro resultado em caso
de empate.

### 8. Devolver o resultado

```python
return maior_substring
```

Depois de testar todos os inícios possíveis, a função devolve a maior substring
sem repetidos.

## Exemplo: `"abcabcbb"`

1. Começando no primeiro `a`, a substring cresce para `"a"`, `"ab"` e `"abc"`.
2. O próximo `a` já está em `"abc"`, então essa tentativa para.
3. Os inícios seguintes encontram substrings menores, como `"bca"` e `"cab"`.
4. Como têm o mesmo comprimento que `"abc"`, não substituem a primeira.
5. O resultado é `"abc"`.

## Casos especiais

### Texto vazio

```python
maior_substring_sem_repetidos("")
# ""
```

Não há posições para percorrer e a função devolve a string vazia inicial.

### Todos os caracteres iguais

```python
maior_substring_sem_repetidos("bbbbb")
# "b"
```

Cada tentativa para ao encontrar a segunda ocorrência de `b`.

### Texto sem repetidos

```python
maior_substring_sem_repetidos("abcdef")
# "abcdef"
```

Todos os caracteres podem ser acrescentados à mesma substring.

## Complexidade

O loop externo escolhe até `n` posições de início. Para cada posição, o loop
interno pode percorrer até `n` caracteres. Como procurar um caractere numa
string e concatenar strings também podem custar tempo proporcional ao seu
tamanho, o pior caso desta implementação pode chegar a `O(n³)`.

A memória usada pelas strings temporárias é proporcional ao comprimento do
texto: `O(n)`.

Esta versão privilegia a lógica explícita do desafio. Uma versão posterior pode
usar estruturas de dados para acelerar as verificações.