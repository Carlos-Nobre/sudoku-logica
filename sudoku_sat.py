"""Resolve Sudoku 9x9 por satisfatibilidade booleana (SAT) com python-sat.

Instalacao: python -m pip install python-sat
Execucao:   python sudoku_sat.py

Na grade, o valor 0 representa uma casa vazia.
"""

from itertools import combinations

from pysat.solvers import Glucose4


# Sudoku do enunciado. Troque os zeros para fornecer outra instancia.
SUDOKU = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


def variavel(linha, coluna, digito):
    """Retorna o ID SAT da proposicao 'esta casa contem este digito'.

    Os tres indices recebidos comecam em zero. O ID resultante comeca em 1,
    como esperado pelo formato DIMACS usado pelo python-sat.
    """
    return linha * 81 + coluna * 9 + digito


def adicionar_exatamente_um(solver, proposicoes):
    """Adiciona uma clausula OU e clausulas que proíbem pares simultaneos."""
    solver.add_clause(proposicoes)  # Pelo menos uma proposicao verdadeira.
    for a, b in combinations(proposicoes, 2):
        solver.add_clause([-a, -b])  # No maximo uma verdadeira.


def validar_grade(grade):
    if len(grade) != 9 or any(len(linha) != 9 for linha in grade):
        raise ValueError("A grade precisa ter 9 linhas com 9 valores cada.")

    for linha in grade:
        if any(not isinstance(valor, int) or valor < 0 or valor > 9 for valor in linha):
            raise ValueError("Cada casa deve conter um inteiro de 0 a 9.")

    # Detecta contradicoes nos dados antes de chamar o solver.
    for indice in range(9):
        numeros_linha = [n for n in grade[indice] if n != 0]
        numeros_coluna = [grade[r][indice] for r in range(9) if grade[r][indice] != 0]
        if len(numeros_linha) != len(set(numeros_linha)):
            raise ValueError(f"Ha valores repetidos na linha {indice + 1}.")
        if len(numeros_coluna) != len(set(numeros_coluna)):
            raise ValueError(f"Ha valores repetidos na coluna {indice + 1}.")

    for inicio_linha in (0, 3, 6):
        for inicio_coluna in (0, 3, 6):
            valores = [
                grade[r][c]
                for r in range(inicio_linha, inicio_linha + 3)
                for c in range(inicio_coluna, inicio_coluna + 3)
                if grade[r][c] != 0
            ]
            if len(valores) != len(set(valores)):
                raise ValueError("Ha valores repetidos em um bloco 3x3.")


def resolver_sudoku(grade):
    """Monta as restricoes SAT e devolve uma grade resolvida ou None."""
    validar_grade(grade)
    solver = Glucose4()

    # Regra 1: cada casa recebe exatamente um digito de 1 a 9.
    for linha in range(9):
        for coluna in range(9):
            possibilidades = [
                variavel(linha, coluna, digito)
                for digito in range(1, 10)
            ]
            adicionar_exatamente_um(solver, possibilidades)

    # Regra 2: em cada linha, cada digito aparece exatamente uma vez.
    for linha in range(9):
        for digito in range(1, 10):
            lugares = [variavel(linha, coluna, digito) for coluna in range(9)]
            adicionar_exatamente_um(solver, lugares)

    # Regra 3: em cada coluna, cada digito aparece exatamente uma vez.
    for coluna in range(9):
        for digito in range(1, 10):
            lugares = [variavel(linha, coluna, digito) for linha in range(9)]
            adicionar_exatamente_um(solver, lugares)

    # Regra 4: em cada bloco 3x3, cada digito aparece exatamente uma vez.
    for inicio_linha in (0, 3, 6):
        for inicio_coluna in (0, 3, 6):
            for digito in range(1, 10):
                lugares = [
                    variavel(linha, coluna, digito)
                    for linha in range(inicio_linha, inicio_linha + 3)
                    for coluna in range(inicio_coluna, inicio_coluna + 3)
                ]
                adicionar_exatamente_um(solver, lugares)

    # Regra 5: os valores informados na entrada ficam fixos.
    for linha in range(9):
        for coluna in range(9):
            digito = grade[linha][coluna]
            if digito != 0:
                solver.add_clause([variavel(linha, coluna, digito)])

    if not solver.solve():
        solver.delete()
        return None

    modelo = set(literal for literal in solver.get_model() if literal > 0)
    resposta = [
        [
            next(
                digito
                for digito in range(1, 10)
                if variavel(linha, coluna, digito) in modelo
            )
            for coluna in range(9)
        ]
        for linha in range(9)
    ]
    solver.delete()
    return resposta


def imprimir_grade(grade):
    for i, linha in enumerate(grade):
        if i in (3, 6):
            print("------+-------+------")
        partes = [" ".join(str(n) for n in linha[inicio:inicio + 3]) for inicio in (0, 3, 6)]
        print(" | ".join(partes))


if __name__ == "__main__":
    solucao = resolver_sudoku(SUDOKU)
    if solucao is None:
        print("O Sudoku nao tem solucao.")
    else:
        print("Solucao encontrada:")
        imprimir_grade(solucao)
