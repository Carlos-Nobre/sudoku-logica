"""Resolve um Sudoku 9x9 usando SAT. Zero indica uma casa vazia."""

from itertools import combinations

from pysat.solvers import Glucose4


# Grade de exemplo. Troque os valores para resolver outro Sudoku.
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
    """Converte linha, coluna e dígito no ID usado pelo solver."""
    return linha * 81 + coluna * 9 + digito


def adicionar_exatamente_um(solver, proposicoes):
    """Adiciona as cláusulas para exigir exatamente uma opção."""
    solver.add_clause(proposicoes)  # Pelo menos uma opção precisa ser verdadeira.
    for a, b in combinations(proposicoes, 2):
        solver.add_clause([-a, -b])  # Impede que duas opções sejam verdadeiras juntas.


def validar_grade(grade):
    if len(grade) != 9 or any(len(linha) != 9 for linha in grade):
        raise ValueError("A grade precisa ter 9 linhas com 9 valores em cada linha.")

    for linha in grade:
        if any(not isinstance(valor, int) or valor < 0 or valor > 9 for valor in linha):
            raise ValueError("Use um número inteiro de 0 a 9 em cada casa.")

    # Avisa sobre números repetidos antes de chamar o solver.
    for indice in range(9):
        numeros_linha = [n for n in grade[indice] if n != 0]
        numeros_coluna = [grade[r][indice] for r in range(9) if grade[r][indice] != 0]
        if len(numeros_linha) != len(set(numeros_linha)):
            raise ValueError(f"Há números repetidos na linha {indice + 1}.")
        if len(numeros_coluna) != len(set(numeros_coluna)):
            raise ValueError(f"Há números repetidos na coluna {indice + 1}.")

    for inicio_linha in (0, 3, 6):
        for inicio_coluna in (0, 3, 6):
            valores = [
                grade[r][c]
                for r in range(inicio_linha, inicio_linha + 3)
                for c in range(inicio_coluna, inicio_coluna + 3)
                if grade[r][c] != 0
            ]
            if len(valores) != len(set(valores)):
                raise ValueError("Há números repetidos em um dos blocos 3x3.")


def resolver_sudoku(grade):
    """Resolve a grade. Retorna None quando ela não tem solução."""
    validar_grade(grade)
    solver = Glucose4()

    # Cada casa recebe exatamente um número, de 1 a 9.
    for linha in range(9):
        for coluna in range(9):
            possibilidades = [
                variavel(linha, coluna, digito)
                for digito in range(1, 10)
            ]
            adicionar_exatamente_um(solver, possibilidades)

    # Cada número aparece uma vez em cada linha.
    for linha in range(9):
        for digito in range(1, 10):
            lugares = [variavel(linha, coluna, digito) for coluna in range(9)]
            adicionar_exatamente_um(solver, lugares)

    # Cada número aparece uma vez em cada coluna.
    for coluna in range(9):
        for digito in range(1, 10):
            lugares = [variavel(linha, coluna, digito) for linha in range(9)]
            adicionar_exatamente_um(solver, lugares)

    # Cada número aparece uma vez em cada bloco 3x3.
    for inicio_linha in (0, 3, 6):
        for inicio_coluna in (0, 3, 6):
            for digito in range(1, 10):
                lugares = [
                    variavel(linha, coluna, digito)
                    for linha in range(inicio_linha, inicio_linha + 3)
                    for coluna in range(inicio_coluna, inicio_coluna + 3)
                ]
                adicionar_exatamente_um(solver, lugares)

    # Os números já preenchidos pelo jogador ficam fixos.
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
        print("Não encontrei uma solução para este Sudoku.")
    else:
        print("Solução encontrada:")
        imprimir_grade(solucao)
