# Cálculo Numérico — Unifesp 2026/2

Repositório com todo o material que produzi na disciplina de **Cálculo Numérico** (Prof.ª Raquel Jahara Lobosco):
as atividades em notebooks do Google Colab, as **aulas da professora** em Colab, um **stencil de comandos básicos em Python**, a minha
**literatura matemática** e os GIFs que fizemos para visualizar os métodos.

<p align="center">
  <img src="assets/gifs/interpolacao.gif" width="48%" alt="Polinômio interpolador ganhando grau a cada novo ponto">
  <img src="assets/gifs/newton.gif" width="48%" alt="Método de Newton: retas tangentes se aproximando da raiz">
</p>

**Autor:** Nichollas Lohan · Algumas atividades foram feitas em grupo com Livia Kaori Shiba e Bruno de Carvalho (indicado em cada notebook).

---

## Sumário

1. [Guia do curso: o que aprendi](#1-guia-do-curso-o-que-aprendi)
2. [Como usar este repositório (Colab)](#2-como-usar-este-repositório-colab)
3. [Stencil — comandos básicos em Python](#3-stencil--comandos-básicos-em-python)
4. [Minha literatura matemática](#4-minha-literatura-matemática)
5. [Atividades](#5-atividades)
6. [Aulas da professora (Colab)](#6-aulas-da-professora-colab)
7. [Galeria: o curso em GIFs](#7-galeria-o-curso-em-gifs)
8. [Estrutura de pastas](#8-estrutura-de-pastas)

---

## 1. Guia do curso: o que aprendi

O caminho da disciplina, na ordem em que aconteceu (em cada etapa estão as [aulas da professora](aulas/) que a acompanham). Cada etapa usa o que veio antes: primeiro entender
que **o computador erra**, depois aprender a **achar raízes**, **resolver sistemas**, **iterar até convergir**,
**aproximar funções por polinômios** e, por fim, **integrar** usando esses polinômios.

```
 Erros e ponto flutuante ──► Zeros de funções ──► Sistemas lineares ──► Métodos iterativos ──► Interpolação ──► Integração
       (01, 02)               (I Lista, 03)          (04, 05)                 (06)               (07, 08)        (Lista teste 3)
```

<details>
<summary><b>Etapa 1 — O computador não faz conta exata</b> · Atividades 01 e 02 · Aulas 01–03</summary>

- **Truncar × arredondar:** truncar só apaga casas; arredondar olha o primeiro algarismo descartado e erra
  no máximo meia unidade da última casa. Quando o descartado é exatamente 5, arredonda-se "para o par".
- **Erro absoluto × relativo:** $E_a = |x - x_a|$ tem unidade; $E_r = E_a/|x|$ não tem e mostra o tamanho
  real do erro. Um erro de 0,001 é enorme em 0,002 e desprezível em 1000.
- **Propagação de erro:** na vazão de Hagen–Poiseuille, $Q \propto r^4$, então um erro relativo pequeno no
  raio vira um erro **4 vezes maior** na vazão.
- **Ponto flutuante:** `float32` e `float64` têm precisão e faixa limitadas (épsilon de máquina
  $\approx 2{,}2\times10^{-16}$ no `float64`). Passou do máximo, é **overflow**.
- **Estabilidade:** no esquema explícito da Atividade 02, o passo precisa respeitar
  $\Delta t \le \Delta y^2/(2\nu)$. Um passo grande demais faz os erros crescerem até explodir.

**Em uma frase:** todo resultado numérico vem com erro, e o trabalho é saber de onde ele vem e de que tamanho ele é.
</details>

<details>
<summary><b>Etapa 2 — Achar raízes: f(x) = 0</b> · I Lista e Atividade 03 · Aulas 04–06</summary>

- **Teorema do Valor Intermediário:** se $f$ é contínua e $f(a)\,f(b) < 0$, existe raiz em $(a, b)$.
  Ele garante que existe, mas não quantas nem onde.
- **Bisseção:** divide o intervalo ao meio a cada passo. É lenta, mas **sempre converge**, e dá para saber
  antes quantas iterações são necessárias: $n > \log_2\big((b-a)/\varepsilon\big)$.
- **Newton:** $x_{k+1} = x_k - f(x_k)/f'(x_k)$. É muito rápido (as casas corretas **dobram** a cada passo),
  mas precisa da derivada e pode falhar, como no **ciclo 0 → 1 → 0** da Atividade 03.
- **Secante:** troca a derivada por uma reta entre dois pontos; quase tão rápida quanto Newton.
- **Método Babilônico:** $x_{k+1} = \tfrac12(x_k + S/x_k)$ é o Newton aplicado a $x^2 - S$.
- **Critério de parada:** sempre um `tol` **e** um `max_iter`, para o programa nunca rodar para sempre.

**Em uma frase:** existe uma troca entre garantia (bisseção) e velocidade (Newton).
</details>

<details>
<summary><b>Etapa 3 — Sistemas lineares Ax = b</b> · Atividades 04 e 05 · Aulas 07 e 09</summary>

- **Eliminação de Gauss:** zerar abaixo de cada pivô com $L_i \leftarrow L_i - m\,L_k$, $m = a_{ik}/a_{kk}$,
  e depois resolver de baixo para cima (**substituição regressiva**).
- **Pivô nulo:** sem trocar linhas, o algoritmo para. Por isso bibliotecas como `numpy.linalg.solve`
  usam pivoteamento.
- **Número de soluções:** comparando o posto de $A$ com o de $[A \mid b]$: solução única, infinitas ou nenhuma.
- **Decomposição LU e Cholesky:** fatorar $A$ uma vez e reaproveitar para vários $b$ (Cholesky quando $A$ é simétrica e positiva definida).
- **Animar ajuda a entender:** ver a matriz sendo triangularizada (Manim) deixou claro o que cada operação faz.

**Em uma frase:** um algoritmo direto e exato, a menos do arredondamento, mas que exige cuidado com os pivôs.
</details>

<details>
<summary><b>Etapa 4 — Métodos iterativos</b> · Atividade 06 (Gauss–Seidel) · Aula 08 (SOR)</summary>

- **Gauss–Seidel:** isola uma incógnita por equação e **usa na hora** os valores recém-calculados:
  $x_i = \big(b_i - \sum_{j\ne i} a_{ij}x_j\big)/a_{ii}$.
- **Convergência:** é garantida quando $A$ é **diagonalmente dominante** (o elemento da diagonal é maior que a
  soma dos outros da linha).
- **SOR:** o Gauss–Seidel com um fator de relaxação $\omega$, que pode acelerar a convergência.
- **Erro em escala log:** uma reta descendo no gráfico do erro significa que cada iteração reduz o erro
  pelo mesmo fator.

**Em uma frase:** em vez de resolver de uma vez, chega-se na resposta aos poucos, e é preciso saber quando parar.
</details>

<details>
<summary><b>Etapa 5 — Interpolação: preencher valores entre medições</b> · Atividades 07 e 08 · Aulas 10–13</summary>

- **Unicidade:** por $n+1$ pontos com $x_i$ distintos passa **um único** polinômio de grau $\le n$.
  Lagrange, Newton e `numpy` são só formas diferentes de escrevê-lo.
- **Lagrange:** $P(x) = \sum y_i L_i(x)$, com cada $L_i$ valendo 1 no seu nó e 0 nos outros.
- **Newton (diferenças divididas):** reaproveita as contas quando entra um ponto novo, e a diferença entre
  graus vizinhos serve como **estimativa** do erro.
- **Erro:** $f(x) - P_n(x) = \dfrac{f^{(n+1)}(\xi)}{(n+1)!}\prod (x - x_i)$ depende da função **e** dos nós.
- **Cuidado com grau alto:** com muitos nós igualmente espaçados, o polinômio oscila nas pontas (**fenômeno de Runge**).
  Interpolar ≠ extrapolar, e para dados com ruído a **regressão** costuma ser melhor.

**Em uma frase:** passar pelos pontos não garante representar bem a função entre eles.
</details>

<details>
<summary><b>Etapa 6 — Integração numérica</b> · Lista para o teste 3 (resolvida à mão) · Aula 14</summary>

- **Ideia:** trocar $f$ por polinômios simples em cada pedaço e integrar esses polinômios.
- **Ponto médio e trapézios:** o erro cai como $h^2$ (com metade do passo, o erro fica ~4 vezes menor).
- **Simpson 1/3:** usa parábolas, precisa de $n$ **par** e é exato até para polinômios de grau 3.
- **Unidades importam:** a integral de uma concentração (mg/L) vezes uma vazão (L/min) no tempo (min) dá uma **massa** (mg).

**Em uma frase:** integrar numericamente é interpolar e somar áreas.
</details>

<details>
<summary><b>Ferramentas que aprendi pelo caminho</b></summary>

- **Python** com `numpy` (vetores, matrizes, polinômios), `matplotlib` (gráficos, escala log) e `pandas` (tabelas).
- **Google Colab** para rodar e compartilhar notebooks, e **GitHub** para organizar e versionar tudo.
- **Animações:** `FuncAnimation` + `PillowWriter` para GIFs e **Manim** para a eliminação de Gauss.
- **Conferir sempre:** comparar com a conta à mão e com uma biblioteca (`numpy.linalg.solve`, `Polynomial.fit`).
</details>

### O que eu levo da disciplina

1. **O computador erra, mas o erro pode ser medido e controlado.** Erro absoluto, relativo, épsilon de máquina, tolerância.
2. **Rápido nem sempre é melhor que garantido.** Newton × bisseção, Simpson × trapézios: cada método tem seu custo e sua garantia.
3. **Todo método iterativo precisa de critério de parada** e de um limite de iterações.
4. **O tamanho do passo importa.** Passo grande demais destrói a solução (Atividade 02 e a simulação dos três corpos).
5. **Ver antes de confiar.** Gráficos e GIFs mostraram coisas que a tabela de números escondia: o ciclo do Newton,
   as oscilações de Runge, o caos dos três corpos.

## 2. Como usar este repositório (Colab)

Todos os notebooks rodam no **Google Colab**, sem instalar nada: clique no selo
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](#5-atividades) de qualquer atividade ou aula.

<p align="center"><img src="assets/gifs/colab_guia.gif" width="640" alt="Guia em 5 passos: abrir no Colab, executar tudo, alterar parâmetros e salvar"></p>

| Passo | O que fazer |
|---|---|
| 1 | Clique em **Open in Colab** (abre uma cópia sua; o repositório não é alterado). |
| 2 | **Ambiente de execução → Executar tudo** (`Ctrl+F9`). Ou `Shift+Enter` célula por célula. |
| 3 | Altere os dados/funções nas células de parâmetros e rode de novo para explorar. |
| 4 | GIFs, tabelas e CSVs gerados aparecem no **painel de arquivos** (ícone de pasta) para baixar. |
| 5 | Para guardar suas alterações: **Arquivo → Salvar uma cópia no Drive**. |

Para rodar localmente: `pip install numpy matplotlib pandas pillow jupyter` e `jupyter notebook`.
A Atividade 04 também usa [Manim](https://www.manim.community/) (o próprio notebook instala).

## 3. Stencil — comandos básicos em Python

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/stencil/stencil_comandos_basicos_python.ipynb)
&nbsp;[`stencil/stencil_comandos_basicos_python.ipynb`](stencil/stencil_comandos_basicos_python.ipynb)
· 📄 **PDF:** [`stencil/stencil_comandos_basicos_python.pdf`](stencil/stencil_comandos_basicos_python.pdf)

Folha de consulta para abrir ao lado de qualquer atividade. Cada seção tem o comando mínimo, um
exemplo que roda e onde ele aparece na disciplina:

variáveis e `print` formatado · operadores e `math` · listas/tuplas/dicionários · `if` (critérios de parada) ·
`for`/`while` (métodos iterativos) · funções e `lambda` · **NumPy** (vetores, matrizes, `linalg.solve`, polinômios) ·
**ponto flutuante** (épsilon da máquina, truncamento × arredondamento, erros) · **Matplotlib** (inclusive escala log) ·
**Pandas** (tabelas de iterações) · **GIFs** com `FuncAnimation` · bisseção completa em poucas linhas ·
erros comuns e atalhos do Colab.

## 4. Minha literatura matemática

📖 [`literatura/README.md`](literatura/README.md) — ***O Problema dos Três Corpos*, de Liu Cixin**

<img src="assets/gifs/tres_corpos.gif" width="760" alt="Órbita estável em oito ao lado de duas simulações caóticas que começam quase iguais e divergem">

No livro de ficção científica, uma civilização num planeta com três sóis tenta prever o movimento
deles, chegando a montar um "computador" feito de milhões de soldados. A página traz um **trecho do capítulo 16**, em que o
matemático Wei Cheng explica o problema imaginando uma, duas e três esferas no espaço, e uma tabela que lê
cada parte do trecho com a matemática do curso. O texto mostra que o
drama tem base matemática real: o problema dos três corpos não tem fórmula fechada e só se resolve
numericamente (**Euler × RK4**, escolha do passo $h$). Além disso, é **caótico**: simulando em
Python, cada ganho de 1000× na precisão inicial rende só ~5 a 8 unidades de tempo de previsão.
O texto liga o livro aos erros de arredondamento, à estabilidade e aos métodos iterativos vistos no curso.

## 5. Atividades

Em ordem cronológica, na pasta [`atividades/`](atividades/). Cada arquivo começa com o número da atividade.

| # | No Classroom | Tema | Conteúdo | Notebook |
|:-:|---|---|---|---|
| 01 | Atividade I | **Erros, truncamento e arredondamento** | Erro absoluto/relativo, medidas de pressão arterial, vazão de Hagen–Poiseuille, GIF da sensibilidade ao raio (+ [tabelas e gráficos](atividades/01_tabelas_e_graficos.zip)) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/01_erros_truncamento_arredondamento.ipynb) [`01_erros_truncamento_arredondamento.ipynb`](atividades/01_erros_truncamento_arredondamento.ipynb) |
| 02 | Atividade II — Overflow | **Estabilidade e overflow** | Esquema explícito para escoamento de Couette, condição de estabilidade, `float32` × `float64`, refinamento de malha | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/02_estabilidade_overflow.ipynb) [`02_estabilidade_overflow.ipynb`](atividades/02_estabilidade_overflow.ipynb) |
| 03 | Atividade III | **Zeros de funções** | Bisseção, Newton e Secante, critérios de parada, tabela comparativa, casos de falha (ciclo do Newton), GIFs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/03_zeros_de_funcoes.ipynb) [`03_zeros_de_funcoes.ipynb`](atividades/03_zeros_de_funcoes.ipynb) |
| 04 | Animação da Eliminação de Gauss | **Eliminação de Gauss animada** | Triangularização + substituição regressiva passo a passo, animação com Manim | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/04_eliminacao_de_gauss.ipynb) [`04_eliminacao_de_gauss.ipynb`](atividades/04_eliminacao_de_gauss.ipynb) |
| 05 | Sistemas Lineares | **Sistemas lineares** | Lista de exercícios: eliminação de Gauss à mão e implementação numérica | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/05_sistemas_lineares.ipynb) [`05_sistemas_lineares.ipynb`](atividades/05_sistemas_lineares.ipynb) |
| 06 | Gauss–Seidel (19/10) | **Gauss–Seidel** | Método iterativo, tabela de iterações, gráficos de convergência, dominância diagonal (+ [PDF entregue](atividades/06_gauss_seidel_entrega.pdf)) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/06_gauss_seidel.ipynb) [`06_gauss_seidel.ipynb`](atividades/06_gauss_seidel.ipynb) |
| 07 | Polinômio de Lagrange | **Polinômio de Lagrange** | Funções-base, exemplo à mão ($\ln 3$), implementação, GIF do polinômio sendo montado, erro de interpolação, unicidade | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/07_polinomio_de_lagrange.ipynb) [`07_polinomio_de_lagrange.ipynb`](atividades/07_polinomio_de_lagrange.ipynb) |
| 08 | Erro interpolação | **Interpolação polinomial** | Atividade guiada: nós e grau, validação, comparação de ferramentas, sensibilidade a uma medição, Runge, interpolação × regressão | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividades/08_interpolacao_polinomial.ipynb) [`08_interpolacao_polinomial.ipynb`](atividades/08_interpolacao_polinomial.ipynb) |

