"""Gera os GIFs usados no README.

Uso:  pip install numpy matplotlib pillow
      python assets/gerar_gifs.py
Os arquivos são salvos em assets/gifs/.
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).parent / "gifs"
OUT.mkdir(exist_ok=True)
AZUL, VERMELHO, VERDE, CINZA = "#2563eb", "#dc2626", "#16a34a", "#6b7280"


def salvar(anim, nome, fps):
    anim.save(OUT / nome, writer=PillowWriter(fps=fps), dpi=90)
    plt.close("all")
    print("ok:", nome)


# 1) Interpolação: o polinômio passa a "obedecer" cada ponto novo -------------
def gif_interpolacao():
    xs = np.array([0, 1, 2, 3, 4, 5, 6.0])
    ys = np.array([1.0, 2.6, 2.1, 3.8, 3.2, 4.9, 4.1])
    xx = np.linspace(-0.3, 6.3, 400)
    fig, ax = plt.subplots(figsize=(7, 4))

    def quadro(k):
        ax.clear()
        m = k + 2  # começa com 2 pontos (reta)
        coef = np.polyfit(xs[:m], ys[:m], m - 1)
        ax.plot(xx, np.polyval(coef, xx), color=AZUL, lw=2.2, label=f"P(x), grau {m - 1}")
        ax.scatter(xs[m:], ys[m:], color=CINZA, s=50, alpha=.35, label="próximos dados")
        ax.scatter(xs[:m], ys[:m], color=VERMELHO, s=70, zorder=3, label="nós usados")
        ax.set(xlim=(-0.3, 6.3), ylim=(-1, 7), xlabel="x", ylabel="y",
               title=f"Interpolação polinomial: {m} nós → polinômio de grau {m - 1}")
        ax.legend(loc="upper left", fontsize=9)
        ax.grid(alpha=.3)

    salvar(FuncAnimation(fig, quadro, frames=len(xs) - 1), "interpolacao.gif", fps=1)


# 2) Fenômeno de Runge: nós igualmente espaçados x nós de Chebyshev ----------
def gif_runge():
    f = lambda x: 1 / (1 + 25 * x**2)
    xx = np.linspace(-1, 1, 600)
    fig, axs = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    graus = list(range(2, 17, 2))

    def quadro(i):
        n = graus[i]
        nos = {
            "Nós igualmente espaçados": np.linspace(-1, 1, n + 1),
            "Nós de Chebyshev": np.cos((2 * np.arange(n + 1) + 1) * np.pi / (2 * n + 2)),
        }
        for ax, (titulo, x) in zip(axs, nos.items()):
            ax.clear()
            p = np.polynomial.Polynomial.fit(x, f(x), n)
            erro = np.max(np.abs(p(xx) - f(xx)))
            ax.plot(xx, f(xx), color="k", lw=1.5, label="f(x) = 1/(1+25x²)")
            ax.plot(xx, p(xx), color=AZUL if "Cheb" in titulo else VERMELHO, lw=2, label=f"P_{n}(x)")
            ax.scatter(x, f(x), color="k", s=18, zorder=3)
            ax.set(ylim=(-1.2, 2.2), title=f"{titulo}\ngrau {n} | erro máx = {erro:.2f}")
            ax.grid(alpha=.3)
            ax.legend(loc="upper center", fontsize=8)
        fig.suptitle("Fenômeno de Runge", fontweight="bold")
        fig.tight_layout()

    salvar(FuncAnimation(fig, quadro, frames=len(graus)), "runge.gif", fps=1)


# 3) Gauss–Seidel convergindo (mesmo sistema da Atividade 19) ----------------
def gif_gauss_seidel():
    A = np.array([[10, -1, 2], [-1, 11, -1], [2, -1, 10.0]])
    b = np.array([6, 22, -10.0])
    x = np.zeros(3)
    hist = [x.copy()]
    for _ in range(8):
        for i in range(3):
            x[i] = (b[i] - A[i] @ x + A[i, i] * x[i]) / A[i, i]
        hist.append(x.copy())
    hist = np.array(hist)
    exata = np.linalg.solve(A, b)
    fig, ax = plt.subplots(figsize=(7, 4))

    def quadro(k):
        ax.clear()
        for j, (nome, cor) in enumerate(zip("xyz", [AZUL, VERMELHO, VERDE])):
            ax.axhline(exata[j], color=cor, ls=":", alpha=.6)
            ax.plot(range(k + 1), hist[: k + 1, j], "o-", color=cor, label=f"{nome}(k) → {exata[j]:.4f}")
        ax.set(xlim=(-0.3, len(hist) - 0.7), ylim=(-1.6, 2.6), xlabel="iteração k",
               title=f"Gauss–Seidel: iteração {k}")
        ax.legend(loc="center right", fontsize=9)
        ax.grid(alpha=.3)

    salvar(FuncAnimation(fig, quadro, frames=len(hist)), "gauss_seidel.gif", fps=1.5)


# 4) Guia rápido: como rodar os notebooks no Google Colab --------------------
def gif_colab():
    passos = [
        ("1. No GitHub, abra o notebook", "Clique no selo  [Open in Colab]  no topo do arquivo\n(ou nos links da tabela do README).", "github.com/niclohan/CalculoNumerico"),
        ("2. O Colab abre uma cópia temporária", "Nada é alterado no repositório.\nVocê está editando uma cópia sua.", "colab.research.google.com"),
        ("3. Execute tudo", "Menu  Ambiente de execução  →  Executar tudo\n(atalho: Ctrl + F9).  Ou Shift + Enter célula a célula.", "colab.research.google.com"),
        ("4. Altere os parâmetros e explore", "Troque os dados / funções nas células de\nparâmetros e rode de novo para ver o efeito.", "colab.research.google.com"),
        ("5. Salve e baixe", "Arquivo → Salvar uma cópia no Drive.\nGIFs e tabelas: painel de arquivos (ícone de pasta).", "colab.research.google.com"),
    ]
    fig, ax = plt.subplots(figsize=(8, 4.2))

    def quadro(i):
        ax.clear()
        ax.set(xlim=(0, 10), ylim=(0, 6))
        ax.axis("off")
        ax.add_patch(FancyBboxPatch((0.2, 0.3), 9.6, 5.4, boxstyle="round,pad=0.05", fc="#f8fafc", ec="#cbd5e1"))
        ax.add_patch(FancyBboxPatch((0.2, 5.0), 9.6, 0.7, boxstyle="round,pad=0.05", fc="#e2e8f0", ec="#cbd5e1"))
        for k, c in enumerate(["#ef4444", "#f59e0b", "#22c55e"]):
            ax.add_patch(plt.Circle((0.55 + 0.35 * k, 5.35), 0.1, color=c))
        ax.text(1.8, 5.35, passos[i][2], va="center", fontsize=9, color=CINZA, family="monospace")
        ax.text(0.7, 4.2, passos[i][0], fontsize=17, fontweight="bold", color="#0f172a")
        ax.text(0.7, 2.6, passos[i][1], fontsize=12, color="#334155", va="center", linespacing=1.6)
        for k in range(len(passos)):  # barra de progresso
            ax.add_patch(FancyBboxPatch((0.7 + k * 1.75, 0.8), 1.55, 0.18, boxstyle="round,pad=0.02",
                                        fc=AZUL if k <= i else "#cbd5e1", ec="none"))
        ax.text(9.3, 1.25, "Cálculo Numérico • Unifesp", ha="right", fontsize=8, color=CINZA)

    salvar(FuncAnimation(fig, quadro, frames=len(passos)), "colab_guia.gif", fps=0.5)


if __name__ == "__main__":
    gif_interpolacao()
    gif_runge()
    gif_gauss_seidel()
    gif_colab()
