# Dia 20 - Maior Substring sem Repetidos (versão eficiente)

Este projeto encontra a maior substring contígua de um texto em que nenhum
caractere se repete. Usa uma janela deslizante e um dicionário com as posições
mais recentes dos caracteres.

Uma substring é um pedaço seguido do texto original. A função devolve a
substring, não apenas o seu comprimento.

## Regras do desafio

- Devolver a maior substring sem caracteres repetidos.
- Em caso de empate, devolver a primeira substring encontrada.
- Contar todos os caracteres, incluindo espaços.
- Maiúsculas e minúsculas são diferentes.
- Percorrer o texto com um só loop.
- Não usar loops aninhados.
- Não usar `in` para procurar dentro de strings.
- Não construir substrings durante o loop.
- Guardar posições e comprimentos; cortar o texto uma única vez no fim.

## Exemplos

| Texto | Resultado |
|---|---|
| `"abcabcbb"` | `"abc"` |
| `"bbbbb"` | `"b"` |
| `"pwwkew"` | `"wke"` |
| `""` | `""` |
| `"abcdef"` | `"abcdef"` |
| `"abba"` | `"ab"` |
| `"dvdf"` | `"vdf"` |
| `" "` | `" "` |

Em `"abba"`, tanto `"ab"` como `"ba"` têm o comprimento máximo. Como a
substring `"ab"` aparece primeiro, é ela que a função devolve.

## Código

```python
def maior_substring_sem_repetidos(texto):
    ultima_posicao = {}
    inicio_janela = 0
    melhor_inicio = 0
    melhor_comprimento = 0

    for indice, caractere in enumerate(texto):
        if (
            caractere in ultima_posicao
            and ultima_posicao[caractere] >= inicio_janela
        ):
            inicio_janela = ultima_posicao[caractere] + 1

        ultima_posicao[caractere] = indice

        comprimento_janela = indice - inicio_janela + 1
        if comprimento_janela > melhor_comprimento:
            melhor_inicio = inicio_janela
            melhor_comprimento = comprimento_janela

    return texto[melhor_inicio:melhor_inicio + melhor_comprimento]
```

## Explicação

### 1. Dicionário das últimas posições

```python
ultima_posicao = {}
```

O dicionário guarda cada caractere como chave e a posição em que apareceu mais
recentemente como valor.

Por exemplo, depois de percorrer `"abca"`, o dicionário contém as últimas
posições de `a`, `b` e `c`. A posição guardada para `a` é a da segunda
ocorrência.

### 2. Limites da janela e da melhor substring

```python
inicio_janela = 0
melhor_inicio = 0
melhor_comprimento = 0
```

- `inicio_janela` é o índice inicial da janela atual sem repetições.
- `melhor_inicio` guarda o início da maior janela encontrada.
- `melhor_comprimento` guarda o comprimento dessa janela.

Os dois últimos valores são números: durante o loop, o código não cria
substrings.

### 3. Percorrer o texto uma vez

```python
for indice, caractere in enumerate(texto):
```

`enumerate()` fornece o índice e o caractere atual. Este é o único loop
explícito do algoritmo.

### 4. Avançar a janela quando há repetição

```python
if (
    caractere in ultima_posicao
    and ultima_posicao[caractere] >= inicio_janela
):
    inicio_janela = ultima_posicao[caractere] + 1
```

`caractere in ultima_posicao` verifica se o caractere é uma chave do
dicionário; não procura dentro de uma string.

Se o caractere já estiver no dicionário **e** a sua ocorrência anterior estiver
dentro da janela atual, a janela avança para a posição depois dessa ocorrência.
Assim, a janela volta a não ter caracteres repetidos.

A verificação `ultima_posicao[caractere] >= inicio_janela` é importante:
caracteres que ocorreram antes da janela atual não causam uma nova repetição
dentro dela.

### 5. Atualizar a última posição do caractere

```python
ultima_posicao[caractere] = indice
```

O dicionário passa a guardar a posição atual, para poder detetar ocorrências
futuras.

### 6. Atualizar o melhor resultado

```python
comprimento_janela = indice - inicio_janela + 1
if comprimento_janela > melhor_comprimento:
    melhor_inicio = inicio_janela
    melhor_comprimento = comprimento_janela
```

O comprimento da janela é calculado a partir dos índices.

O código atualiza a melhor resposta apenas quando encontra uma janela
**maior**, usando `>` em vez de `>=`. Por isso, uma substring posterior de
igual comprimento não substitui a primeira.

### 7. Cortar o texto uma vez

```python
return texto[melhor_inicio:melhor_inicio + melhor_comprimento]
```

Só depois do loop é criada a substring devolvida. O corte usa o início guardado
e o comprimento máximo encontrado.

## Exemplo: `"abba"`

1. A janela começa com `"a"`.
2. `b` é diferente de `a`, então a janela passa a `"ab"`.
3. O segundo `b` repete um caractere que ainda está na janela. A janela avança
   para depois do primeiro `b`.
4. O último `a` já está antes do início atual da janela, por isso não provoca
   outro avanço.
5. `"ab"` e `"ba"` têm comprimento 2. Como o melhor resultado só é atualizado
   para comprimentos maiores, mantém-se `"ab"`.

## Diferença em relação ao dia 19

### Dia 19 - primeira versão

No dia 19, cada posição do texto podia iniciar uma nova procura. O algoritmo
voltava a ler caracteres e verificava repetições dentro de strings temporárias.
Isso podia repetir muito trabalho e, devido às procuras e concatenações, chegar
a `O(n³)` no pior caso.

### Dia 20 - janela deslizante

No dia 20:

- cada caractere é processado uma vez pelo único loop;
- o dicionário permite consultar rapidamente a última posição de um caractere;
- a janela só avança, nunca volta para trás;
- durante o loop são guardados índices e comprimentos, não substrings;
- o texto é cortado uma única vez, no retorno.

## Complexidade

- **Tempo médio:** `O(n)`, para um texto de comprimento `n`, assumindo acessos
  médios de tempo constante ao dicionário.
- **Memória:** `O(min(n, k))`, onde `k` é o número de caracteres distintos que
  podem aparecer no texto; no pior caso, `O(n)`.

## Restrições cumpridas

- Usa janela deslizante e um dicionário.
- Tem um único loop e nenhum loop aninhado.
- Não usa `in` para procurar em strings; a verificação de pertença é feita no
  dicionário.
- Não constrói substrings durante o loop.
- Corta o texto uma única vez, no fim.
- Mantém a primeira substring quando há empate.