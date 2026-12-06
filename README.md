# Sudoku SAT

O programa resolve uma grade clássica de Sudoku 9x9 usando o solver Glucose4,
da biblioteca `python-sat`. O arquivo `sudoku_sat.py` contém a grade inicial;
use `0` nas casas vazias.

## Antes de começar

No terminal, entre na pasta do projeto e rode estes comandos para criar o
ambiente virtual e instalar a dependência:

```bash
uv venv .venv
uv pip install --python .venv/bin/python -r requirements.txt
```

Faça a instalação uma vez. Caso não tenha o `uv`, veja as instruções de
instalação em [docs.astral.sh/uv](https://docs.astral.sh/uv/).

## Abrir a interface gráfica

Para abrir a interface, execute:

```bash
.venv/bin/python sudoku_app.py
```

A interface abre com a grade de exemplo. Para inserir outra, clique em
**Novo Sudoku** e preencha as casas, ou use **Colar grade**. Informe os números
de 1 a 9 e use `0` ou `.` nas casas vazias. Ao colar, espaços e separadores
como `|`, `+` e `-` são aceitos. Clique em **Resolver** para ver o resultado.
Se houver números repetidos ou a grade não tiver solução, uma mensagem será
mostrada na janela.

No Linux, talvez seja necessário instalar o Tkinter separadamente. Em sistemas
baseados em Debian ou Ubuntu, o pacote costuma se chamar `python3-tk`. No
macOS e no Windows, o Tkinter geralmente vem com a instalação do Python.

## Resolver pelo terminal

Para imprimir a solução no terminal, execute:

```bash
.venv/bin/python sudoku_sat.py
```

Use `.venv/bin/python` para executar com as dependências instaladas. Para
trocar a grade inicial, edite `SUDOKU` em `sudoku_sat.py`. A matriz deve ter
nove linhas com nove números cada; use `0` nas casas vazias.

## Como a solução é representada

Cada proposição representa um número possível em uma casa. As cláusulas
garantem que cada casa tenha um número e que cada número apareça uma vez em
cada linha, coluna e bloco 3x3. Os valores já preenchidos são adicionados como
pistas fixas.
