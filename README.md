# Cálculo Numérico — Unifesp 2026/2

Repositório com todo o material que produzi na disciplina de **Cálculo Numérico** (Prof.ª Raquel Jahara Lobosco):
as atividades em notebooks do Google Colab, um **stencil de comandos básicos em Python**, a minha
**literatura matemática** e os GIFs que fizemos para visualizar os métodos.

<p align="center">
  <img src="assets/gifs/interpolacao.gif" width="48%" alt="Polinômio interpolador ganhando grau a cada novo ponto">
  <img src="assets/gifs/newton.gif" width="48%" alt="Método de Newton: retas tangentes se aproximando da raiz">
</p>

**Autor:** Nichollas Lohan · Algumas atividades foram feitas em grupo com Livia Kaori Shiba e Bruno de Carvalho (indicado em cada notebook).

---

## Sumário

1. [Como usar este repositório (Colab)](#1-como-usar-este-repositório-colab)
2. [Stencil — comandos básicos em Python](#2-stencil--comandos-básicos-em-python)
3. [Minha literatura matemática](#3-minha-literatura-matemática)
4. [Atividades](#4-atividades)
5. [Galeria: o curso em GIFs](#5-galeria-o-curso-em-gifs)
6. [Estrutura de pastas](#6-estrutura-de-pastas)

---

## 1. Como usar este repositório (Colab)

Todos os notebooks rodam no **Google Colab**, sem instalar nada: clique no selo
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](#4-atividades) de qualquer atividade.

<p align="center"><img src="assets/gifs/colab_guia.gif" width="640" alt="Guia em 5 passos: abrir no Colab, executar tudo, alterar parâmetros e salvar"></p>

| Passo | O que fazer |
|---|---|
| 1 | Clique em **Open in Colab** (abre uma cópia sua; o repositório não é alterado). |
| 2 | **Ambiente de execução → Executar tudo** (`Ctrl+F9`). Ou `Shift+Enter` célula por célula. |
| 3 | Altere os dados/funções nas células de parâmetros e rode de novo para explorar. |
| 4 | GIFs, tabelas e CSVs gerados aparecem no **painel de arquivos** (ícone de pasta) para baixar. |
| 5 | Para guardar suas alterações: **Arquivo → Salvar uma cópia no Drive**. |

Para rodar localmente: `pip install numpy matplotlib pandas pillow jupyter` e `jupyter notebook`.
A Atividade 05 também usa [Manim](https://www.manim.community/) (o próprio notebook instala).

## 2. Stencil — comandos básicos em Python

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/stencil/stencil_comandos_basicos_python.ipynb)
&nbsp;[`stencil/stencil_comandos_basicos_python.ipynb`](stencil/stencil_comandos_basicos_python.ipynb)

Folha de consulta para abrir ao lado de qualquer atividade. Cada seção tem o comando mínimo, um
exemplo que roda e onde ele aparece na disciplina:

variáveis e `print` formatado · operadores e `math` · listas/tuplas/dicionários · `if` (critérios de parada) ·
`for`/`while` (métodos iterativos) · funções e `lambda` · **NumPy** (vetores, matrizes, `linalg.solve`, polinômios) ·
**ponto flutuante** (épsilon da máquina, truncamento × arredondamento, erros) · **Matplotlib** (inclusive escala log) ·
**Pandas** (tabelas de iterações) · **GIFs** com `FuncAnimation` · bisseção completa em poucas linhas ·
erros comuns e atalhos do Colab.

## 3. Minha literatura matemática

📖 [`literatura/README.md`](literatura/README.md) — ***O Problema dos Três Corpos*, de Liu Cixin**

<img src="assets/gifs/tres_corpos.gif" width="760" alt="Órbita estável em oito ao lado de duas simulações caóticas que começam quase iguais e divergem">

No livro de ficção científica, uma civilização num planeta com três sóis tenta prever o movimento
deles, chegando a montar um "computador" feito de milhões de soldados. O texto mostra que o
drama tem base matemática real: o problema dos três corpos não tem fórmula fechada e só se resolve
numericamente (**Euler × RK4**, escolha do passo $h$). Além disso, é **caótico**: simulando em
Python, cada ganho de 1000× na precisão inicial rende só ~5 a 8 unidades de tempo de previsão.
O texto liga o livro aos erros de arredondamento, à estabilidade e aos métodos iterativos vistos no curso.

## 4. Atividades

Em ordem cronológica. Os arquivos ficam na raiz do repositório com os **mesmos nomes dos links entregues no Classroom**.

| # | No Classroom | Tema | Conteúdo | Notebook |
|:-:|---|---|---|---|
| 01 | Atividade I | **Erros, truncamento e arredondamento** | Erro absoluto/relativo, medidas de pressão arterial, vazão de Hagen–Poiseuille, GIF da sensibilidade ao raio | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/Atividade1_CN.ipynb) [`Atividade1_CN.ipynb`](Atividade1_CN.ipynb) |
| 02 | Atividade II — Overflow | **Estabilidade e overflow** | Esquema explícito para escoamento de Couette, condição de estabilidade, `float32` × `float64`, refinamento de malha | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/Atividade2_CN.ipynb) [`Atividade2_CN.ipynb`](Atividade2_CN.ipynb) |
| 03 | I Lista de Exercícios | **Truncamento, Babilônico, TVI e bisseção** | 19 exercícios resolvidos à mão e conferidos em código (`Decimal` para arredondar "para o par"), tabelas de iterações | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/lista_1_truncamento_babilonico_bissecao.ipynb) [`lista_1_truncamento_babilonico_bissecao.ipynb`](lista_1_truncamento_babilonico_bissecao.ipynb) |
| 04 | Atividade III | **Zeros de funções** | Bisseção, Newton e Secante, critérios de parada, tabela comparativa, casos de falha (ciclo do Newton), GIFs | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividade_3.ipynb) [`atividade_3.ipynb`](atividade_3.ipynb) |
| 05 | Animação da Eliminação de Gauss | **Eliminação de Gauss animada** | Triangularização + substituição regressiva passo a passo, animação com Manim | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/gauss_eliminacao.ipynb) [`gauss_eliminacao.ipynb`](gauss_eliminacao.ipynb) |
| 06 | Sistemas Lineares | **Sistemas lineares** | Lista de exercícios: eliminação de Gauss à mão e implementação numérica | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/atividade_5_sistemas_lineares.ipynb) [`atividade_5_sistemas_lineares.ipynb`](atividade_5_sistemas_lineares.ipynb) |
| 07 | Gauss–Seidel (19/10) | **Gauss–Seidel** | Método iterativo, tabela de iterações, gráficos de convergência, dominância diagonal (+ PDF entregue) | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/Atividade_19/10_Gauss_Seidel.ipynb) [`10_Gauss_Seidel.ipynb`](Atividade_19/10_Gauss_Seidel.ipynb) |
| 08 | Polinômio de Lagrange | **Polinômio de Lagrange** | Funções-base, exemplo à mão ($\ln 3$), implementação, GIF do polinômio sendo montado, erro de interpolação, unicidade | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/polinomio_de_lagrange.ipynb) [`polinomio_de_lagrange.ipynb`](polinomio_de_lagrange.ipynb) |
| 09 | Erro interpolação | **Interpolação polinomial** | Atividade guiada: nós e grau, validação, comparação de ferramentas, sensibilidade a uma medição, Runge, interpolação × regressão | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/Interpolacao_Polinomial_Nichollas_Lohan.ipynb) [`Interpolacao_Polinomial_Nichollas_Lohan.ipynb`](Interpolacao_Polinomial_Nichollas_Lohan.ipynb) |
| 10 | Lista para o teste 3 | **Interpolação e integração numérica** | Linear, Lagrange, diferenças divididas de Newton, ponto médio, trapézios, Simpson 1/3 e questão integradora com dados experimentais | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/niclohan/CalculoNumerico/blob/main/lista_teste_3_interpolacao_integracao.ipynb) [`lista_teste_3_interpolacao_integracao.ipynb`](lista_teste_3_interpolacao_integracao.ipynb) |

