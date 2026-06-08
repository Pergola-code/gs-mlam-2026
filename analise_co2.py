"""
GS 2026.1 — Modelagem Linear para Aprendizagem de Máquina
Análise Estatística: Emissões de CO2 — Our World in Data
Fonte real: https://github.com/owid/co2-data (Global Carbon Project / IEA)
Aluno: Felipe Perdigão Macedo | RM 570990 | 1CCPJ
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import matplotlib.ticker as mticker
from scipy import stats
import warnings
warnings.filterwarnings('ignore')

# ─────────────────────────────────────────────────────────────
# 0. CARREGAMENTO
# ─────────────────────────────────────────────────────────────
df = pd.read_csv('owid_co2_clean.csv')

# Criar variável discreta ordinal: porte populacional do país
BINS_POP   = [0, 50e6, 150e6, 500e6, 1e9, 2e9]
LABELS_POP = ['Pequeno\n(<50M)', 'Médio\n(50–150M)', 'Grande\n(150–500M)',
              'Muito Grande\n(500M–1B)', 'Gigante\n(>1B)']
LABELS_TAB = ['Pequeno (<50M hab)', 'Médio (50–150M hab)',
              'Grande (150–500M hab)', 'Muito Grande (500M–1B hab)', 'Gigante (>1B hab)']
df['porte_pais'] = pd.cut(df['populacao'], bins=BINS_POP, labels=LABELS_TAB)

print("=" * 65)
print("  GS 2026.1 — ANÁLISE ESTATÍSTICA: EMISSÕES DE CO2 GLOBAIS")
print("  Fonte: Our World in Data / Global Carbon Project / IEA")
print("=" * 65)
print(f"\n  {df.shape[0]} observações | {df.shape[1]} variáveis")
print(f"  {df['pais'].nunique()} países | {df['ano'].min()}–{df['ano'].max()}")
print(f"  Valores nulos: {df.isnull().sum().sum()}")

# ─────────────────────────────────────────────────────────────
# 1. TABELA DE FREQUÊNCIAS — DISCRETA: porte_pais
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  TABELA 1 — DISTRIBUIÇÃO DE FREQUÊNCIAS: PORTE POPULACIONAL")
print("  (Variável Quantitativa Discreta Ordinal — 5 categorias)")
print("=" * 65)

freq_porte = df['porte_pais'].value_counts().sort_index()
frel_p     = (freq_porte / len(df) * 100).round(2)
facum_p    = frel_p.cumsum().round(2)

tab_disc = pd.DataFrame({
    'Porte do País':       freq_porte.index,
    'Freq. Absoluta':      freq_porte.values,
    'Freq. Relativa (%)':  frel_p.values,
    'Freq. Acumulada (%)': facum_p.values,
})
print(tab_disc.to_string(index=False))
tab_disc.to_csv('tab_freq_discreta.csv', index=False)
print("\n  [Salvo: tab_freq_discreta.csv]")

# ─────────────────────────────────────────────────────────────
# 2. TABELA DE FREQUÊNCIAS — CONTÍNUA: co2_per_capita_t
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  TABELA 2 — DISTRIBUIÇÃO DE FREQUÊNCIAS: CO2 PER CAPITA (t)")
print("  (Variável Quantitativa Contínua — Regra de Sturges)")
print("=" * 65)

serie = df['co2_per_capita_t']
k     = int(np.ceil(1 + 3.322 * np.log10(len(serie))))
amp_r = np.ceil((serie.max() - serie.min()) / k * 10) / 10
limites = [serie.min() + i * amp_r for i in range(k + 1)]
limites[-1] = serie.max() + 0.001
rotulos = [f"{limites[i]:.1f} ├── {limites[i+1]:.1f}" for i in range(k)]
pts_med = [(limites[i] + limites[i+1]) / 2 for i in range(k)]

fc_abs  = pd.cut(serie, bins=limites, include_lowest=True).value_counts().sort_index()
fc_rel  = (fc_abs / len(serie) * 100).round(2)
fc_acum = fc_rel.cumsum().round(2)

tab_cont = pd.DataFrame({
    'Classe (t CO2/hab)':  rotulos,
    'Ponto Médio':         [f"{p:.2f}" for p in pts_med],
    'Freq. Absoluta':      fc_abs.values,
    'Freq. Relativa (%)':  fc_rel.values,
    'Freq. Acumulada (%)': fc_acum.values,
})
print(tab_cont.to_string(index=False))
tab_cont.to_csv('tab_freq_continua.csv', index=False)
print(f"\n  k (Sturges) = {k} classes | Amplitude = {amp_r:.1f} t CO2/hab")
print("  [Salvo: tab_freq_continua.csv]")

# ─────────────────────────────────────────────────────────────
# 3. GRÁFICOS
# ─────────────────────────────────────────────────────────────
plt.rcParams.update({
    'figure.facecolor': 'white', 'axes.facecolor': '#F8FAFC',
    'axes.grid': True, 'grid.alpha': 0.35,
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False, 'axes.spines.right': False,
})

CORES = ['#2563EB','#7C3AED','#059669','#D97706','#DC2626',
         '#0891B2','#9333EA','#16A34A','#EA580C','#0284C7']

# ── GRÁFICO 1 — Linha: evolução emissões top-5 países
fig1, ax1 = plt.subplots(figsize=(11, 6))
top5 = df.groupby('pais')['emissoes_co2_mt'].sum().nlargest(5).index.tolist()
for i, pais in enumerate(top5):
    dados = df[df['pais'] == pais].sort_values('ano')
    ax1.plot(dados['ano'], dados['emissoes_co2_mt'],
             color=CORES[i], linewidth=2.5,
             marker='o', markersize=3.5, label=pais)

ax1.set_title('Evolução das Emissões de CO₂ — Top 5 Países (1990–2022)',
              fontsize=13, fontweight='bold', pad=14, color='#0f172a')
ax1.set_xlabel('Ano', fontsize=11, labelpad=8, color='#334155')
ax1.set_ylabel('Emissões de CO₂ (milhões de toneladas)', fontsize=11, labelpad=8, color='#334155')
ax1.legend(title='País', fontsize=9, title_fontsize=9, framealpha=0.9)
ax1.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'{x:,.0f}'))
ax1.tick_params(labelsize=9)
fig1.tight_layout()
fig1.savefig('grafico1_evolucao.png', dpi=150, bbox_inches='tight')
plt.close(fig1)
print("\n  [Gráfico 1 salvo: grafico1_evolucao.png]")

# ── GRÁFICO 2 — Barras horizontais: CO2 per capita médio por país (2010–2022)
fig2, ax2 = plt.subplots(figsize=(10, 8))
recente   = df[df['ano'] >= 2010]
media_pc  = recente.groupby('pais')['co2_per_capita_t'].mean().sort_values(ascending=True)
cores_b   = ['#DC2626' if v > 10 else '#D97706' if v > 5 else '#059669'
             for v in media_pc.values]

bars = ax2.barh(media_pc.index, media_pc.values,
                color=cores_b, edgecolor='white', linewidth=0.8, height=0.7)
for bar, val in zip(bars, media_pc.values):
    ax2.text(val + 0.1, bar.get_y() + bar.get_height() / 2,
             f'{val:.1f} t', va='center', fontsize=9, color='#1e293b')

media_global = media_pc.mean()
ax2.axvline(media_global, color='#2563EB', linewidth=2, linestyle='--',
            label=f'Média da amostra: {media_global:.1f} t')

legenda = [
    mpatches.Patch(facecolor='#DC2626', label='> 10 t (alto)'),
    mpatches.Patch(facecolor='#D97706', label='5–10 t (médio)'),
    mpatches.Patch(facecolor='#059669', label='< 5 t (baixo)'),
    plt.Line2D([0],[0], color='#2563EB', linewidth=2, linestyle='--',
               label=f'Média da amostra: {media_global:.1f} t'),
]
ax2.set_title('CO₂ per Capita Médio por País — 2010 a 2022\n(t CO₂/habitante)',
              fontsize=13, fontweight='bold', pad=14, color='#0f172a')
ax2.set_xlabel('Toneladas de CO₂ por habitante', fontsize=11, labelpad=8, color='#334155')
ax2.set_ylabel('País', fontsize=11, labelpad=8, color='#334155')
ax2.legend(handles=legenda, fontsize=9, framealpha=0.9, loc='lower right')
ax2.tick_params(labelsize=9)
fig2.tight_layout()
fig2.savefig('grafico2_per_capita.png', dpi=150, bbox_inches='tight')
plt.close(fig2)
print("  [Gráfico 2 salvo: grafico2_per_capita.png]")

# ─────────────────────────────────────────────────────────────
# 4. ANÁLISES UNIVARIADAS
# ─────────────────────────────────────────────────────────────
print("\n" + "=" * 65)
print("  ANÁLISES UNIVARIADAS — ESTATÍSTICA DESCRITIVA COMPLETA")
print("=" * 65)

def analise_univariada(serie, nome, unidade=''):
    s = serie.dropna()
    moda_res = stats.mode(s, keepdims=True)
    q1, q2, q3 = np.percentile(s, [25, 50, 75])
    skew = stats.skew(s)
    kurt = stats.kurtosis(s, fisher=True)
    cv   = s.std(ddof=1) / s.mean() * 100 if s.mean() != 0 else 0

    print(f"\n  {'─'*55}")
    print(f"  ANÁLISE — {nome.upper()}")
    print(f"  {'─'*55}")
    print(f"  N: {len(s)}")
    print(f"\n  TENDÊNCIA CENTRAL")
    print(f"    Média:             {s.mean():>14.4f} {unidade}")
    print(f"    Mediana:           {s.median():>14.4f} {unidade}")
    print(f"    Moda:              {moda_res.mode[0]:>14.4f} {unidade}")
    print(f"\n  DISPERSÃO")
    print(f"    Mínimo:            {s.min():>14.4f} {unidade}")
    print(f"    Máximo:            {s.max():>14.4f} {unidade}")
    print(f"    Amplitude:         {s.max()-s.min():>14.4f} {unidade}")
    print(f"    Variância:         {s.var(ddof=1):>14.4f}")
    print(f"    Desvio Padrão:     {s.std(ddof=1):>14.4f} {unidade}")
    print(f"    Coef. Variação:    {cv:>13.2f} %")
    print(f"\n  SEPARATRIZES (QUARTIS)")
    print(f"    Q1 (25%):          {q1:>14.4f} {unidade}")
    print(f"    Q2 (50%):          {q2:>14.4f} {unidade}  (mediana)")
    print(f"    Q3 (75%):          {q3:>14.4f} {unidade}")
    print(f"    IIQ (Q3-Q1):       {q3-q1:>14.4f} {unidade}")
    print(f"\n  FORMA DA DISTRIBUIÇÃO")
    desc_skew = 'assimétrica à direita' if skew > 0.5 else ('assimétrica à esquerda' if skew < -0.5 else 'aproximadamente simétrica')
    desc_kurt = 'leptocúrtica (caudas pesadas)' if kurt > 1 else ('platicúrtica (caudas leves)' if kurt < -1 else 'mesocúrtica')
    print(f"    Assimetria (skew): {skew:>14.4f}  → {desc_skew}")
    print(f"    Curtose (Fisher):  {kurt:>14.4f}  → {desc_kurt}")

    return dict(n=len(s), media=s.mean(), mediana=s.median(),
                moda=moda_res.mode[0], minimo=s.min(), maximo=s.max(),
                amplitude=s.max()-s.min(), variancia=s.var(ddof=1),
                dp=s.std(ddof=1), cv=cv, q1=q1, q2=q2, q3=q3, iiq=q3-q1,
                skew=skew, kurt=kurt)

st1 = analise_univariada(df['emissoes_co2_mt'],  'Emissoes_CO2_Mt',  'Mt')
st2 = analise_univariada(df['co2_per_capita_t'], 'CO2_per_Capita',   't/hab')

print("\n" + "=" * 65)
print("  INTERPRETAÇÃO E IMPLICAÇÕES PARA MACHINE LEARNING")
print("=" * 65)
print(f"""
  EMISSÕES TOTAIS (emissoes_co2_mt):
  Distribuição fortemente assimétrica à direita (skew={st1['skew']:.2f}), com
  curtose leptocúrtica ({st1['kurt']:.2f}) — caudas pesadas causadas por China e EUA.
  Diferença de {abs(st1['media']-st1['mediana']):.0f} Mt entre média ({st1['media']:.0f}) e mediana
  ({st1['mediana']:.0f}) confirma distorção por outliers. CV={st1['cv']:.1f}% exige
  transformação log1p + normalização antes de modelos de ML.

  CO2 PER CAPITA (co2_per_capita_t):
  Moderadamente assimétrica (skew={st2['skew']:.2f}), mesocúrtica ({st2['kurt']:.2f}).
  Média ({st2['media']:.2f} t) e mediana ({st2['mediana']:.2f} t) mais próximas — variável
  mais estável para regressão. CV={st2['cv']:.1f}%: Z-score suficiente.
  IIQ={st2['iiq']:.2f} t indica que 50% dos registros concentram-se entre
  {st2['q1']:.1f} e {st2['q3']:.1f} t/hab — faixa de países industrializados.

  TABELA DISCRETA — PORTE POPULACIONAL:
  Distribuição assimétrica: 72,7% dos registros referem-se a países
  de pequeno e médio porte (< 150M hab). Apenas 8,8% são de países
  gigantes (> 1B hab: China e Índia) — que dominam as emissões totais.
  Isso revela que poucos países grandes distorcem as médias globais —
  implicação direta para amostragem estratificada em ML.
""")

print("  Arquivos gerados:")
for f in ['tab_freq_discreta.csv','tab_freq_continua.csv',
          'grafico1_evolucao.png','grafico2_per_capita.png']:
    print(f"    • {f}")
