# Minha literatura matemática — *O Problema dos Três Corpos*

> **Livro:** *O Problema dos Três Corpos*, de Liu Cixin (ficção científica; original chinês de 2008,
> Prêmio Hugo de 2015; no Brasil pela Suma, 2016). Virou série da Netflix em 2024 (*3 Body Problem*).
> **Ligação com a disciplina:** erros de arredondamento (Atv. 01), passo e estabilidade de esquemas
> explícitos (Atv. 02), métodos iterativos (Atv. 03 e 06).

<p align="center"><img src="../assets/gifs/tres_corpos.gif" width="820" alt="À esquerda, três corpos numa órbita periódica em forma de oito; à direita, duas simulações que começam a um milionésimo de distância e acabam em trajetórias completamente diferentes"></p>

## O trecho escolhido

<!-- COLE AQUI o trecho do capítulo 16 (fala de Wei Cheng): do parágrafo em que ele imagina a primeira
     esfera no "vazio" até o parágrafo do método Monte Carlo / algoritmo evolucionário.
     Mantenha o ">" no começo de cada parágrafo para continuar no formato de citação. -->

> *[trecho do capítulo 16]*
>
> — LIU, Cixin. *O Problema dos Três Corpos*. Trad. Leonardo Alves. Rio de Janeiro: Suma, 2016. Cap. 16: "O problema dos três corpos".

**Contexto.** O matemático Wei Cheng conta a Wang Miao como ficou obcecado pelo problema. Sem conseguir
dormir num templo, ele tenta "encher a mente de vazio" e vai montando universos imaginários, um corpo de cada vez.

**Lendo o trecho com os olhos do Cálculo Numérico:**

| No livro | Na matemática |
|---|---|
| **Uma esfera** sozinha no espaço: nada age sobre ela, fica parada para sempre | Sem forças, $\ddot{\mathbf r} = 0$: movimento trivial |
| **Duas esferas**: se têm movimento inicial, giram uma em volta da outra e "se estabilizam" | Problema de dois corpos: tem **solução fechada** (órbitas de Kepler), é periódico e previsível. (Se começam paradas, na verdade elas **colidem**: a atração não deixa as duas imóveis.) |
| **Três esferas**: uma "dança sem padrões nem repetições", uma chuva de equações | Problema de três corpos: **sem fórmula geral**, comportamento **caótico** (lado direito do GIF) |
| Poincaré "só provou" a dependência sensível das condições iniciais e que não dá para resolver "por integrais" | É isso mesmo: não há integrais primeiras suficientes (Bruns, Poincaré). A nota do autor no livro cita a série de **Sundman**, que converge devagar demais para servir |
| O método **Monte Carlo** e a "força bruta" que usa **quantidade para obter qualidade** | A ideia central de todo método numérico: trocar a fórmula exata por **muitas contas simples** |
| O "algoritmo evolucionário" que prevê o **momento seguinte** a partir do atual | Na prática, isso é um **passo de tempo** $h$ de um integrador como Euler ou RK4 (Seção 2), muito mais barato que um algoritmo evolucionário |

O personagem acerta o diagnóstico (caos, só resta computar) e erra no otimismo: a seção 2 mostra que
nem computação infinita escapa da sensibilidade às condições iniciais.

### Outro momento: o computador humano (cap. 17)

> *"Pelas ordens do grande imperador, liguem o computador!"*
>
> — LIU, Cixin. *O Problema dos Três Corpos*. Cap. 17: "Três corpos: Newton, Von Neumann, o primeiro imperador e sizígia".

No capítulo 17, uma das rodadas do jogo *Três Corpos*:

1. **Newton** acha que, com o cálculo que acabou de inventar, prever os três sóis vai ser fácil;
   **von Neumann** desconfia, porque as contas são grandes demais para fazer à mão.
2. A proposta dele: usar **pessoas** como peças de um computador. Três soldados do imperador **Qin Shi Huang**,
   com bandeiras brancas e pretas, demonstram as **portas lógicas** (E, OU, NÃO...).
3. O imperador junta um exército de **30 milhões de soldados** e monta o computador humano: batalhões viram
   processador, memória e barramentos, e o sistema roda as equações do movimento dos sóis.
4. A previsão sai, mas não adianta: um **alinhamento dos três sóis** (*sizígia trissolar*) destrói a civilização.

