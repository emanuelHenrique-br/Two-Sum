# Two Sum em C — ciclo de TDD

[![C TDD](https://github.com/emanuelHenrique-br/Two-Sum/actions/workflows/ci.yml/badge.svg)](https://github.com/emanuelHenrique-br/Two-Sum/actions/workflows/ci.yml)

Exercício de desenvolvimento orientado a testes usando o problema **Two Sum**: encontrar dois índices diferentes cujos valores somem o alvo informado.

```text
Entrada: [2, 7, 11, 15], alvo 18
Saída: índices [1, 2] → 7 + 11 = 18
```

## As três etapas

| Arquivo | Papel | Resultado esperado |
| --- | --- | --- |
| [red.c](red.c) | Escrever o teste antes da implementação. | Falha de `assert`, intencional. |
| [green.c](green.c) | Implementação mínima para o caso escolhido. | Teste passa. |
| [refactor.c](refactor.c) | Preservar o comportamento e cobrir outros casos. | Todos os testes passam. |

A etapa Green cobre o caso inicial; o comportamento sem solução foi definido na etapa Refactor. Não use Green como implementação final.

## Executar

Requisitos: compilador C com suporte a C11, como GCC ou Clang. Execute na raiz:

```bash
gcc -std=c11 -Wall -Wextra refactor.c -o two-sum
./two-sum
```

No Windows, compile com `-o two-sum.exe` e execute `.\two-sum.exe` no PowerShell.

Para verificar as três etapas automaticamente, com Python 3 e GCC instalados:

```bash
python scripts/verify.py
```

A verificação só passa se Red falhar e Green/Refactor passarem. Para usar Clang, defina a variável de ambiente `CC=clang` antes de executar.

O GitHub Actions repete essa verificação com GCC e Clang em pushes e pull requests.

## Casos cobertos na versão final

- Par encontrado e alvo inexistente.
- Valores repetidos usando índices distintos.
- Valores negativos.
- Vetor vazio e vetor com apenas um elemento.
- Soma próxima dos limites de `int`, calculada em `long long` para evitar overflow na comparação.

A solução percorre pares: **tempo O(n²)** e **espaço auxiliar O(1)**. Ao não encontrar solução, retorna `[-1, -1]`. Se houver mais de um par válido, retorna o primeiro na ordem do percurso. O objetivo é demonstrar TDD, sem pretensão de ser a solução mais eficiente do problema.

Autor: [Emanuel Henrique](https://github.com/emanuelHenrique-br).