## 5. Galeria: o curso em GIFs

| | |
|:-:|:-:|
| <img src="assets/gifs/atv1_erros.gif" width="100%"><br>**01** · Erro relativo da vazão ao variar o raio | <img src="assets/gifs/bissecao.gif" width="100%"><br>**04** · Bisseção: o intervalo encolhendo |
| <img src="assets/gifs/newton.gif" width="100%"><br>**04** · Newton: tangentes até a raiz | <img src="assets/gifs/secante.gif" width="100%"><br>**04** · Secante: retas por dois pontos |
| <img src="assets/gifs/newton_ciclo.gif" width="100%"><br>**04** · Quando o Newton falha: ciclo 0 → 1 → 0 | <img src="assets/gifs/gauss_seidel.gif" width="100%"><br>**07** · Gauss–Seidel convergindo para (1, 2, −1) |
| <img src="assets/gifs/interpolacao.gif" width="100%"><br>**09** · Cada novo nó sobe o grau do polinômio | <img src="assets/gifs/runge.gif" width="100%"><br>**09** · Fenômeno de Runge: mais pontos, mais oscilação |
| <img src="assets/gifs/lagrange.gif" width="100%"><br>**08** · Lagrange: somando $y_i L_i(x)$ termo a termo | <img src="assets/gifs/tres_corpos.gif" width="100%"><br>**Literatura** · Três corpos: estável × caótico |

Os GIFs das atividades 01, 04 e 08 foram gerados dentro dos próprios notebooks; os demais por
[`assets/gerar_gifs.py`](assets/gerar_gifs.py) (`python assets/gerar_gifs.py`).

## 6. Estrutura de pastas

```
CalculoNumerico/
├── README.md                                       ← você está aqui
├── stencil/                                        ← comandos básicos em Python (folha de consulta)
├── literatura/                                     ← minha literatura matemática: O Problema dos Três Corpos
├── Atividade1_CN.ipynb                             ← 01  (+ tabelas_e_graficos.zip)
├── Atividade2_CN.ipynb                             ← 02
├── lista_1_truncamento_babilonico_bissecao.ipynb   ← 03
├── atividade_3.ipynb                               ← 04
├── gauss_eliminacao.ipynb                          ← 05
├── atividade_5_sistemas_lineares.ipynb             ← 06
├── Atividade_19/                                   ← 07  (notebook + PDF entregue)
├── polinomio_de_lagrange.ipynb                     ← 08
├── Interpolacao_Polinomial_Nichollas_Lohan.ipynb   ← 09
├── lista_teste_3_interpolacao_integracao.ipynb     ← 10
└── assets/
    ├── gerar_gifs.py                               ← script que gera os GIFs novos
    └── gifs/
```

As atividades "impresso" (Atividades 1–3 e Testes 1–3) foram feitas em papel, em sala, e não estão aqui.
