# Dia 09 - Compressao de Strings

## Objetivo

Criar um programa que comprima uma string substituindo sequencias de caracteres iguais consecutivos pelo caractere seguido da quantidade de vezes que aparece.

Por exemplo, a string:

```text
aabbccaa
```

deve ser comprimida para:

```text
a2b2c2a2
```

O programa deve manter a ordem dos caracteres e reiniciar a contagem sempre que o caractere mudar.

## Exemplos

| Texto | Resultado |
|---|---|
| `aabbccaa` | `a2b2c2a2` |
| `aaabb` | `a3b2` |
| `abc` | `a1b1c1` |
| `aaaa` | `a4` |
| `""` | `""` |

## Regras

- Percorrer a string da esquerda para a direita.
- Contar apenas caracteres consecutivos iguais.
- Adicionar o caractere e a sua contagem ao resultado quando houver uma mudanca.
- Retornar uma string vazia quando o texto recebido estiver vazio.
- Cada execucao de caracteres repetidos separados deve ser contabilizada novamente.

## Conceitos praticados

- Criacao de funcoes.
- Percurso de strings com ciclos `for`.
- Controle de indices.
- Contadores.
- Listas.
- Juncao de elementos com `join()`.
- Transformacao de numeros em texto com `str()`.
- Comparacao de caracteres consecutivos.
- Retorno de strings vazias.

## Aprendizado principal

O desafio trabalha a deteccao de grupos consecutivos dentro de uma string. Foi aprendido a acompanhar o caractere anterior, acumular uma contagem e guardar o resultado no momento em que a sequencia termina.