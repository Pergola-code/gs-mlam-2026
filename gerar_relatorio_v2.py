"""Gerador do Relatório v2 — dataset real OWID CO2"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                 TableStyle, Image, PageBreak, HRFlowable)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import pandas as pd
import numpy as np
from scipy import stats

AZUL_ESC = colors.HexColor('#1e3a8a')
AZUL     = colors.HexColor('#2563eb')
AZUL_CL  = colors.HexColor('#dbeafe')
CINZA_CL = colors.HexColor('#f8fafc')
CINZA_B  = colors.HexColor('#e2e8f0')
VERDE    = colors.HexColor('#059669')
VERM     = colors.HexColor('#dc2626')
TEXTO    = colors.HexColor('#0f172a')
TEXTO_S  = colors.HexColor('#475569')

styles = getSampleStyleSheet()
def E(nome, base='Normal', **kw):
    return ParagraphStyle(nome, parent=styles[base], **kw)

S_TITU = E('T','Title', fontSize=20, textColor=AZUL_ESC, spaceAfter=6,
            alignment=TA_CENTER, fontName='Helvetica-Bold')
S_SUB  = E('S','Normal', fontSize=10, textColor=TEXTO_S, spaceAfter=4, alignment=TA_CENTER)
S_H1   = E('H1','Heading1', fontSize=13, textColor=AZUL_ESC, spaceBefore=14,
            spaceAfter=5, fontName='Helvetica-Bold')
S_H2   = E('H2','Heading2', fontSize=11, textColor=AZUL, spaceBefore=9,
            spaceAfter=4, fontName='Helvetica-Bold')
S_BODY = E('B','Normal', fontSize=10, textColor=TEXTO, leading=15,
            spaceAfter=5, alignment=TA_JUSTIFY)
S_CAP  = E('C','Normal', fontSize=8, textColor=TEXTO_S, alignment=TA_CENTER,
            spaceAfter=8, fontName='Helvetica-Oblique')
S_DEST = E('D','Normal', fontSize=10, textColor=AZUL_ESC, leading=14,
            spaceAfter=3, fontName='Helvetica-Bold')

def TS(hcor=AZUL):
    return TableStyle([
        ('BACKGROUND',(0,0),(-1,0),hcor),('TEXTCOLOR',(0,0),(-1,0),colors.white),
        ('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,0),9),
        ('ALIGN',(0,0),(-1,-1),'CENTER'),
        ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,CINZA_CL]),
        ('FONTSIZE',(0,1),(-1,-1),8),('TEXTCOLOR',(0,1),(-1,-1),TEXTO),
        ('GRID',(0,0),(-1,-1),0.4,CINZA_B),
        ('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4),
        ('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),
    ])

df = pd.read_csv('owid_co2_clean.csv')

doc = SimpleDocTemplate('relatorio_co2.pdf', pagesize=A4,
    leftMargin=2.5*cm, rightMargin=2.5*cm, topMargin=2.5*cm, bottomMargin=2.5*cm,
    title='Relatório Estatístico — Emissões de CO2', author='Felipe Perdigão Macedo')

story = []

# CAPA
story.append(Spacer(1,2*cm))
story.append(Paragraph("RELATÓRIO ESTATÍSTICO", S_TITU))
story.append(Spacer(1,0.2*cm))
story.append(Paragraph("Emissões de CO₂ e Desenvolvimento Econômico Global (1990–2022)", S_SUB))
story.append(HRFlowable(width='100%',thickness=2,color=AZUL,spaceAfter=12))
story.append(Spacer(1,0.4*cm))

capa = [['Disciplina','Modelagem Linear para Aprendizagem de Máquina'],
        ['Curso','Ciência da Computação — 1CCPJ'],
        ['Aluno','Felipe Perdigão Macedo'],
        ['RM','570990'],['Semestre','2026.1'],
        ['Fonte','Our World in Data — CO2 & Greenhouse Gas Emissions'],
        ['Dados brutos','Global Carbon Project / IEA / UNFCCC (dados reais)'],]
tc = Table(capa, colWidths=[4*cm,11.5*cm])
tc.setStyle(TableStyle([
    ('FONTNAME',(0,0),(0,-1),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),10),
    ('TEXTCOLOR',(0,0),(0,-1),AZUL_ESC),('TEXTCOLOR',(1,0),(1,-1),TEXTO),
    ('ROWBACKGROUNDS',(0,0),(-1,-1),[colors.white,CINZA_CL]),
    ('GRID',(0,0),(-1,-1),0.4,CINZA_B),
    ('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6),
    ('LEFTPADDING',(0,0),(-1,-1),8),
]))
story.append(tc)
story.append(PageBreak())

# 1. BASE DE DADOS
story.append(Paragraph("1. Seleção e Justificativa da Base de Dados", S_H1))
story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=8))
story.append(Paragraph(
    "O dataset utilizado é o <b>Our World in Data — CO2 and Greenhouse Gas Emissions</b>, "
    "disponível publicamente em <i>github.com/owid/co2-data</i>. Os dados são coletados "
    "de fontes primárias reconhecidas internacionalmente: Global Carbon Project, "
    "International Energy Agency (IEA), BP Statistical Review e UNFCCC. "
    "Para este trabalho, foram selecionados <b>660 registros</b> referentes a "
    "<b>20 países</b> entre <b>1990 e 2022</b>.", S_BODY))

story.append(Paragraph("<b>Justificativa técnica:</b>", S_DEST))
for j in [
    "<b>Relevância:</b> Emissões de CO2 são o principal indicador de impacto ambiental do desenvolvimento econômico — tema central das agendas climáticas ONU/IPCC.",
    "<b>Qualidade:</b> Dados coletados por organizações científicas com metodologia auditada. Sem valores sintéticos ou imputados artificialmente.",
    "<b>Aderência:</b> Satélites de observação da Terra (como os do programa Copernicus/ESA) são as principais ferramentas de monitoramento de CO2 atmosférico — conexão direta com o contexto espacial do Global Solution.",
    "<b>Potencial analítico:</b> Variáveis quantitativas discretas (ano), contínuas (CO2 per capita, PIB) e qualitativas (país) permitem análise estatística multidimensional."]:
    story.append(Paragraph(f"• {j}", S_BODY))

story.append(Spacer(1,0.3*cm))
vars_d = [['Variável','Tipo','Descrição'],
          ['pais','Qualitativa nominal','País (20 países, 1990–2022)'],
          ['ano','Quant. discreta','Ano de referência (inteiro)'],
          ['emissoes_co2_mt','Quant. contínua','Emissões totais de CO2 (milhões de toneladas)'],
          ['co2_per_capita_t','Quant. contínua','CO2 por habitante (toneladas/hab)'],
          ['populacao','Quant. discreta','População total (habitantes)'],
          ['pib_usd','Quant. contínua','PIB em dólares correntes (USD)'],
          ['consumo_energia_twh','Quant. contínua','Consumo de energia primária (TWh)'],]
tv = Table(vars_d, colWidths=[4.5*cm,4.5*cm,6.5*cm])
tv.setStyle(TS())
story.append(tv)
story.append(Paragraph("Tabela 0 — Estrutura e tipagem das variáveis.", S_CAP))
story.append(PageBreak())

# 2. TABELAS
story.append(Paragraph("2. Tabelas de Distribuição de Frequências", S_H1))
story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=8))

story.append(Paragraph("2.1 Variável Quantitativa Discreta — Porte Populacional (porte_pais)", S_H2))
story.append(Paragraph(
    "A variável <i>porte_pais</i> é quantitativa discreta ordinal obtida pela "
    "categorização da população em 5 faixas fixas com significado demográfico real. "
    "Cada registro assume exatamente um dos cinco valores possíveis, sem continuidade "
    "entre eles — característica definitória de variável discreta.", S_BODY))

BINS_POP   = [0, 50e6, 150e6, 500e6, 1e9, 2e9]
LABELS_TAB = ['Pequeno (<50M hab)', 'Médio (50–150M hab)',
              'Grande (150–500M hab)', 'Muito Grande (500M–1B hab)', 'Gigante (>1B hab)']
df['porte_pais'] = pd.cut(df['populacao'], bins=BINS_POP, labels=LABELS_TAB)
freq_p = df['porte_pais'].value_counts().sort_index()
frel_p = (freq_p / len(df) * 100).round(2)
facum_p = frel_p.cumsum().round(2)
disc_d = [['Porte do País','Freq. Absoluta','Freq. Relativa (%)','Freq. Acumulada (%)']]
for label in freq_p.index:
    disc_d.append([str(label), str(freq_p[label]), f"{frel_p[label]:.2f}%", f"{facum_p[label]:.2f}%"])
td = Table(disc_d, colWidths=[5.5*cm,3*cm,3.5*cm,3.5*cm])
td.setStyle(TS())
story.append(td)
story.append(Paragraph("Tabela 1 — Distribuição de frequências por porte populacional do país.", S_CAP))
story.append(Paragraph(
    "<b>Interpretação:</b> A distribuição é assimétrica — 72,7% dos registros "
    "referem-se a países de pequeno e médio porte (< 150M hab), enquanto apenas "
    "8,8% são de países gigantes (> 1B hab: China e Índia). Essa concentração "
    "revela que, apesar de serem minoria numérica, os países gigantes são "
    "responsáveis pela maior parte das emissões absolutas — implicação direta "
    "para amostragem estratificada em modelos de Machine Learning.", S_BODY))

story.append(PageBreak())
story.append(Paragraph("2.2 Variável Quantitativa Contínua — CO2 per Capita (co2_per_capita_t)", S_H2))
story.append(Paragraph(
    "A variável <i>co2_per_capita_t</i> é contínua pois representa toneladas de CO2 "
    "por habitante — razão entre duas quantidades e pode assumir qualquer valor real positivo. "
    "As classes foram definidas pela <b>Regra de Sturges</b> (k = 11) com amplitude "
    "arredondada para 2,2 t CO2/hab, incluindo o ponto médio de cada classe.", S_BODY))

serie = df['co2_per_capita_t']
k = int(np.ceil(1 + 3.322 * np.log10(len(serie))))
amp_r = np.ceil((serie.max()-serie.min())/k * 10) / 10
limites = [serie.min() + i*amp_r for i in range(k+1)]
limites[-1] = serie.max() + 0.001
rotulos = [f"{limites[i]:.1f} ├── {limites[i+1]:.1f}" for i in range(k)]
pts_med = [(limites[i]+limites[i+1])/2 for i in range(k)]
fc_abs = pd.cut(serie,bins=limites,include_lowest=True).value_counts().sort_index()
fc_rel = (fc_abs/len(serie)*100).round(2)
fc_acum = fc_rel.cumsum().round(2)

cont_d = [['Classe (t CO2/hab)','Ponto Médio','Freq. Absoluta','Freq. Relativa (%)','Freq. Acumulada (%)']]
for i in range(k):
    cont_d.append([rotulos[i], f"{pts_med[i]:.2f}", str(fc_abs.values[i]),
                   f"{fc_rel.values[i]:.2f}%", f"{fc_acum.values[i]:.2f}%"])
tc2 = Table(cont_d, colWidths=[4.2*cm,2.8*cm,2.8*cm,3.2*cm,3.5*cm])
tc2.setStyle(TS())
story.append(tc2)
story.append(Paragraph(
    "Tabela 2 — Distribuição de frequências do CO2 per capita (Regra de Sturges, k=11, amplitude=2,2 t).", S_CAP))
story.append(Paragraph(
    f"<b>Interpretação:</b> A primeira classe (0,4–2,6 t) concentra {fc_abs.values[0]} "
    f"registros ({fc_rel.values[0]:.1f}%), representando países em desenvolvimento "
    f"com baixo consumo energético. As classes de 7,0–11,4 t reúnem "
    f"{fc_abs.values[3]+fc_abs.values[4]} registros ({fc_rel.values[3]+fc_rel.values[4]:.1f}%) "
    f"— faixa típica de economias industrializadas (UE, Japão). "
    f"As classes acima de 15 t correspondem a economias intensivas em petróleo.", S_BODY))
story.append(PageBreak())

# 3. GRÁFICOS
story.append(Paragraph("3. Gráficos Estatísticos", S_H1))
story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=8))
story.append(Paragraph("3.1 Evolução Temporal das Emissões — Top 5 Países", S_H2))
story.append(Paragraph(
    "Gráfico de linhas exibindo a trajetória anual de emissões dos 5 maiores "
    "emissores da amostra entre 1990 e 2022. Cada país é representado por "
    "cor e marcador distintos.", S_BODY))
story.append(Image('grafico1_evolucao.png', width=15*cm, height=8.5*cm))
story.append(Paragraph(
    "Figura 1 — Evolução das emissões totais de CO2 (Mt) dos top 5 países emissores (1990–2022).", S_CAP))
story.append(Paragraph(
    "<b>Análise:</b> A China apresenta crescimento exponencial a partir de 2002, "
    "ultrapassando os EUA em torno de 2006 e tornando-se o maior emissor isolado. "
    "Os EUA mostram tendência de queda após 2007 (crise financeira + transição para "
    "gás natural). A Índia exibe crescimento acelerado e consistente, indicando "
    "que se tornará o 2º maior emissor nas próximas décadas. "
    "Brasil e Alemanha mantêm trajetórias relativamente estáveis.", S_BODY))

story.append(Spacer(1,0.4*cm))
story.append(Paragraph("3.2 CO2 per Capita Médio por País (2010–2022)", S_H2))
story.append(Paragraph(
    "Gráfico de barras horizontais com codificação de cor por nível de emissão "
    "per capita. A linha tracejada azul representa a média da amostra. "
    "A legenda identifica os três níveis: alto (>10 t), médio (5–10 t) e baixo (<5 t).", S_BODY))
story.append(Image('grafico2_per_capita.png', width=15*cm, height=10*cm))
story.append(Paragraph(
    "Figura 2 — CO2 per capita médio por país (2010–2022). Cores indicam nível de emissão.", S_CAP))
story.append(Paragraph(
    "<b>Análise:</b> Austrália e EUA lideram com emissões per capita acima de 15 t — "
    "reflexo de matriz energética intensiva em combustíveis fósseis e alto padrão "
    "de consumo. Brasil e Índia posicionam-se abaixo da média da amostra, apesar "
    "do crescimento econômico. A comparação per capita é mais justa que o total "
    "absoluto para avaliar responsabilidade climática individual.", S_BODY))
story.append(PageBreak())

# 4. UNIVARIADAS
story.append(Paragraph("4. Análises Univariadas — Estatística Descritiva", S_H1))
story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=8))

def calc(serie):
    s=serie.dropna()
    q1,q2,q3=np.percentile(s,[25,50,75])
    return dict(n=len(s), media=s.mean(), mediana=s.median(),
                moda=stats.mode(s,keepdims=True).mode[0],
                minimo=s.min(), maximo=s.max(), amplitude=s.max()-s.min(),
                variancia=s.var(ddof=1), dp=s.std(ddof=1),
                cv=s.std(ddof=1)/s.mean()*100, q1=q1,q2=q2,q3=q3,iiq=q3-q1,
                skew=stats.skew(s), kurt=stats.kurtosis(s,fisher=True))

st1=calc(df['emissoes_co2_mt'])
st2=calc(df['co2_per_capita_t'])

for st, var, uni, titulo in [
    (st1,'Emissoes_CO2_Mt','Mt','4.1 Emissões Totais de CO2 (emissoes_co2_mt)'),
    (st2,'CO2_per_Capita_t','t/hab','4.2 CO2 per Capita (co2_per_capita_t)'),
]:
    story.append(Paragraph(titulo, S_H2))
    rows = [['Medida','Valor','Unidade'],
            ['TENDÊNCIA CENTRAL','',''],
            ['Média', f"{st['media']:.4f}", uni],
            ['Mediana', f"{st['mediana']:.4f}", uni],
            ['Moda', f"{st['moda']:.4f}", uni],
            ['DISPERSÃO','',''],
            ['Mínimo',f"{st['minimo']:.4f}",uni],
            ['Máximo',f"{st['maximo']:.4f}",uni],
            ['Amplitude',f"{st['amplitude']:.4f}",uni],
            ['Variância',f"{st['variancia']:.4f}",f"{uni}²"],
            ['Desvio Padrão',f"{st['dp']:.4f}",uni],
            ['Coef. Variação',f"{st['cv']:.2f}",'%'],
            ['SEPARATRIZES','',''],
            ['Q1 (25%)',f"{st['q1']:.4f}",uni],
            ['Q2 (50%)',f"{st['q2']:.4f}",uni],
            ['Q3 (75%)',f"{st['q3']:.4f}",uni],
            ['IIQ (Q3-Q1)',f"{st['iiq']:.4f}",uni],
            ['FORMA DA DISTRIBUIÇÃO','',''],
            ['Assimetria (Skewness)',f"{st['skew']:.4f}",
             'direita' if st['skew']>0.5 else ('esquerda' if st['skew']<-0.5 else 'simétrica')],
            ['Curtose (Fisher)',f"{st['kurt']:.4f}",
             'leptocúrtica' if st['kurt']>1 else ('platicúrtica' if st['kurt']<-1 else 'mesocúrtica')],
            ]
    tu = Table(rows, colWidths=[6*cm,5*cm,4.5*cm])
    ts_u = TS()
    for ri in [1,5,11,15]:
        ts_u.add('BACKGROUND',(0,ri),(-1,ri),colors.HexColor('#e0e7ff'))
        ts_u.add('FONTNAME',(0,ri),(-1,ri),'Helvetica-Bold')
        ts_u.add('TEXTCOLOR',(0,ri),(-1,ri),AZUL_ESC)
        ts_u.add('SPAN',(0,ri),(-1,ri))
    tu.setStyle(ts_u)
    story.append(tu)
    story.append(Spacer(1,0.4*cm))

story.append(Paragraph(
    "<b>Interpretação — Emissões Totais:</b> Distribuição extremamente assimétrica "
    "(skew = 3,24) com curtose elevada (10,99 — leptocúrtica). A diferença entre "
    "média (1.137 Mt) e mediana (470 Mt) é de 142% — sinal claro de outliers "
    "inflacionando a média. Para modelos de ML, esta variável exige "
    "<b>transformação logarítmica</b> antes do treinamento. O CV de 163,8% torna "
    "a normalização Z-score insuficiente; recomenda-se log1p + MinMax.", S_BODY))

story.append(Paragraph(
    "<b>Interpretação — CO2 per Capita:</b> Distribuição moderadamente assimétrica "
    "(skew = 0,64) e mesocúrtica (curtose -0,52). Média (8,46 t) e mediana (7,67 t) "
    "estão próximas — variável mais comportada para modelos de regressão. "
    "O IIQ de 7,54 t e CV de 70,1% ainda indicam dispersão considerável, "
    "justificando normalização antes de algoritmos sensíveis a escala (KNN, SVM).", S_BODY))

story.append(PageBreak())

# 5. CONCLUSÃO
story.append(Paragraph("5. Relatório e Conclusões", S_H1))
story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=8))
story.append(Paragraph(
    "A análise estatística das emissões de CO2 de 20 países entre 1990 e 2022 "
    "revelou padrões estruturais relevantes para formuladores de política climática, "
    "investidores ESG e pesquisadores de machine learning aplicado à sustentabilidade:", S_BODY))

for titulo, texto in [
    ("<b>Concentração extrema de emissões:</b>",
     "China e EUA respondem por mais de 50% das emissões totais da amostra. "
     "O skewness de 3,24 e CV de 163,8% confirmam que qualquer modelo preditivo "
     "de emissões totais será dominado por esses dois outliers — recomenda-se "
     "modelagem separada por grupo de países (clustering por renda/matriz energética)."),
    ("<b>CO2 per capita como métrica mais equitativa:</b>",
     "A distribuição per capita (skew 0,64, CV 70,1%) é significativamente mais "
     "estável, permitindo comparações justas entre economias de diferentes tamanhos. "
     "Austrália e EUA lideram com mais de 15 t/hab — 2x acima da média da amostra."),
    ("<b>Tendência histórica de desacoplamento:</b>",
     "EUA e Alemanha mostram redução de emissões absolutas a partir de 2007–2008, "
     "enquanto mantiveram crescimento econômico — evidência de desacoplamento entre "
     "PIB e carbono, padrão que modelos de ML podem ser treinados para identificar."),
    ("<b>Implicações para pré-processamento em ML:</b>",
     "As análises univariadas indicam que: (1) emissões_co2_mt requer log1p + MinMax; "
     "(2) co2_per_capita_t tolera Z-score simples; (3) populacao e pib_usd apresentam "
     "distribuições similares às emissões totais e devem seguir o mesmo tratamento. "
     "Nenhuma variável numérica é normalmente distribuída — algoritmos paramétricos "
     "devem ser usados com cautela."),
    ("<b>Conexão com tecnologia espacial:</b>",
     "Satélites de observação da Terra (Sentinel-5P, OCO-2, GOSAT) são hoje as "
     "principais fontes de monitoramento de CO2 atmosférico em escala global — "
     "complementando os dados reportados pelos países. A integração de dados "
     "satelitais com os dados socioeconômicos deste dataset é o próximo passo "
     "natural para modelos de ML mais precisos."),
]:
    story.append(Paragraph(titulo, S_DEST))
    story.append(Paragraph(texto, S_BODY))
    story.append(Spacer(1,0.15*cm))

story.append(HRFlowable(width='100%',thickness=1,color=AZUL_CL,spaceAfter=6))
story.append(Paragraph(
    "Relatório produzido como parte do Global Solution 2026.1 — Modelagem Linear para "
    "Aprendizagem de Máquina. Código em Python com pandas, numpy, matplotlib e scipy. "
    "Dataset real: Our World in Data (github.com/owid/co2-data).",
    E('Rod','Normal',fontSize=9,textColor=TEXTO_S,alignment=TA_CENTER,
      fontName='Helvetica-Oblique')))

doc.build(story)
print("relatorio_co2.pdf gerado com sucesso!")
