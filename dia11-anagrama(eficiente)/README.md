# Dia 11 - Anagrama (Eficiente)

## Objetivo

Criar uma função que verifica se duas palavras ou frases são anagramas. Dois textos são anagramas quando contêm as mesmas letras com as mesmas frequências, ainda que estejam em ordens diferentes.

A comparação ignora maiúsculas e minúsculas, espaços, números e pontuação: apenas caracteres reconhecidos como letras por `isalpha()` são considerados.

## Como funciona

A função `anagramas(t1, t2)`:

1. Usa `limpar(texto)` para manter apenas as letras e convertê-las para minúsculas.
2. Compara os comprimentos dos textos limpos. Se forem diferentes, retorna `False` imediatamente.
3. Usa `contar(texto)` para criar um dicionário com a frequência de cada letra.
4. Compara os dois dicionários. Se forem iguais, os textos são anagramas.

Contar quantas vezes cada letra aparece evita procurar repetidamente cada caractere no outro texto, como na versão anterior.

## Exemplos

| Primeiro texto | Segundo texto | Resultado |
|---|---|---|
| `Dormitory` | `Dirty room` | `True` |
| `amor` | `roma` | `True` |
| `aab` | `abb` | `False` |

## Como executar

Com Python 3 instalado, execute no terminal, a partir desta pasta:

```bash
python main.py
```

O programa imprime os resultados dos três exemplos acima.

## Conceitos praticados

- Criação e reutilização de funções.
- Percurso de strings com `for`.
- Normalização de texto com `lower()`.
- Filtragem de caracteres com `isalpha()`.
- Dicionários para contar frequências.
- Comparação de comprimentos e dicionários.
- Retorno de valores booleanos (`True` e `False`).
- Análise da eficiência de algoritmos.

## Eficiência

A contagem percorre cada texto uma vez, e a comparação dos dicionários é feita pelas frequências das letras, em vez de procurar cada letra repetidamente. A contagem e a comparação têm custo médio `O(n + m)`, em que `n` e `m` são os comprimentos dos textos limpos. Os dicionários usam espaço proporcional ao número de letras distintas.

Nota: na implementação atual, `limpar()` constrói cada texto com concatenação (`limpo += c.lower()`). Como strings são imutáveis, essa etapa pode custar mais do que linear em textos longos; uma lista de caracteres seguida de `''.join(...)` evitaria esse custo acumulado.