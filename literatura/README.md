# Minha literatura matemática — o Fenômeno de Runge

> **Tópico:** por que "mais pontos" nem sempre significa "melhor aproximação" na interpolação polinomial.
> **Ligação com a disciplina:** [Atividade 07 — Interpolação polinomial](../atividades/07_interpolacao_polinomial/) (seção 9 do notebook).

<p align="center"><img src="../assets/gifs/runge.gif" width="760" alt="Polinômios interpoladores de grau crescente para 1/(1+25x²): com nós igualmente espaçados o erro explode nas bordas; com nós de Chebyshev ele diminui"></p>

## 1. Por que escolhi este tema

Na atividade de interpolação, o polinômio que passa por 4 pontos se comportou muito bem. A intuição
natural é: se eu tiver mais medições, basta aumentar o grau e a curva fica cada vez mais fiel. A
literatura mostra que essa intuição é **falsa** — e o contraexemplo clássico tem nome: Fenômeno de Runge.
É um ótimo exemplo de algo que o Cálculo Numérico ensina e que não aparece no Cálculo "contínuo":
o algoritmo certo depende de *onde* se colocam os pontos, não só de *quantos* pontos se usam.

## 2. O que a literatura diz

**Contexto histórico.** Em 1885, Weierstrass provou que toda função contínua em $[a,b]$ pode ser
aproximada uniformemente, tão bem quanto se queira, por algum polinômio. Seria razoável esperar que
o polinômio *interpolador* em nós igualmente espaçados fosse esse polinômio quando $n\to\infty$.
Em 1901, Carl Runge estudou a função

$$
f(x) = \frac{1}{1+25x^2}, \qquad x\in[-1,1],
$$

e mostrou que, com nós igualmente espaçados, o interpolador $P_n$ **diverge** perto das extremidades
do intervalo à medida que $n$ cresce, embora $f$ seja suave (infinitamente derivável) e bem comportada.

**De onde vem o problema.** Os livros-texto da disciplina (Burden & Faires; Ruggiero & Lopes)
apresentam a fórmula do erro de interpolação: para algum $\xi$ no intervalo,

$$
f(x) - P_n(x) = \frac{f^{(n+1)}(\xi)}{(n+1)!}\,\prod_{i=0}^{n}(x - x_i).
$$

O erro tem dois fatores:

1. $\dfrac{f^{(n+1)}(\xi)}{(n+1)!}$ — depende da função. Para a função de Runge, as derivadas
   crescem tão rápido que esse fator **não** vai a zero.
2. $\omega(x) = \prod (x - x_i)$ — depende **só dos nós**. Com nós igualmente espaçados, $|\omega(x)|$
   é pequeno no meio do intervalo e enorme perto das bordas. É exatamente onde aparecem as oscilações do GIF.

**A solução proposta pela literatura: nós de Chebyshev.** Escolhendo

$$
x_i = \cos\!\left(\frac{(2i+1)\pi}{2n+2}\right), \qquad i = 0,\dots,n,
$$

o valor máximo de $|\omega(x)|$ em $[-1,1]$ fica igual a $2^{-n}$, o **menor possível** entre todas
as escolhas de $n+1$ nós. Os nós se concentram perto das bordas, justamente onde o espaçamento
uniforme falhava. Para funções suaves como a de Runge, a interpolação em nós de Chebyshev converge
rapidamente (Trefethen, cap. 8).

**Um limite teórico.** Faber (1914) provou que **nenhuma** tabela fixa de nós funciona para *todas*
as funções contínuas: para qualquer escolha, existe uma função contínua cujo interpolador não converge.
Ou seja, não existe "receita universal" — por isso, na prática, também se usam **splines**
(polinômios de grau baixo por partes), que evitam graus altos.

## 3. Reproduzindo o resultado

Erro máximo $\max_{x\in[-1,1]} |f(x) - P_n(x)|$ calculado com o código abaixo:

| grau $n$ | nós igualmente espaçados | nós de Chebyshev |
|:-:|:-:|:-:|
| 4  | 0,438 | 0,402 |
| 8  | 1,045 | 0,171 |
| 12 | 3,663 | 0,069 |
| 16 | 14,394 | 0,033 |
| 20 | **59,820** | **0,015** |

Com nós uniformes o erro **aumenta** ~4× a cada 4 graus; com Chebyshev ele **cai** para menos da metade.

```python
import numpy as np

f = lambda x: 1 / (1 + 25 * x**2)
xx = np.linspace(-1, 1, 5001)          # malha fina para medir o erro

for n in [4, 8, 12, 16, 20]:
    uniformes = np.linspace(-1, 1, n + 1)
    chebyshev = np.cos((2 * np.arange(n + 1) + 1) * np.pi / (2 * n + 2))
    erros = [np.max(abs(np.polynomial.Polynomial.fit(x, f(x), n)(xx) - f(xx)))
             for x in (uniformes, chebyshev)]
    print(n, *[f"{e:.3f}" for e in erros])
```

O GIF acima é gerado por [`assets/gerar_gifs.py`](../assets/gerar_gifs.py) (função `gif_runge`).

## 4. O que aprendi

- Passar exatamente pelos pontos (interpolar) **não garante** representar bem a função entre eles.
- O erro depende da função **e** da posição dos nós; a segunda parte está sob nosso controle.
- Na prática: grau baixo, splines, ou nós de Chebyshev quando é possível escolher onde medir.
  Quando os dados são medições com ruído, regressão (seção 10 da Atividade 07) costuma ser a escolha certa.

## Referências

- RUNGE, C. Über empirische Funktionen und die Interpolation zwischen äquidistanten Ordinaten.
  *Zeitschrift für Mathematik und Physik*, v. 46, p. 224–243, 1901.
- BURDEN, R. L.; FAIRES, J. D.; BURDEN, A. M. *Análise Numérica*. Tradução da 10ª ed. São Paulo: Cengage Learning, 2016. Cap. 3 — Interpolação e aproximação polinomial.
- RUGGIERO, M. A. G.; LOPES, V. L. R. *Cálculo Numérico: aspectos teóricos e computacionais*. 2ª ed. São Paulo: Pearson Makron Books, 1996. Cap. 5 — Interpolação.
- TREFETHEN, L. N. *Approximation Theory and Approximation Practice*. Philadelphia: SIAM, 2013. Caps. 2, 8 e 13.
- EPPERSON, J. F. On the Runge example. *The American Mathematical Monthly*, v. 94, n. 4, p. 329–341, 1987.
