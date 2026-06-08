# GS 2026.1 — Modelagem Linear para Aprendizagem de Máquina
## Análise Estatística: Emissões de CO2 Global (1990–2022)

**Aluno:** Felipe Perdigão Macedo | RM 570990 | 1CCPJ
**Disciplina:** Modelagem Linear para Aprendizagem de Máquina
**FIAP — Ciência da Computação | 2026.1**

---

## Base de dados

- **Fonte:** Our World in Data — CO2 and Greenhouse Gas Emissions
- **URL:** https://github.com/owid/co2-data
- **Dados brutos:** Global Carbon Project / IEA / UNFCCC (dados reais, auditados)
- **Arquivo:** `owid_co2_clean.csv`
- **Dimensões:** 660 linhas × 7 variáveis | 20 países | 1990–2022

### Variáveis

| Variável | Tipo | Descrição |
|---|---|---|
| pais | Qualitativa nominal | País (20 países) |
| ano | Quantitativa discreta | Ano de referência |
| emissoes_co2_mt | Quantitativa contínua | Emissões totais CO2 (Mt) |
| co2_per_capita_t | Quantitativa contínua | CO2 por habitante (t/hab) |
| populacao | Quantitativa discreta | População total |
| pib_usd | Quantitativa contínua | PIB em USD correntes |
| consumo_energia_twh | Quantitativa contínua | Consumo de energia (TWh) |

---

## Estrutura do repositório

```
├── owid_co2_clean.csv         # Dataset real (OWID/GCP/IEA)
├── owid_co2.csv               # Dataset bruto original
├── analise_co2.py             # Código principal de análise
├── gerar_relatorio_v2.py      # Gerador do relatório PDF
├── relatorio_co2.pdf          # Relatório estatístico final
├── grafico1_evolucao.png      # Gráfico de linhas (evolução temporal)
├── grafico2_per_capita.png    # Gráfico de barras (per capita por país)
├── tab_freq_discreta.csv      # Tabela de frequências (ano)
├── tab_freq_continua.csv      # Tabela de frequências (CO2 per capita)
└── README.md
```

---

## Como executar

```bash
pip install pandas numpy matplotlib scipy reportlab requests

# Análise completa
python analise_co2.py

# Gerar relatório PDF
python gerar_relatorio_v2.py
```

---

## Entregáveis cobertos

- [x] Base de dados **real** (.csv) — Our World in Data / Global Carbon Project
- [x] Tabela de frequências — discreta (ano, uniforme 3,03%/ano)
- [x] Tabela de frequências — contínua (CO2 per capita, Sturges k=11, com ponto médio)
- [x] Gráfico 1 — Linhas: evolução temporal top-5 emissores (tipo diferente de barras)
- [x] Gráfico 2 — Barras horizontais: CO2 per capita com legenda de 3 níveis
- [x] Análise univariada completa com skewness e curtose
- [x] Interpretação orientada a Machine Learning (normalização, transformações)
- [x] Relatório estatístico final em PDF
