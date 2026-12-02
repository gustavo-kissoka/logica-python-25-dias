# Dia 10 - Letra Mais Frequente (Eficiente)

## Objetivo

Criar uma funcao que analisa um texto e identifica a letra que aparece mais vezes, contando as ocorrencias em uma unica passagem pelo texto.

## Como funciona

A funcao `letra_mais_frequente(texto)`:

1. Percorre os caracteres do texto convertidos para letras minusculas.
2. Conta em um dicionario apenas os caracteres alfabeticos, ignorando espacos, numeros e pontuacao.
3. Encontra a maior contagem e retorna uma tupla com a letra e a quantidade de ocorrencias.

Se duas ou mais letras tiverem a mesma frequencia maxima, retorna a primeira que aparece no texto. Se o texto nao contiver letras, retorna `(None, 0)`.

## Exemplos

| Texto | Resultado |
|---|---|
| `banana` | `('a', 3)` |
| `Abacate` | `('a', 3)` |
| `a-b! A` | `('a', 2)` |
| `123!?` | `(None, 0)` |

## Como executar

Com Python 3 instalado, execute no terminal:

```bash
python main.py
```

O exemplo definido no arquivo `main.py` usa o texto `banana` e imprime a letra mais frequente e a quantidade de ocorrencias.

## Conceitos praticados

- Funcoes e valores de retorno.
- Percurso de strings com `for`.
- Dicionarios para armazenar contagens.
- Normalizacao de texto com `lower()`.
- Filtragem de caracteres com `isalpha()`.
- Comparacao para encontrar o maior valor.
- Analise de eficiencia de algoritmos.

## Eficiencia

O texto e percorrido uma vez para contar as letras e o dicionario e percorrido uma vez para encontrar a maior contagem. Assim, o tempo de execucao e linear em relacao ao tamanho do texto: `O(n)`. O espaco utilizado e proporcional ao numero de letras distintas: `O(k)`.