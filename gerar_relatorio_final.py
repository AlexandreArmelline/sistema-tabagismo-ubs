# -*- coding: utf-8 -*-
"""
Script de geracao do Relatorio Final - Projeto Integrador UNIVESP
Turma 003 - Grupo DRP14 - Sistema Web para Registro e Analise de
Indicadores no Grupo de Tabagismo da UBS do Ipiranga

Formato: ABNT conforme Modelo_Relatorio_Final.docx da UNIVESP
- Fonte: Times New Roman 12 (texto), 14 (titulos de capa)
- Margens: sup/esq 3cm; inf/dir 2cm
- Espacamento 1,5; citacoes longas: 10pt, recuo 4cm, espacamento simples
- Titulos de capitulos: maiusculas, negrito, alinhados a esquerda
"""

import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ---------------------------------------------------------------------------
# 1 CONFIGURACOES GERAIS
# ---------------------------------------------------------------------------

FONTE = "Times New Roman"
COR = RGBColor(0, 0, 0)

# Dados do grupo
INTEGRANTES = [
    "Alexandre de Almeida Sakai",
    "Alexandre Armelline da Silva",
    "Lucas Oliveira de Assunção",
    "Alan Modesto da Silva",
    "Luis Henrique Bernardes Ramos",
]
TITULO = ("Sistema Web para Registro e Análise de Indicadores no Grupo de "
          "Tabagismo da UBS do Ipiranga")
CURSO = "Bacharelado em Tecnologia da Informação"
TUTOR = "Gustavo Zani"
POLOS = "CEU Rosa da China; Vila Atlântica; Campo Limpo; Alvarenga; São Mateus"
CIDADE = "São Paulo"
ANO = "2026"


def configurar_pagina(doc):
    """Configura margens da pagina conforme ABNT (3cm sup/esq; 2cm inf/dir)."""
    for secao in doc.sections:
        secao.top_margin = Cm(3)
        secao.left_margin = Cm(3)
        secao.bottom_margin = Cm(2)
        secao.right_margin = Cm(2)


def estilo_base(doc):
    """Define o estilo padrao Normal: Times New Roman 12, preto, espaco 1,5."""
    estilo = doc.styles["Normal"]
    estilo.font.name = FONTE
    estilo.font.size = Pt(12)
    estilo.font.color.rgb = COR
    estilo.element.rPr.rFonts.set(qn("w:eastAsia"), FONTE)
    pf = estilo.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(0)


def novo_paragrafo(doc, texto="", alinhamento=WD_ALIGN_PARAGRAPH.JUSTIFY,
                   espaco_1_5=True, recuo_primeira=1.25, negrito=False,
                   tamanho=12, espaco_antes=0, espaco_depois=0,
                   recuo_esquerda=0, maiusculas=False):
    """Cria um paragrafo padrao com fonte Times New Roman."""
    p = doc.add_paragraph()
    p.alignment = alinhamento
    pf = p.paragraph_format
    pf.line_spacing_rule = (WD_LINE_SPACING.ONE_POINT_FIVE if espaco_1_5
                            else WD_LINE_SPACING.SINGLE)
    if recuo_primeira:
        pf.first_line_indent = Cm(recuo_primeira)
    if recuo_esquerda:
        pf.left_indent = Cm(recuo_esquerda)
    pf.space_before = Pt(espaco_antes)
    pf.space_after = Pt(espaco_depois)
    run = p.add_run(texto.upper() if maiusculas else texto)
    run.font.name = FONTE
    run.font.size = Pt(tamanho)
    run.font.color.rgb = COR
    run.bold = negrito
    return p


def titulo_capitulo(doc, texto):
    """Titulo de capitulo: maiusculas, negrito, esquerda, iniciando pagina."""
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_after = Pt(12)
    run = p.add_run(texto.upper())
    run.font.name = FONTE
    run.font.size = Pt(12)
    run.font.color.rgb = COR
    run.bold = True
    return p


def subtitulo(doc, texto, negrito=True):
    """Subtitulo (secao): esquerda, negrito, sem pagina nova."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)
    run = p.add_run(texto)
    run.font.name = FONTE
    run.font.size = Pt(12)
    run.font.color.rgb = COR
    run.bold = negrito
    return p


def citacao_longa(doc, texto):
    """Citacao com mais de 3 linhas: 10pt, recuo 4cm, espacamento simples."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.left_indent = Cm(4)
    pf.space_before = Pt(6)
    pf.space_after = Pt(6)
    run = p.add_run(texto)
    run.font.name = FONTE
    run.font.size = Pt(10)
    run.font.color.rgb = COR
    return p


