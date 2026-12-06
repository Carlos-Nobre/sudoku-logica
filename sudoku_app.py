"""Interface gráfica do Sudoku."""

import tkinter as tk
from tkinter import messagebox

from sudoku_sat import SUDOKU, resolver_sudoku, validar_grade


class AplicativoSudoku:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Sudoku com lógica SAT")
        self.janela.resizable(False, False)
        self.casas = []
        self.variaveis = []
        self.mensagem = tk.StringVar(value="Preencha a grade e clique em Resolver.")

        tk.Label(
            janela,
            text="Sudoku 9x9",
            font=("Arial", 18, "bold"),
        ).pack(pady=(16, 4))
        tk.Label(
            janela,
            text="Digite os números que já conhece e deixe as outras casas vazias.",
            font=("Arial", 10),
        ).pack(pady=(0, 12))

        tabuleiro = tk.Frame(janela, bg="#26354a", padx=3, pady=3)
        tabuleiro.pack(padx=18, pady=4)

        for bloco_linha in range(3):
            for bloco_coluna in range(3):
                bloco = tk.Frame(tabuleiro, bg="#26354a")
                bloco.grid(
                    row=bloco_linha,
                    column=bloco_coluna,
                    padx=(0 if bloco_coluna == 0 else 3, 0),
                    pady=(0 if bloco_linha == 0 else 3, 0),
                )
                for local_linha in range(3):
                    for local_coluna in range(3):
                        linha = bloco_linha * 3 + local_linha
                        coluna = bloco_coluna * 3 + local_coluna
                        valor = tk.StringVar()
                        validar = (janela.register(self._validar_tecla), "%P")
                        casa = tk.Entry(
                            bloco,
                            width=2,
                            font=("Arial", 20),
                            justify="center",
                            textvariable=valor,
                            validate="key",
                            validatecommand=validar,
                            relief="flat",
                            bg="white",
                            fg="#183153",
                            disabledbackground="white",
                            disabledforeground="#183153",
                        )
                        casa.grid(row=local_linha, column=local_coluna, padx=1, pady=1, ipady=7)
                        while len(self.casas) <= linha:
                            self.casas.append([])
                            self.variaveis.append([])
                        self.casas[linha].append(casa)
                        self.variaveis[linha].append(valor)

        botoes = tk.Frame(janela)
        botoes.pack(pady=14)
        tk.Button(botoes, text="Exemplo", command=self.carregar_exemplo).grid(
            row=0, column=0, padx=3
        )
        tk.Button(botoes, text="Colar grade", command=self.abrir_importacao).grid(
            row=0, column=1, padx=3
        )
        tk.Button(botoes, text="Resolver", command=self.resolver, default="active").grid(
            row=0, column=2, padx=3
        )
        tk.Button(botoes, text="Novo Sudoku", command=self.limpar).grid(
            row=0, column=3, padx=3
        )

        tk.Label(
            janela,
            textvariable=self.mensagem,
            font=("Arial", 10),
            wraplength=390,
            justify="center",
        ).pack(padx=12, pady=(0, 14))

        self.carregar_exemplo()

    @staticmethod
    def _validar_tecla(novo_valor):
        return novo_valor == "" or (len(novo_valor) == 1 and novo_valor in "123456789")

    def carregar_exemplo(self):
        self._mostrar_grade(SUDOKU, travar_preenchidos=True)
        self.mensagem.set("Grade de exemplo carregada.")

    def limpar(self):
        self._mostrar_grade([[0] * 9 for _ in range(9)])
        self.mensagem.set("Grade vazia. Digite os números ou cole uma grade.")

    def abrir_importacao(self):
        dialogo = tk.Toplevel(self.janela)
        dialogo.title("Colar uma grade de Sudoku")
        dialogo.resizable(False, False)
        dialogo.transient(self.janela)
        dialogo.grab_set()

        tk.Label(
            dialogo,
            text="Cole os 81 valores da grade. Use 0 ou ponto nas casas vazias.",
            justify="left",
            wraplength=380,
        ).pack(padx=12, pady=(12, 6))

        entrada = tk.Text(dialogo, width=20, height=10, font=("Courier", 13))
        entrada.pack(padx=12, pady=6)
        entrada.insert(
            "1.0",
            "530070000\n"
            "600195000\n"
            "098000060\n"
            "800060003\n"
            "400803001\n"
            "700020006\n"
            "060000280\n"
            "000419005\n"
            "000080079",
        )

        def carregar_texto():
            texto = entrada.get("1.0", "end-1c")
            simbolos = []
            for caractere in texto:
                if caractere in "0123456789.":
                    simbolos.append(caractere)
                elif caractere.isspace() or caractere in "|+-":
                    continue
                else:
                    messagebox.showerror(
                        "Não foi possível ler a grade",
                        "Use números, pontos, espaços ou separadores como |, + e -.",
                        parent=dialogo,
                    )
                    return

            if len(simbolos) != 81:
                messagebox.showerror(
                    "A grade está incompleta",
                    f"Esperava 81 casas, mas encontrei {len(simbolos)}.",
                    parent=dialogo,
                )
                return

            valores = [0 if caractere == "." else int(caractere) for caractere in simbolos]
            grade = [valores[inicio:inicio + 9] for inicio in range(0, 81, 9)]
            try:
                validar_grade(grade)
            except ValueError as erro:
                messagebox.showerror("Confira os números da grade", str(erro), parent=dialogo)
                return

            self._mostrar_grade(grade, travar_preenchidos=True)
            self.mensagem.set("Grade carregada.")
            dialogo.destroy()

        tk.Button(dialogo, text="Carregar grade", command=carregar_texto).pack(pady=(4, 12))
        entrada.focus_set()

    def _ler_grade(self):
        return [
            [int(variavel.get()) if variavel.get() else 0 for variavel in linha]
            for linha in self.variaveis
        ]

    def _mostrar_grade(self, grade, travar_preenchidos=False):
        for linha in range(9):
            for coluna in range(9):
                valor = grade[linha][coluna]
                casa = self.casas[linha][coluna]
                texto = self.variaveis[linha][coluna]
                casa.configure(state="normal", fg="#183153", bg="white", font=("Arial", 20))
                texto.set(str(valor) if valor else "")
                if travar_preenchidos and valor:
                    casa.configure(state="readonly", fg="#183153", readonlybackground="#e8eef6")

    def resolver(self):
        try:
            grade = self._ler_grade()
            solucao = resolver_sudoku(grade)
        except ValueError as erro:
            self.mensagem.set(str(erro))
            return

        if solucao is None:
            self.mensagem.set("Não existe solução para os valores informados.")
            return

        self._mostrar_grade(solucao)
        for linha in range(9):
            for coluna in range(9):
                self.casas[linha][coluna].configure(
                    state="readonly",
                    readonlybackground="#e9f5ec",
                    fg="#176b36",
                    font=("Arial", 20, "bold"),
                )
        self.mensagem.set("Sudoku resolvido.")


if __name__ == "__main__":
    raiz = tk.Tk()
    AplicativoSudoku(raiz)
    raiz.mainloop()
