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


# 5) Problema dos três corpos (literatura): Era Estável x Era Caótica --------
def tres_corpos(r, v, h, T, eps):
    """RK4 para 3 corpos de massa 1 no plano (G = 1). eps = suavização das colisões."""
    def acel(r):
        d = r[None, :, :] - r[:, None, :]                 # d[i, j] = r_j - r_i
        dist3 = (np.sum(d**2, -1) + eps**2) ** 1.5
        np.fill_diagonal(dist3, np.inf)
        return np.sum(d / dist3[:, :, None], axis=1)

    traj = [r.copy()]
    for _ in range(int(round(T / h))):
        k1r, k1v = v, acel(r)
        k2r, k2v = v + h / 2 * k1v, acel(r + h / 2 * k1r)
        k3r, k3v = v + h / 2 * k2v, acel(r + h / 2 * k2r)
        k4r, k4v = v + h * k3v, acel(r + h * k3r)
        r = r + h / 6 * (k1r + 2 * k2r + 2 * k3r + k4r)
        v = v + h / 6 * (k1v + 2 * k2v + 2 * k3v + k4v)
        traj.append(r.copy())
    return np.array(traj)


def gif_tres_corpos():
    h, T = 1e-3, 20
    # Era Estável: órbita em "oito" (Chenciner & Montgomery, 2000), período ≈ 6,3259
    p, w = np.array([0.97000436, -0.24308753]), np.array([-0.93240737, -0.86473146])
    oito = tres_corpos(np.array([p, -p, [0, 0]]), np.array([-w / 2, -w / 2, w]), h, 6.3259, eps=0)
    # Era Caótica: duas simulações que começam a 0,000001 de distância
    r0 = np.array([[-1, 0], [1, 0], [0, 0.8]])
    v0 = np.array([[0, -0.3], [0, 0.3], [0.15, 0]])
    A = tres_corpos(r0.astype(float), v0, h, T, eps=0.05)
    B = tres_corpos(r0 + np.array([[1e-6, 0], [0, 0], [0, 0]]), v0, h, T, eps=0.05)
    dif = np.max(np.linalg.norm(A - B, axis=2), axis=1)

    cores = [AZUL, VERMELHO, VERDE]
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4.6))
    fig.patch.set_facecolor("#0b1020")
    passos = np.linspace(0, len(A) - 1, 120).astype(int)

    def estilo(ax, titulo):
        ax.set_facecolor("#0b1020")
        ax.set_aspect("equal")
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values():
            s.set_color("#334155")
        ax.set_title(titulo, color="white", fontsize=11)

    def quadro(f):
        k = passos[f]
        ax1.clear(); ax2.clear()
        k8 = k % (len(oito) - 1)
        ax1.plot(oito[:, 0, 0], oito[:, 0, 1], color="white", lw=.6, alpha=.25)  # órbita completa
        for j in range(3):
            ini8 = max(0, k8 - 1500)
            ax1.plot(oito[ini8:k8 + 1, j, 0], oito[ini8:k8 + 1, j, 1], color=cores[j], lw=2, alpha=.8)
            ax1.plot(*oito[k8, j], "o", color=cores[j], ms=9)
        ax1.set(xlim=(-1.3, 1.3), ylim=(-1.3, 1.3))
        estilo(ax1, "Era Estável — órbita em oito (periódica)")
        ini = max(0, k - 2500)  # rastro curto
        for j in range(3):
            ax2.plot(A[ini:k + 1, j, 0], A[ini:k + 1, j, 1], color=cores[j], lw=1.2, alpha=.7)
            ax2.plot(B[ini:k + 1, j, 0], B[ini:k + 1, j, 1], color="white", lw=.8, ls="--", alpha=.5)
            ax2.plot(*A[k, j], "o", color=cores[j], ms=9)
            ax2.plot(*B[k, j], "o", mfc="none", mec="white", ms=11)
        ax2.set(xlim=(-1.3, 2.2), ylim=(-1.3, 1.6))
        estilo(ax2, "Era Caótica — mesma física, início 10⁻⁶ diferente")
        ax2.text(0.02, 0.02, f"t = {k * h:5.1f}   diferença = {dif[k]:.1e}",
                 transform=ax2.transAxes, color="#fbbf24", fontsize=10, family="monospace")
        fig.suptitle("O Problema dos Três Corpos — RK4, h = 0,001", color="white", fontweight="bold")

    salvar(FuncAnimation(fig, quadro, frames=len(passos)), "tres_corpos.gif", fps=12)


if __name__ == "__main__":
    gif_tres_corpos()
    gif_interpolacao()
    gif_runge()
    gif_gauss_seidel()
    gif_colab()