**Por que este trecho:** é o momento em que o livro transforma um problema de física (prever três sóis)
num problema de **cálculo numérico**: escrever as equações, discretizar o tempo e fazer contas em
quantidade enorme. O GIF acima mostra o que acontece quando um computador (de verdade) faz exatamente isso.

## 1. A história (sem spoilers grandes)

O pesquisador de nanomateriais Wang Miao começa a jogar um videogame de realidade virtual chamado *Três Corpos*. O mundo do
jogo orbita **três sóis**. Às vezes o planeta atravessa uma **Era Estável**, com dias e estações
regulares, e a civilização floresce; de repente entra numa **Era Caótica**: os sóis somem por anos ou
aparecem juntos e queimam tudo. A cada nova rodada do jogo, a civilização recomeça e tenta resolver
um único problema: **prever o movimento dos sóis**.

A parte mais "Cálculo Numérico" do livro é uma rodada em que personagens inspirados em **Newton** e
**von Neumann** convencem o imperador Qin Shi Huang de que o movimento pode ser *calculado*: basta
escrever as equações diferenciais e fazer contas suficientes. Como não existe computador, von Neumann
monta um com **milhões de soldados**: cada soldado segura bandeiras e funciona como uma porta lógica,
e os batalhões formam a unidade de cálculo e a memória. É uma explicação criativa (e correta) de
como um computador funciona. O computador humano roda por muito tempo e entrega uma previsão… que
falha.

Fora do jogo, um matemático da história também tenta atacar o problema dos três corpos com
algoritmos e supercomputadores. A conclusão a que os habitantes do mundo dos três sóis chegam move
o resto da trilogia: **o sistema não pode ser previsto a longo prazo**.

## 2. A matemática por trás

### O problema é real

Pela lei da gravitação de Newton, cada corpo $i$ (massa $m_i$, posição $\mathbf r_i$) obedece a

$$
\ddot{\mathbf r}_i = \sum_{j\neq i} G\,m_j\,\frac{\mathbf r_j-\mathbf r_i}{\lVert\mathbf r_j-\mathbf r_i\rVert^{3}},\qquad i=1,2,3.
$$

- Com **dois** corpos, Newton resolveu o problema com uma fórmula fechada: as órbitas são elipses (Kepler).
- Com **três**, não existe fórmula geral. Bruns (1887) e Poincaré (1890) mostraram que não existem
  integrais "suficientes" para resolver o sistema, e Poincaré descobriu ali o que hoje chamamos de **caos**.
  Sundman (1912) chegou a escrever uma série convergente, mas ela converge tão devagar que é inútil na prática.
- Ainda assim, existem soluções **especiais e estáveis**: Euler e Lagrange (século XVIII) e a famosa
  **órbita em oito**, encontrada numericamente por Moore (1993) e demonstrada por Chenciner e Montgomery (2000).
  É a "Era Estável" do GIF.

Sem fórmula, a única saída é a que o livro propõe: **resolver numericamente**, exatamente o
que vemos em Cálculo Numérico.

### Como o computador resolve

Escrevendo $\mathbf y = (\mathbf r, \mathbf v)$, o sistema vira um problema de valor inicial
$\mathbf y' = F(\mathbf y)$, $\mathbf y(0)=\mathbf y_0$, e avançamos no tempo com passo $h$:

- **Euler:** $\mathbf y_{k+1} = \mathbf y_k + h\,F(\mathbf y_k)$. É simples, mas o erro é de ordem $h$.
- **Runge–Kutta 4 (RK4):** combina quatro avaliações de $F$ por passo, com erro de ordem $h^4$.

Como não conhecemos a solução exata, usamos a **energia total** (que a física diz ser constante)
para medir o erro numérico. Simulei 20 unidades de tempo com três massas iguais (G = 1):

| método | passo $h$ | erro relativo na energia |
|:-:|:-:|:-:|
| Euler | 0,01 | 4,9 (inútil) |
| Euler | 0,001 | 1,2 |
| Euler | 0,0001 | 0,51 |
| RK4 | 0,01 | 4,2 |
| RK4 | 0,005 | 0,086 |
| RK4 | 0,002 | 0,0017 |
| RK4 | **0,001** | **0,000046** |

