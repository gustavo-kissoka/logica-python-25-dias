# Dia 12 - Palíndromo eficiente

Este projeto verifica se um texto é um palíndromo usando dois ponteiros.

Um palíndromo é um texto que permanece igual quando lido da esquerda para a
direita ou da direita para a esquerda.

## Regras do desafio

- Ignorar espaços, pontuação e diferenças entre maiúsculas e minúsculas.
- Criar uma função que devolva `True` ou `False`.
- Limpar o texto antes de compará-lo.
- Não usar `[::-1]`.
- Não usar `reversed()`.
- Não criar uma versão invertida do texto.
- Fazer uma única passagem na comparação.
- Não usar loops aninhados.

## Explicação detalhada

### 1. Função `palindromo(texto)`

```python
def palindromo(texto):
```

A função recebe uma variável chamada `texto`, que deve conter uma string. Ela
devolve:

- `True`, quando o texto é um palíndromo;
- `False`, quando o texto não é um palíndromo.

### 2. Limpeza do texto

```python
texto_limpo = "".join(
    c
    for c in texto.casefold()
    if c.isalnum()
)
```

Esta parte cria uma nova string contendo apenas os caracteres úteis.

#### `texto.casefold()`

Converte o texto para uma forma minúscula. O `casefold()` é usado em vez de
`lower()` porque funciona melhor com algumas letras Unicode.

Exemplo:

```python
"A BASE".casefold()
# "a base"
```

#### `for c in texto.casefold()`

Percorre cada caractere da string já convertida. A variável `c` representa um
caractere por vez.

#### `if c.isalnum()`

Mantém apenas caracteres alfanuméricos:

- letras;
- números.

Espaços, vírgulas, pontos, hífens e outros símbolos são descartados.

Exemplo:

```python
"A base do teto desaba".casefold()
# "a base do teto desaba"
```

Depois da limpeza:

```text
"abasedotetodesaba"
```

#### `"".join(...)`

Junta todos os caracteres aprovados pela condição `isalnum()` numa única string,
sem espaços entre eles.

### 3. Criação dos dois ponteiros

```python
esq = 0
drt = len(texto_limpo) - 1
```

- `esq` aponta para o primeiro caractere.
- `drt` aponta para o último caractere.
- `len(texto_limpo) - 1` é o índice do último caractere.

Exemplo para `"abasedotetodesaba"`:

```text
índice: 0 1 2 3 4 5 6 7 8 9 ...
texto:  a b a s e d o t e t o ...
        ↑                   ↑
       esq                 drt
```

### 4. Comparação com dois ponteiros

```python
while esq < drt:
```

O loop continua enquanto o ponteiro esquerdo está antes do ponteiro direito.

Quando os ponteiros se encontram ou se cruzam, todos os pares úteis já foram
comparados.

### 5. Verificação dos caracteres

```python
if texto_limpo[esq] != texto_limpo[drt]:
    return False
```

O código compara o caractere da esquerda com o caractere da direita.

Se forem diferentes, o texto não pode ser um palíndromo. A função termina
imediatamente e devolve `False`.

### 6. Aproximação dos ponteiros

```python
esq += 1
drt -= 1
```

Quando os caracteres são iguais:

- `esq` avança uma posição para a direita;
- `drt` recua uma posição para a esquerda.

Assim, o próximo par de caracteres é comparado.

### 7. Resultado final

```python
return True
```

Se o loop terminar sem encontrar diferenças, todos os pares eram iguais. A
função devolve `True`.

## Exemplos

```python
print(palindromo("A base do teto desaba"))
# True

print(palindromo("A man, a plan, a canal: Panama"))
# True
```

No primeiro exemplo, os espaços são ignorados e os caracteres são iguais quando
comparados pelas extremidades.

No segundo exemplo, os espaços e a pontuação são ignorados. Depois da limpeza,
o texto é um palíndromo.

## Casos especiais

### Texto vazio

```python
palindromo("")
# True
```

O texto limpo tem comprimento zero. Como `esq` é `0` e `drt` é `-1`, o loop não
é executado e a função devolve `True`.

### Um único caractere

```python
palindromo("a")
# True
```

Com um único caractere, `esq` e `drt` são ambos `0`. O loop não é executado e
o resultado é `True`.

### Apenas pontuação ou espaços

```python
palindromo("?! ")
# True
```

Depois da limpeza, não sobra nenhum caractere. Por isso, o resultado é `True`.

## Eficiência

O algoritmo usa duas etapas:

1. Limpeza do texto.
2. Comparação dos caracteres com dois ponteiros.

### Tempo

- A limpeza percorre o texto uma vez: `O(n)`.
- A comparação percorre, no máximo, metade do texto limpo: `O(n)`.
- O tempo total é `O(n)`.

### Memória

- `texto_limpo` guarda uma nova string: `O(n)`.
- Os ponteiros usam apenas duas variáveis adicionais: `O(1)`.

## Restrições cumpridas

- Não usa `[::-1]`.
- Não usa `reversed()`.
- Não cria uma string invertida.
- Usa apenas um loop para a comparação.
- Não usa loops aninhados.
- A comparação percorre o texto limpo uma única vez.