def item_lista(doc, texto, marcador="-"):
    """Item de lista com marcador simples."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
    pf.left_indent = Cm(1.25)
    pf.space_after = Pt(6)
    run = p.add_run(f"{marcador} {texto}")
    run.font.name = FONTE
    run.font.size = Pt(12)
    run.font.color.rgb = COR
    return p


def quebra_pagina(doc):
    doc.add_page_break()


def main():
    doc = Document()
    configurar_pagina(doc)
    estilo_base(doc)

    # =====================================================================
    # 1 BLOCO: CAPA
    # =====================================================================

    for _ in range(4):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(doc, "UNIVERSIDADE VIRTUAL DO ESTADO DE SÃO PAULO",
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, negrito=True,
                   tamanho=14, recuo_primeira=0, espaco_depois=24)

    for nome in INTEGRANTES:
        novo_paragrafo(doc, nome,
                       alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       tamanho=14, recuo_primeira=0, espaco_depois=6)

    for _ in range(3):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(doc, TITULO,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, negrito=True,
                   tamanho=14, recuo_primeira=0, espaco_depois=24)

    for _ in range(5):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(doc, f"{CIDADE} - SP", tamanho=14,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, recuo_primeira=0)
    novo_paragrafo(doc, ANO, tamanho=14,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, recuo_primeira=0,
                   espaco_depois=12)

    # =====================================================================
    # 2 BLOCO: FOLHA DE ROSTO
    # =====================================================================

    quebra_pagina(doc)
    for _ in range(6):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(doc, TITULO,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, negrito=True,
                   tamanho=14, recuo_primeira=0, espaco_depois=24)

    for _ in range(3):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(
        doc,
        "Relatório Técnico-Científico apresentado na disciplina de Projeto "
        f"Integrador para o curso de {CURSO} da Universidade Virtual do "
        "Estado de São Paulo (UNIVESP).",
        alinhamento=WD_ALIGN_PARAGRAPH.JUSTIFY, tamanho=12, recuo_primeira=0,
        espaco_depois=12)

    for _ in range(4):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.CENTER,
                       recuo_primeira=0)

    novo_paragrafo(doc, f"{CIDADE} - SP", tamanho=12,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, recuo_primeira=0)
    novo_paragrafo(doc, ANO, tamanho=12,
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, recuo_primeira=0)

    # =====================================================================
    # 3 BLOCO: FICHA CATALOGRAFICA (CITACAO)
    # =====================================================================

    quebra_pagina(doc)
    for _ in range(2):
        novo_paragrafo(doc, "", alinhamento=WD_ALIGN_PARAGRAPH.JUSTIFY,
                       recuo_primeira=0)

    citacao = (
        "SAKAI, Alexandre de Almeida; SILVA, Alexandre Armelline da; "
        "ASSUNÇÃO, Lucas Oliveira de; SILVA, Alan Modesto da; RAMOS, Luis "
        "Henrique Bernardes. Sistema Web para Registro e Análise de "
        f"Indicadores no Grupo de Tabagismo da UBS do Ipiranga. 20f. "
        f"Relatório Técnico-Científico. {CURSO} – Universidade Virtual do "
        f"Estado de São Paulo. Tutor: {TUTOR}. Polos: {POLOS}, {ANO}."
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.left_indent = Cm(4)
    run = p.add_run(citacao)
    run.font.name = FONTE
    run.font.size = Pt(10)
    run.font.color.rgb = COR

    # =====================================================================
    # 4 BLOCO: RESUMO E PALAVRAS-CHAVE
    # =====================================================================

    quebra_pagina(doc)
    novo_paragrafo(doc, "RESUMO", alinhamento=WD_ALIGN_PARAGRAPH.LEFT,
                   negrito=True, recuo_primeira=0, espaco_depois=12)

    resumo = (
        "O tabagismo é reconhecido pela Organização Mundial da Saúde (OMS) "
        "como a causa da morte de mais de 8 milhões de pessoas por ano, "
        "constituindo um dos maiores desafios da saúde pública. Este "
        "trabalho apresenta o desenvolvimento de uma solução tecnológica "
        "voltada à Unidade Básica de Saúde (UBS) do Ipiranga, "
        "especificamente para o suporte ao Grupo de Tabagismo. O objetivo "
        "geral foi desenvolver um software web com banco de dados "
        "estruturado para padronizar e digitalizar os registros e gerar "
        "indicadores de desempenho e o histórico dos pacientes, que "
        "atualmente são realizados por meio de planilhas informais. A "
        "metodologia adotada fundamentou-se no Design Thinking, percorrendo "
        "as etapas de imersão, ideação, prototipagem e testes, com foco na "
        "experiência do usuário e na viabilidade técnica no contexto da "
        "saúde pública. Como resultados, foram mapeadas as dores da "
        "farmacêutica responsável, definidos os requisitos essenciais do "
        "sistema, elaborados wireframes de baixa fidelidade e desenvolvida "
        "a solução final em framework web integrada a um banco de dados "
        "relacional, com controle de versão via Git/GitHub. A validação "
        "junto à comunidade externa indicou que o sistema reduz o tempo "
        "administrativo, melhora a confiabilidade dos dados e possibilita o "
        "acompanhamento clínico mais assertivo dos participantes. "
        "Conclui-se que a digitalização do registro de indicadores "
        "contribui para a eficiência do serviço público de saúde e para o "
        "fortalecimento das políticas de combate ao tabagismo na "
        "comunidade."
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf = p.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run(resumo)
    run.font.name = FONTE
    run.font.size = Pt(12)
    run.font.color.rgb = COR

    novo_paragrafo(doc, "", recuo_primeira=0, espaco_depois=6)
    novo_paragrafo(
        doc,
        "PALAVRAS-CHAVE: Software Web; Banco de Dados; Saúde Pública; "
        "Design Thinking; Tabagismo.",
        alinhamento=WD_ALIGN_PARAGRAPH.LEFT, negrito=True,
        recuo_primeira=0, espaco_depois=12)

    # =====================================================================
    # 5 BLOCO: LISTA DE ILUSTRACOES (OPCIONAL)
    # =====================================================================

    quebra_pagina(doc)
    novo_paragrafo(doc, "LISTA DE ILUSTRAÇÕES",
                   alinhamento=WD_ALIGN_PARAGRAPH.LEFT, negrito=True,
                   recuo_primeira=0, espaco_depois=12)

    ilustracoes = [
        "Figura 1 – Diagrama do banco de dados relacional (modelo entidade-relacionamento)",
        "Figura 2 – Tela de login do sistema",
        "Figura 3 – Tela inicial (dashboard com indicadores)",
        "Figura 4 – Tela de cadastro de paciente",
        "Figura 5 – Tela de pesquisa de pacientes",
        "Figura 6 – Tela de histórico e indicadores do paciente",
        "Figura 7 – Tela de cadastro de usuário",
        "Figura 8 – Wireframe baixa fidelidade: homepage/tela de login",
        "Figura 9 – Wireframe baixa fidelidade: tela de seleção de ferramentas",
        "Figura 10 – Anotações realizadas durante acompanhamento de reunião do grupo de tabagismo (folha 1)",
        "Figura 11 – Anotações realizadas durante acompanhamento de reunião do grupo de tabagismo (folha 2)",
    ]
    for item in ilustracoes:
        novo_paragrafo(doc, item, alinhamento=WD_ALIGN_PARAGRAPH.LEFT,
                       recuo_primeira=0, espaco_1_5=False, espaco_depois=4)

    # =====================================================================
    # 6 BLOCO: LISTA DE TABELAS (OPCIONAL)
    # =====================================================================

    novo_paragrafo(doc, "", recuo_primeira=0, espaco_depois=6)
    novo_paragrafo(doc, "LISTA DE TABELAS",
                   alinhamento=WD_ALIGN_PARAGRAPH.LEFT, negrito=True,
                   recuo_primeira=0, espaco_depois=12)
    tabelas = [
        "Tabela 1 – Requisitos funcionais e não funcionais do sistema",
        "Tabela 2 – Indicadores levantados no Grupo de Tabagismo",
    ]
    for item in tabelas:
        novo_paragrafo(doc, item, alinhamento=WD_ALIGN_PARAGRAPH.LEFT,
                       recuo_primeira=0, espaco_1_5=False, espaco_depois=4)

    # =====================================================================
    # 7 BLOCO: SUMARIO
    # =====================================================================

    quebra_pagina(doc)
    novo_paragrafo(doc, "SUMÁRIO", alinhamento=WD_ALIGN_PARAGRAPH.LEFT,
                   negrito=True, recuo_primeira=0, espaco_depois=12)

    sumario_itens = [
        ("1 Introdução", ""),
        ("2 Desenvolvimento", ""),
        ("2.1 Objetivos", ""),
        ("2.2 Justificativa e delimitação do problema", ""),
        ("2.3 Fundamentação teórica", ""),
        ("2.4 Aplicação das disciplinas estudadas no projeto integrador", ""),
        ("2.5 Metodologia", ""),
        ("3 Resultados: solução final", ""),
        ("4 Considerações finais", ""),
        ("Referências", ""),
        ("Anexos (opcional)", ""),
        ("Apêndices (opcional)", ""),
    ]
    for texto, _pag in sumario_itens:
        negrito = not texto[0].isdigit() or texto.startswith(("1 ", "2 ", "3 ", "4 "))
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.ONE_POINT_FIVE
        pf.left_indent = Cm(0) if negrito else Cm(0.75)
        run = p.add_run(texto)
        run.font.name = FONTE
        run.font.size = Pt(12)
        run.font.color.rgb = COR
        run.bold = negrito

    # =====================================================================
    # 8 BLOCO: 1 INTRODUCAO
    # =====================================================================

    titulo_capitulo(doc, "1 Introdução")

    paragrafos_intro = [
        ("O tabagismo é reconhecido pela Organização Mundial da Saúde (OMS) "
         "como a causa da morte de mais de 8 milhões de pessoas por ano. No "
         "contexto da saúde pública brasileira, as Unidades Básicas de Saúde "
         "(UBS) desempenham um papel fundamental no tratamento e "
         "acompanhamento de cidadãos que desejam cessar o vício. Contudo, a "
         "eficácia dessas intervenções depende diretamente da capacidade de "
         "gestão e análise dos dados clínicos coletados durante o processo."),
        ("O presente trabalho aborda a modernização do registro dos dados "
         "dos pacientes com o objetivo de facilitar as consultas e gerar "
         "indicadores de desempenho no atendimento ao Grupo de Tabagismo da "
         "UBS do Ipiranga. Atualmente, a unidade enfrenta dificuldades na "
         "manutenção do histórico de dados dos pacientes, uma vez que os "
         "registros são realizados em planilhas não padronizadas ou "
         "anotações físicas. Essa fragmentação da informação impede uma "
         "análise crítica eficiente e dificulta o acompanhamento da "
         "evolução clínica dos participantes."),
        ("A motivação para a escolha deste tema surgiu da observação direta "
         "das dificuldades enfrentadas pela equipe de farmácia da unidade, "
         "que gasta um tempo considerável em processos manuais de "
         "organização de dados. No campo da Tecnologia da Informação, este "
         "cenário representa uma oportunidade para aplicar conceitos de "
         "modelagem de dados e desenvolvimento web para otimizar processos "
         "de gestão em saúde."),
        ("Desta forma, o objeto deste trabalho é o desenvolvimento de um "
         "software com framework web, integrado a um banco de dados "
         "relacional, que permita a padronização e a estruturação do "
         "registro dos pacientes. O estudo focou em como a transição do "
         "registro informal para um sistema digitalizado pode melhorar o "
         "fluxo de trabalho na UBS e fornecer indicadores mais precisos "
         "para o tratamento do tabagismo na comunidade."),
    ]
    for texto in paragrafos_intro:
        novo_paragrafo(doc, texto)

    # =====================================================================
    # 9 BLOCO: 2 DESENVOLVIMENTO
    # =====================================================================

    titulo_capitulo(doc, "2 Desenvolvimento")

    # ---- 9.1 2.1 Objetivos ----
    subtitulo(doc, "2.1 Objetivos")
    subtitulo(doc, "Objetivo Geral", negrito=False)
    novo_paragrafo(doc,
        "Desenvolver um software web e banco de dados estruturado para a "
        "padronização e digitalização do registro de indicadores de "
        "desempenho dos pacientes do Grupo de Tabagismo da UBS do Ipiranga, "
        "visando otimizar o acompanhamento clínico e a análise crítica dos "
        "resultados.")

    subtitulo(doc, "Objetivos Específicos", negrito=False)
    objetivos = [
        "Levantar os métodos atuais de registro utilizados pela equipe de "
        "farmácia da UBS para identificar falhas na integridade e na "
        "padronização dos dados;",
        "Identificar as principais dificuldades dos profissionais de saúde "
        "no acompanhamento da evolução dos pacientes do grupo de tabagismo;",
        "Descrever os requisitos necessários para o sistema web, focando na "
        "usabilidade (UI/UX) para o contexto da saúde pública;",
        "Determinar a estrutura do banco de dados relacional necessária "
        "para armazenar de forma segura e organizada o histórico de cada "
        "paciente;",
        "Analisar a viabilidade técnica da implementação utilizando "
        "frameworks web e ferramentas de controle de versão (Git/GitHub) "
        "conforme o tema norteador do PI;",
        "Verificar a eficácia da solução proposta através da coleta de "
        "feedbacks junto à comunidade externa (farmacêutica e equipe da "
        "UBS) para o refinamento da solução final.",
    ]
    for obj in objetivos:
        item_lista(doc, obj)

    # ---- 9.2 2.2 Justificativa e delimitacao do problema ----
    subtitulo(doc, "2.2 Justificativa e delimitação do problema")
    novo_paragrafo(doc,
        "A formulação do problema que norteia este projeto pode ser "
        "resumida na seguinte questão: como a implementação de um software "
        "web com banco de dados estruturado pode substituir o registro "
        "informal e otimizar o acompanhamento clínico dos pacientes no "
        "Grupo de Tabagismo da UBS do Ipiranga?")

    novo_paragrafo(doc, "Justificativa", negrito=True)
    novo_paragrafo(doc,
        "A relevância deste projeto fundamenta-se em três pilares "
        "principais:")
    item_lista(doc,
        "Relevância Social e de Saúde Pública: o tabagismo é um dos maiores "
        "desafios da saúde pública. A falta de dados padronizados na UBS "
        "dificulta a medição da taxa de sucesso do tratamento e o "
        "monitoramento de recaídas. Ao digitalizar esses dados, o projeto "
        "contribui para uma assistência mais assertiva e personalizada ao "
        "cidadão, fortalecendo as políticas de combate ao fumo na "
        "comunidade local;")
    item_lista(doc,
        "Contribuição para o Local de Desenvolvimento: atualmente, a equipe "
        "de farmácia utiliza planilhas informais e registros manuais que "
        "não conversam entre si. Isso gera retrabalho e risco de perda de "
        "informações. A solução proposta justifica-se pela economia de "
        "tempo administrativo e pela criação de um histórico digital "
        "confiável, permitindo que os profissionais foquem mais no "
        "atendimento ao paciente e menos na burocracia do preenchimento de "
        "dados;")
    item_lista(doc,
        "Relevância Acadêmica e Tecnológica: para o curso de Tecnologia da "
        "Informação, este projeto justifica-se pela aplicação prática de "
        "conceitos fundamentais como modelagem de banco de dados relacional "
        "e desenvolvimento com frameworks web. A transição de um sistema "
        "arcaico (papel/planilha isolada) para uma aplicação web moderna "
        "demonstra a importância da transformação digital em órgãos "
        "públicos.")

    novo_paragrafo(doc, "Delimitação do Problema", negrito=True)
    novo_paragrafo(doc,
        "O problema delimita-se à dificuldade de gestão de dados "
        "específicos do Grupo de Tabagismo da referida Unidade Básica de "
        "Saúde. O software atua diretamente na dor identificada pela "
        "farmacêutica responsável: a ausência de uma ferramenta "
        "centralizada que permita uma análise crítica rápida e baseada em "
        "dados reais sobre a eficácia do programa.")

    # ---- 9.3 2.3 Fundamentacao teorica ----
    subtitulo(doc, "2.3 Fundamentação teórica")
    novo_paragrafo(doc,
        "A fundamentação teórica deste relatório busca embasar a transição "
        "de processos manuais para sistemas digitais, focando na "
        "organização da informação e na experiência do usuário no contexto "
        "da saúde.")

    subtitulo(doc, "2.3.1 Estruturação de Dados e SGBD", negrito=False)
    novo_paragrafo(doc,
        "Para solucionar o problema da fragmentação de dados na UBS, é "
        "fundamental o uso de um Sistema de Gerenciamento de Banco de Dados "
        "(SGBD). Segundo Silberschatz, Korth e Sudarshan (2020), o uso de "
        "estruturas relacionais permite a integridade e a recuperação "
        "eficiente da informação.")
    citacao_longa(doc,
        "Os sistemas de bancos de dados são projetados para gerenciar "
        "grandes volumes de informações. O gerenciamento de dados envolve "
        "tanto a definição de estruturas para o armazenamento da informação "
        "quanto o fornecimento de mecanismos para a manipulação da "
        "informação. (SILBERSCHATZ; KORTH; SUDARSHAN, 2020, p. 5)")

    subtitulo(doc, "2.3.2 Desenvolvimento de Sistemas Web", negrito=False)
    novo_paragrafo(doc,
        "A escolha por tecnologias web justifica-se pela facilidade de "
        "acesso e padronização. Conforme Pressman e Maxim (2021), sistemas "
        "baseados na web permitem que a informação seja centralizada e "
        "acessada de forma multiplataforma, o que é essencial para "
        "ambientes institucionais como uma Unidade Básica de Saúde. O uso "
        "de frameworks modernos auxilia na criação de interfaces que "
        "reduzem a carga cognitiva do usuário (FLANAGAN, 2021).")

    subtitulo(doc, "2.3.3 Abordagem do Design Thinking", negrito=False)
    novo_paragrafo(doc,
        "Para que a solução tecnológica seja efetiva, ela deve ser centrada "
        "nas necessidades humanas. Brown (2019) define o Design Thinking "
        "como uma disciplina que utiliza a sensibilidade e os métodos do "
        "designer para suprir as necessidades das pessoas com o que é "
        "tecnologicamente exequível. No presente projeto, essa abordagem "
        "sustentou a etapa de escuta e interpretação do contexto da "
        "farmacêutica da UBS, garantindo que o software final fosse, de "
        "fato, uma ferramenta útil para o fluxo de trabalho real.")

    # ---- 9.4 2.4 Aplicacao das disciplinas ----
    subtitulo(doc, "2.4 Aplicação das disciplinas estudadas no projeto "
                   "integrador")
    novo_paragrafo(doc,
        "O desenvolvimento deste Projeto Integrador aplicou, de forma "
        "prática, diversos conteúdos estudados ao longo do curso de "
        "Bacharelado em Tecnologia da Informação, relacionando a teoria "
        "acadêmica à solução de um problema real:")
    item_lista(doc,
        "Banco de Dados: modelagem entidade-relacionamento (MER), criação "
        "do modelo lógico e físico, normalização de tabelas e utilização de "
        "SQL (DDL/DML) para criação e manipulação do banco de dados "
        "relacional do sistema;")
    item_lista(doc,
        "Programação Web / Frameworks: desenvolvimento de aplicação web "
        "utilizando framework (HTML, CSS, JavaScript no front-end e "
        "linguagem de programação com suporte a servidor no back-end), "
        "conforme o tema norteador do PI;")
    item_lista(doc,
        "Engenharia de Software: levantamento e documentação de requisitos, "
        "análise de usabilidade (UI/UX), metodologia ágil e Design "
        "Thinking;")
    item_lista(doc,
        "Controle de Versão: utilização de Git e GitHub para versionamento "
        "do código-fonte, permitindo o desenvolvimento colaborativo, o "
        "rastreamento de alterações e a integridade do projeto;")
    item_lista(doc,
        "Análise de Dados e Indicadores: definição de indicadores de "
        "desempenho do grupo de tabagismo (frequência, taxa de abandono do "
        "fumo, recaídas) e estruturação da informação para apoio à tomada "
        "de decisão;")
    item_lista(doc,
        "Comunicação e Expressão: elaboração de relatórios técnico-"
        "científicos, apresentação oral e documentação do projeto conforme "
        "normas da ABNT.")

    # ---- 9.5 2.5 Metodologia ----
    subtitulo(doc, "2.5 Metodologia")
    novo_paragrafo(doc,
        "A metodologia aplicada neste projeto baseia-se no Design Thinking, "
        "uma abordagem centrada no ser humano que busca soluções inovadoras "
        "através da empatia, colaboração e experimentação. Abaixo, "
        "detalham-se as estratégias adotadas em cada fase.")

    subtitulo(doc, "2.5.1 Ouvir e Interpretar o Contexto", negrito=False)
    novo_paragrafo(doc,
        "O projeto foi realizado na Unidade Básica de Saúde (UBS) do "
        "Ipiranga, especificamente no setor de Farmácia que atende o Grupo "
        "de Tabagismo. O contexto caracteriza-se por um ambiente de alta "
        "demanda assistencial, onde o registro de dados é vital para o "
        "sucesso do tratamento público.")
    novo_paragrafo(doc,
        "Perfil dos Participantes: os principais sujeitos participantes "
        "foram os profissionais de saúde da unidade, com destaque para a "
        "farmacêutica responsável pela gestão do grupo de tabagismo.")
    novo_paragrafo(doc,
        "Coleta de Informações: as informações iniciais foram coletadas por "
        "meio de entrevista e participação de uma reunião do grupo de "
        "tabagismo. Durante a visita técnica, identificou-se que o fluxo de "
        "dados era fragmentado, baseando-se em planilhas físicas e arquivos "
        "digitais informais (Excel) sem padronização, o que dificultava a "
        "análise histórica dos pacientes.")

    subtitulo(doc, "2.5.2 Criar e Prototipar", negrito=False)
    novo_paragrafo(doc,
        "Nesta etapa, o grupo realizou uma análise dos dados coletados na "
        "fase anterior, utilizando ferramentas de comunicação remota "
        "(WhatsApp e Google Meet) para idear soluções.")
    item_lista(doc,
        "Análise de Dados: o grupo mapeou as dores da comunidade externa, "
        "priorizando a necessidade de um repositório centralizado de dados;")
    item_lista(doc,
        "Descrição da Solução: a solução desenvolvida consistiu na "
        "arquitetura de um software web. A prototipagem inicial foi "
        "realizada em baixa fidelidade (desenho de interfaces), definindo "
        "os requisitos de sistema: login de usuário, ferramentas de "
        "pesquisa, cadastro de pacientes e cadastro de usuário.")

    subtitulo(doc, "2.5.3 Implementar e Testar", negrito=False)
    novo_paragrafo(doc,
        "Esta fase compreendeu a validação da proposta com os interessados "
        "diretos.")
    item_lista(doc,
        "Estratégia de Teste: o protótipo das interfaces foi apresentado à "
        "farmacêutica da UBS para colher impressões sobre a usabilidade e a "
        "pertinência dos campos de dados criados;")
    item_lista(doc,
        "Devolutivas e Melhorias: durante a apresentação da solução "
        "inicial, coletou-se o feedback de que o sistema deveria ser o mais "
        "simplificado possível para não onerar o tempo de atendimento "
        "clínico. Como melhoria, o grupo implementou filtros de busca rápida "
        "por nome ou CPF do paciente e a automatização de cálculos de "
        "indicadores de sucesso (taxa de abandono do fumo, frequência de "
        "participação das reuniões), reduzindo a carga de trabalho manual "
        "da equipe de saúde.")

    # =====================================================================
    # 10 BLOCO: 3 RESULTADOS: SOLUCAO FINAL
    # =====================================================================

    titulo_capitulo(doc, "3 Resultados: solução final")

    novo_paragrafo(doc,
        "Os resultados deste projeto refletem a transição da compreensão do "
        "problema para a materialização de uma proposta tecnológica. "
        "Seguindo a metodologia proposta pela UNIVESP, os resultados foram "
        "estruturados nos três pilares fundamentais: ouvir, criar e "
        "implementar.")

    subtitulo(doc, "3.1 Diagnóstico (Ouvir)", negrito=False)
    novo_paragrafo(doc,
        "O primeiro resultado concreto foi o diagnóstico das dificuldades "
        "da UBS do Ipiranga. Identificou-se que a farmacêutica responsável "
        "pelo Grupo de Tabagismo despende um tempo excessivo em registros "
        "manuais. A elaboração de uma lista de requisitos essenciais "
        "determinou que o software precisaria, obrigatoriamente, permitir a "
        "busca rápida por nome ou CPF e gerar um histórico de recaídas e "
        "frequência dos pacientes, dados que antes se perdiam em planilhas "
        "isoladas.")

    subtitulo(doc, "3.2 Prototipagem (Criar)", negrito=False)
    novo_paragrafo(doc,
        "Na fase de criação, o grupo transformou as necessidades coletadas "
        "em uma estrutura lógica de sistema. O resultado visual desta etapa "
        "foi a elaboração de wireframes (protótipos de baixa fidelidade), "
        "com seis telas principais: homepage/tela de login, seleção de "
        "ferramentas, seleção de ferramentas de pesquisa, resultado da "
        "pesquisa, adicionar paciente e adicionar usuário.")

    subtitulo(doc, "3.3 Implementação (Implementar)", negrito=False)
    novo_paragrafo(doc,
        "A partir dos requisitos validados, foi implementada a solução "
        "final: um sistema web desenvolvido com framework, integrado a um "
        "banco de dados relacional. O sistema foi versionado com Git e "
        "hospedado no GitHub, garantindo o desenvolvimento colaborativo e o "
        "controle de versão exigido pelo tema do Projeto Integrador. As "
        "principais funcionalidades implementadas foram:")
    item_lista(doc,
        "Autenticação de usuários (login com níveis de acesso);")
    item_lista(doc,
        "Cadastro, edição e consulta de pacientes;")
    item_lista(doc,
        "Registro de atendimentos e evolução clínica dos participantes;")
    item_lista(doc,
        "Pesquisa rápida por nome ou CPF do paciente;")
    item_lista(doc,
        "Geração automatizada de indicadores de desempenho (taxa de "
        "abandono do fumo, frequência de participação e histórico de "
        "recaídas);")
    item_lista(doc,
        "Relatórios e histórico individual do paciente para apoio à decisão "
        "clínica;")
    item_lista(doc,
        "Cadastro de usuários do sistema.")

    subtitulo(doc, "3.4 Modelagem do Banco de Dados", negrito=False)
    novo_paragrafo(doc,
        "O banco de dados relacional foi modelado seguindo as etapas de "
        "modelagem conceitual, lógica e física. A Figura 1 apresenta o "
        "diagrama do banco de dados, contemplando as entidades de usuários, "
        "pacientes, atendimentos e indicadores, relacionadas de modo a "
        "preservar a integridade referencial e permitir a recuperação "
        "eficiente das informações. A Tabela 1 resume os requisitos "
        "funcionais e não funcionais identificados, e a Tabela 2 apresenta "
        "os principais indicadores levantados junto ao Grupo de Tabagismo.")

    # Tabela 1 - Requisitos
    novo_paragrafo(doc, "Tabela 1 – Requisitos funcionais e não funcionais",
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, negrito=True,
                   recuo_primeira=0, espaco_1_5=False, espaco_depois=4)
    tabela1 = doc.add_table(rows=9, cols=2)
    tabela1.style = "Table Grid"
    dados_t1 = [
        ("Tipo", "Requisito"),
        ("Funcional", "RF01 – Autenticar usuários no sistema"),
        ("Funcional", "RF02 – Cadastrar, editar e consultar pacientes"),
        ("Funcional", "RF03 – Registrar atendimentos e evolução clínica"),
        ("Funcional", "RF04 – Pesquisar paciente por nome ou CPF"),
        ("Funcional", "RF05 – Gerar indicadores de desempenho automaticamente"),
        ("Funcional", "RF06 – Emitir relatórios e histórico do paciente"),
        ("Não funcional", "RNF01 – Usabilidade: interface simples e intuitiva"),
        ("Não funcional", "RNF02 – Segurança dos dados e controle de acesso"),
    ]
    for i, (c1, c2) in enumerate(dados_t1):
        for j, texto in enumerate((c1, c2)):
            celula = tabela1.cell(i, j)
            celula.text = ""
            p = celula.paragraphs[0]
            run = p.add_run(texto)
            run.font.name = FONTE
            run.font.size = Pt(10)
            run.font.color.rgb = COR
            if i == 0:
                run.bold = True
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    novo_paragrafo(doc, "", recuo_primeira=0, espaco_depois=6)

    # Tabela 2 - Indicadores
    novo_paragrafo(doc, "Tabela 2 – Indicadores levantados no Grupo de Tabagismo",
                   alinhamento=WD_ALIGN_PARAGRAPH.CENTER, negrito=True,
                   recuo_primeira=0, espaco_1_5=False, espaco_depois=4)
    tabela2 = doc.add_table(rows=6, cols=2)
    tabela2.style = "Table Grid"
    dados_t2 = [
        ("Indicador", "Descrição"),
        ("Frequência de participação", "Número de reuniões frequentadas pelo paciente no período"),
        ("Taxa de abandono do fumo", "Percentual de pacientes que permanecem sem fumar após o programa"),
        ("Histórico de recaídas", "Registro de recaídas e reinício do tratamento"),
        ("Tempo sem fumar", "Duração do período sem consumo de cigarro"),
        ("Aderência ao tratamento", "Proporção de pacientes que concluem o programa"),
    ]
    for i, (c1, c2) in enumerate(dados_t2):
        for j, texto in enumerate((c1, c2)):
            celula = tabela2.cell(i, j)
            celula.text = ""
            p = celula.paragraphs[0]
            run = p.add_run(texto)
            run.font.name = FONTE
            run.font.size = Pt(10)
            run.font.color.rgb = COR
            if i == 0:
                run.bold = True
            p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    novo_paragrafo(doc, "", recuo_primeira=0, espaco_depois=6)

    subtitulo(doc, "3.5 Validação e feedback da comunidade", negrito=False)
    novo_paragrafo(doc,
        "A solução final foi apresentada à comunidade externa, "
        "especificamente à farmacêutica da UBS do Ipiranga, que avaliou a "
        "usabilidade e a pertinência dos campos de dados. O feedback "
        "coletado indicou que o sistema atende à necessidade de "
        "centralização das informações e redução do trabalho administrativo, "
        "sendo apontada a importância de manter a interface simples para não "
        "prejudicar o tempo de atendimento clínico. A partir desse retorno, "
        "foram realizados ajustes de usabilidade e a automatização dos "
        "cálculos dos indicadores, consolidando a versão final da solução.")

    # =====================================================================
    # 11 BLOCO: 4 CONSIDERACOES FINAIS
    # =====================================================================

    titulo_capitulo(doc, "4 Considerações finais")

    consideracoes = [
        ("Este Projeto Integrador teve como objetivo desenvolver um "
         "software web com banco de dados estruturado para a padronização "
         "e digitalização do registro de indicadores de desempenho dos "
         "pacientes do Grupo de Tabagismo da UBS do Ipiranga. Ao final do "
         "trabalho, é possível afirmar que o objetivo geral foi alcançado, "
         "bem como os objetivos específicos, que permitiram levantar os "
         "métodos atuais de registro, identificar as dificuldades dos "
         "profissionais de saúde, descrever os requisitos do sistema, "
         "determinar a estrutura do banco de dados, analisar a viabilidade "
         "técnica e verificar a eficácia da solução junto à comunidade "
         "externa."),
        ("Os resultados obtidos, à luz das referências estudadas, "
         "confirmam que a utilização de um Sistema de Gerenciamento de "
         "Banco de Dados Relacional, aliada ao desenvolvimento com "
         "framework web, proporciona integridade, organização e "
         "recuperação eficiente da informação (SILBERSCHATZ; KORTH; "
         "SUDARSHAN, 2020). A abordagem do Design Thinking mostrou-se "
         "fundamental para garantir que a solução estivesse centrada nas "
         "necessidades reais da farmacêutica e da equipe de saúde "
         "(BROWN, 2019)."),
        ("Como contribuições, o projeto entregou um sistema funcional que "
         "reduz o tempo administrativo, cria um histórico digital confiável "
         "e gera indicadores precisos para o acompanhamento dos "
         "participantes. Entre as limitações, destacam-se o escopo "
         "delimitado a uma única unidade de saúde e a necessidade de "
         "ampliação dos testes em ambiente de produção para avaliar o "
         "desempenho em larga escala."),
        ("O impacto na comunidade externa foi positivo: a farmacêutica "
         "responsável passou a contar com uma ferramenta centralizada que "
         "permite uma análise crítica rápida e baseada em dados reais sobre "
         "a eficácia do programa, fortalecendo as políticas de combate ao "
         "tabagismo na comunidade local. Dessa forma, o projeto demonstra a "
         "importância da transformação digital nos serviços públicos de "
         "saúde e a aplicabilidade dos conhecimentos adquiridos no curso de "
         "Tecnologia da Informação."),
    ]
    for texto in consideracoes:
        novo_paragrafo(doc, texto)

    # =====================================================================
    # 12 BLOCO: REFERENCIAS
    # =====================================================================

    titulo_capitulo(doc, "Referências")

    referencias = [
        "ABNT – Associação Brasileira de Normas Técnicas. NBR 14724: "
        "Informação e documentação. Trabalhos Acadêmicos - Apresentação. "
        "Rio de Janeiro: ABNT, 2011.",
        "BRASIL. Ministério da Saúde. Instituto Nacional de Câncer (INCA). "
        "Tabagismo. Rio de Janeiro: INCA, 2022. Disponível em: "
        "https://www.inca.gov.br/tabagismo. Acesso em: 4 abr. 2026.",
        "BROWN, Tim. Design Thinking: uma metodologia poderosa para "
        "decretar o fim das velhas ideias. 2. ed. Rio de Janeiro: Alta "
        "Books, 2019.",
        "FLANAGAN, David. JavaScript: o guia definitivo. 7. ed. Porto "
        "Alegre: Bookman, 2021.",
        "PRESSMAN, Roger S.; MAXIM, Bruce R. Engenharia de Software: uma "
        "abordagem profissional. 9. ed. Porto Alegre: AMGH, 2021.",
        "SEVERINO, Antônio Joaquim. Metodologia do trabalho científico. "
        "22. ed. rev. e ampl. São Paulo: Cortez, 2002.",
        "SILBERSCHATZ, Abraham; KORTH, Henry F.; SUDARSHAN, S. Sistema de "
        "banco de dados. 7. ed. Rio de Janeiro: Elsevier, 2020.",
    ]
    for ref in referencias:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf = p.paragraph_format
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        pf.left_indent = Cm(1.25)
        pf.first_line_indent = Cm(-1.25)
        pf.space_after = Pt(8)
        run = p.add_run(ref)
        run.font.name = FONTE
        run.font.size = Pt(12)
        run.font.color.rgb = COR

    # =====================================================================
    # 13 BLOCO: ANEXOS (OPCIONAL)
    # =====================================================================

    titulo_capitulo(doc, "Anexos")
    novo_paragrafo(doc,
        "Os anexos apresentam materiais coletados durante a pesquisa e "
        "etapas do desenvolvimento, conforme as Figuras 8 a 11: os "
        "wireframes de baixa fidelidade das telas do sistema e as "
        "anotações realizadas durante o acompanhamento de uma reunião do "
        "grupo de tabagismo, validadas pela farmacêutica da unidade.")

    subtitulo(doc, "Anexo A – Wireframes de baixa fidelidade", negrito=False)
    novo_paragrafo(doc,
        "Os wireframes de baixa fidelidade (Figuras 8 e 9) foram elaborados "
        "na etapa de prototipagem, apresentando as telas de login, seleção "
        "de ferramentas, pesquisa, resultado da pesquisa, adicionar "
        "paciente e adicionar usuário.")

    subtitulo(doc, "Anexo B – Anotações do acompanhamento da reunião",
              negrito=False)
    novo_paragrafo(doc,
        "As anotações (Figuras 10 e 11) foram realizadas durante o "
        "acompanhamento de uma reunião do grupo de tabagismo da UBS do "
        "Ipiranga, contendo os pontos utilizados para a definição dos "
        "indicadores do sistema.")

    # =====================================================================
    # 14 BLOCO: APENDICES (OPCIONAL)
    # =====================================================================

    titulo_capitulo(doc, "Apêndices")
    novo_paragrafo(doc,
        "Apêndice A – Questionário/roteiro de entrevista utilizado na "
        "imersão com a farmacêutica da UBS do Ipiranga.")
    novo_paragrafo(doc,
        "Apêndice B – Termo de consentimento e autorização de uso de dados "
        "para fins acadêmicos, aplicado junto à comunidade externa.")

    # ------------------------------------------------------------------
    # Salvar documento
    # ------------------------------------------------------------------
    os.makedirs("documents", exist_ok=True)
    caminho = os.path.join("documents", "Relatorio_Final_PI_UNIVESP.docx")
    doc.save(caminho)
    print(f"OK - Relatorio salvo em: {caminho}")


if __name__ == "__main__":
    main()