Este é o mesmo fenômeno da **Atividade 02**: num esquema explícito, um passo grande demais
destrói a solução. Aqui ele aparece nos momentos em que dois sóis passam muito perto um do outro
e as forças ficam enormes.

### Por que nem um computador perfeito resolveria (Era Caótica)

Mesmo com RK4 e passo pequeno, o problema é **sensível às condições iniciais**. Rodei duas simulações
iguais, mudando apenas a posição inicial de um sol por $\delta$, e medi quando as previsões passam
a discordar em mais de 0,1:

| diferença inicial $\delta$ | as previsões se separam em $t \approx$ |
|:-:|:-:|
| $10^{-3}$ | 7,3 |
| $10^{-6}$ | 12,5 |
| $10^{-9}$ | 20,3 |
| $10^{-12}$ | 25,9 |

Cada vez que medimos o estado inicial **mil vezes melhor**, ganhamos apenas **~5 a 8 unidades de
tempo** de previsão: o erro cresce de forma **exponencial**. E $10^{-12}$ já está perto do limite do
próprio `float64` (épsilon de máquina ≈ $2{,}2\times10^{-16}$, **Atividade 01**). O simples
**arredondamento** de cada conta já é uma perturbação desse tamanho.

É exatamente o drama do livro: o computador de soldados do imperador poderia ser perfeito, mas
qualquer erro de medição ou de arredondamento cresce até a previsão não valer nada.
A ficção pega um resultado matemático real e transforma em tragédia.

## 3. Reproduzindo

A função `tres_corpos` (RK4) está em [`assets/gerar_gifs.py`](../assets/gerar_gifs.py). Rodando a
partir da raiz do repositório:

```python
import sys; sys.path.append("assets")
import numpy as np
from gerar_gifs import tres_corpos

r0 = np.array([[-1, 0], [1, 0], [0, 0.8]], dtype=float)    # posições iniciais
v0 = np.array([[0, -0.3], [0, 0.3], [0.15, 0]])             # velocidades iniciais
A = tres_corpos(r0, v0, h=1e-3, T=20, eps=0.05)
B = tres_corpos(r0 + [[1e-6, 0], [0, 0], [0, 0]], v0, h=1e-3, T=20, eps=0.05)

dif = np.max(np.linalg.norm(A - B, axis=2), axis=1)         # distância entre as previsões
for t in [0, 5, 10, 15, 20]:
    print(f"t = {t:2d}   diferença = {dif[int(t / 1e-3)]:.1e}")
```

> **Observação honesta:** na simulação caótica usei uma pequena *suavização* (`eps = 0.05`), que
> evita a divisão por quase zero quando dois corpos quase colidem. Isso é comum em simulações de
> gravitação. Sem ela, o passo fixo precisaria ser muito menor (ou adaptativo).
> A órbita em oito roda sem suavização.

## 4. O que aprendi

- **Ter as equações não é ter a resposta.** Na maioria dos problemas reais só existe solução numérica.
- **Passo e método importam.** O RK4 com $h=0{,}001$ conserva a energia 10 mil vezes melhor que o Euler com $h$ 10 vezes menor.
- **Erro de arredondamento não é detalhe.** Em sistemas caóticos, ele limita o quanto se pode prever, não importa o tamanho do computador.
- A ficção científica acerta a matemática: a "Era Caótica" é caos no sentido técnico de Poincaré.

## Referências

- LIU, Cixin. *O Problema dos Três Corpos*. Trad. Leonardo Alves. Rio de Janeiro: Suma, 2016.
- POINCARÉ, H. Sur le problème des trois corps et les équations de la dynamique. *Acta Mathematica*, v. 13, p. 1–270, 1890.
- CHENCINER, A.; MONTGOMERY, R. A remarkable periodic solution of the three-body problem in the case of equal masses. *Annals of Mathematics*, v. 152, p. 881–901, 2000.
- BURDEN, R. L.; FAIRES, J. D.; BURDEN, A. M. *Análise Numérica*. Tradução da 10ª ed. São Paulo: Cengage Learning, 2016. Cap. 5: Problemas de valor inicial para EDOs (Euler e Runge–Kutta).
- RUGGIERO, M. A. G.; LOPES, V. L. R. *Cálculo Numérico: aspectos teóricos e computacionais*. 2ª ed. São Paulo: Pearson Makron Books, 1996. Capítulo de soluções numéricas de EDOs.
