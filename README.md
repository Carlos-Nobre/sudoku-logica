# Sudoku modelado como problema SAT

Este programa transforma as regras de um Sudoku 9x9 em clausulas booleanas e
usa o solver Glucose4, da biblioteca `python-sat`, para encontrar uma solucao.
O arquivo `sudoku_sat.py` ja contem a grade que aparece no enunciado. Casas
vazias sao representadas por `0`.

## Interface grafica

Este projeto usa `uv` para instalar as dependencias em um ambiente virtual. Isso
evita depender do `pip` instalado no Python do sistema:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
.venv/bin/python sudoku_app.py
```

No Linux, se o Tkinter nao estiver instalado, instale o pacote `python3-tk` da
sua distribuicao. No macOS ou Windows, o Tkinter normalmente acompanha uma
instalacao completa do Python.

A janela abre com o Sudoku do enunciado. Para resolver outro Sudoku, escolha
Novo Sudoku e digite os valores na grade, ou use Colar grade para inserir 81
caracteres (nove linhas de nove casas). Use os digitos de 1 a 9 para pistas e
`0` ou `.` para casas vazias; espacos e separadores `|`, `+` e `-` sao aceitos.
O botao Resolver mostra a resposta; entradas contraditorias ou sem solucao sao
informadas na tela. O solver aceita qualquer Sudoku classico 9x9.

O Tkinter usado pela interface faz parte da biblioteca padrao do Python. Em
algumas distribuicoes Linux ele pode precisar ser instalado pelo gerenciador de
pacotes do sistema.

## Execucao pelo terminal

```bash
python sudoku_sat.py
```

Para alterar o exemplo inicial da interface, edite a matriz `SUDOKU` em
`sudoku_sat.py`. Ela deve ter nove listas de nove inteiros; use `0` para cada
casa vazia.

## Ideia da modelagem

Cada proposicao representa uma afirmacao do tipo: “a casa da linha `r` e
coluna `c` contem o digito `d`”. A funcao `variavel` transforma essa tripla
em um identificador inteiro positivo. Um literal positivo afirma a proposicao;
seu negativo representa a negacao.

Para impor “exatamente um”, o programa adiciona duas partes:

1. Uma clausula com todas as possibilidades, exigindo que pelo menos uma seja
   verdadeira.
2. Clausulas binárias com os pares negados, impedindo que duas possibilidades
   sejam verdadeiras ao mesmo tempo.

Essa regra e aplicada às nove possibilidades de cada casa. Depois, para cada
digito, e aplicada às nove casas de cada linha, coluna e bloco 3x3. Por fim,
cada valor original diferente de zero vira uma clausula unitária, mantendo os
dados do problema fixos. Se o solver encontrar um modelo, os literais
positivos indicam os digitos da grade resolvida.

## Roteiro para apresentar

- Explique como uma variavel proposicional representa um digito em uma casa.
- Mostre como “pelo menos um” e “no maximo um” juntos formam “exatamente um”.
- Percorra as restricoes de casa, linha, coluna e bloco 3x3.
- Mostre como os valores dados no enunciado entram como clausulas unitarias.
- Execute o programa e comente a grade impressa pelo solver.

Use este roteiro como apoio e prepare a explicacao com suas palavras. Confira
as regras da disciplina sobre colaboracao e identificacao das contribuicoes.

# sudoku-logica