## 6. Aulas da professora (Colab)

📚 [`aulas/`](aulas/) — os 14 notebooks das aulas práticas da Prof.ª Raquel, copiados do repositório dela,
[rjlobosco/unifesp](https://github.com/rjlobosco/unifesp), sem alterações e renomeados na ordem do curso.
O [índice da pasta](aulas/README.md) tem data, tema, selo do Colab e link para o original de cada um.

| Etapa | Aulas |
|---|---|
| Erros e ponto flutuante | 01 Erros computacionais · 02 Cancelamento numérico · 03 Bases numéricas |
| Zeros de funções | 04 TVI e bisseção · 05 Ponto fixo e método babilônico · 06 Newton e secantes |
| Sistemas lineares | 07 Gauss e LU · 08 SOR · 09 Cholesky |
| Interpolação | 10 Lagrange · 11 Atividade explanatória · 12 Continuação · 13 Erros na interpolação |
| Integração | 14 Integração numérica |

## 7. Galeria: o curso em GIFs

| | |
|:-:|:-:|
| <img src="assets/gifs/atv1_erros.gif" width="100%"><br>**01** · Erro relativo da vazão ao variar o raio | <img src="assets/gifs/bissecao.gif" width="100%"><br>**03** · Bisseção: o intervalo encolhendo |
| <img src="assets/gifs/newton.gif" width="100%"><br>**03** · Newton: tangentes até a raiz | <img src="assets/gifs/secante.gif" width="100%"><br>**03** · Secante: retas por dois pontos |
| <img src="assets/gifs/newton_ciclo.gif" width="100%"><br>**03** · Quando o Newton falha: ciclo 0 → 1 → 0 | <img src="assets/gifs/gauss_seidel.gif" width="100%"><br>**06** · Gauss–Seidel convergindo para (1, 2, −1) |
| <img src="assets/gifs/interpolacao.gif" width="100%"><br>**08** · Cada novo nó sobe o grau do polinômio | <img src="assets/gifs/runge.gif" width="100%"><br>**08** · Fenômeno de Runge: mais pontos, mais oscilação |
| <img src="assets/gifs/lagrange.gif" width="100%"><br>**07** · Lagrange: somando $y_i L_i(x)$ termo a termo | <img src="assets/gifs/tres_corpos.gif" width="100%"><br>**Literatura** · Três corpos: estável × caótico |

Os GIFs das atividades 01, 03 e 07 foram gerados dentro dos próprios notebooks; os demais por
[`assets/gerar_gifs.py`](assets/gerar_gifs.py) (`python assets/gerar_gifs.py`).

## 8. Estrutura de pastas

```
CalculoNumerico/
├── README.md                     ← você está aqui
├── atividades/                   ← minhas atividades, 01 a 08
│   ├── 01_erros_truncamento_arredondamento.ipynb   (+ 01_tabelas_e_graficos.zip)
│   ├── 02_estabilidade_overflow.ipynb
│   ├── 03_zeros_de_funcoes.ipynb
│   ├── 04_eliminacao_de_gauss.ipynb
│   ├── 05_sistemas_lineares.ipynb
│   ├── 06_gauss_seidel.ipynb                       (+ 06_gauss_seidel_entrega.pdf)
│   ├── 07_polinomio_de_lagrange.ipynb
│   └── 08_interpolacao_polinomial.ipynb
├── aulas/                        ← aulas da professora em Colab, 01 a 14 (com índice)
├── stencil/                      ← comandos básicos em Python: notebook + PDF para imprimir
├── literatura/                   ← minha literatura matemática: O Problema dos Três Corpos
└── assets/
    ├── gerar_gifs.py             ← script que gera os GIFs novos
    ├── tabela_resultados_atividade_3.png
    └── gifs/
```

As listas de exercícios (I Lista e Lista para o teste 3) e as atividades "impresso" (Atividades 1–3 e Testes 1–3) foram resolvidas à mão e entregues em papel, por isso não estão aqui.
