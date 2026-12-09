from pathlib import Path
from datetime import date

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.lib.colors import HexColor
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, Image, Flowable
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


ROOT = Path(r"C:\Users\Mel\Desktop\front_3DS")
OUT = ROOT / "output" / "pdf" / "Documentacao_Tecnica_HUB_DS_ABNT_2026.pdf"
OUT.parent.mkdir(parents=True, exist_ok=True)


# Fonte Arial para uma apresentação acadêmica simples e consistente com a ABNT.
FONT_DIR = Path(r"C:\Windows\Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("CourierNew", str(FONT_DIR / "cour.ttf")))
pdfmetrics.registerFont(TTFont("CourierNew-Bold", str(FONT_DIR / "courbd.ttf")))

PAGE_W, PAGE_H = A4
PURPLE = HexColor("#30134F")
GOLD = HexColor("#C89317")
INK = HexColor("#17131D")
GREY = HexColor("#F1F1F3")
MID_GREY = HexColor("#61616B")
LINE = HexColor("#B6B3BA")
TEXT_START_PAGE = 8


def esc(value):
    return (value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


class HubDoc(BaseDocTemplate):
    """Documento com margens ABNT e índice alimentado pelos títulos."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.allowSplitting = 1

    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            style = flowable.style.name
            if style in ("H1", "H2"):
                level = 0 if style == "H1" else 1
                text = flowable.getPlainText()
                key = f"{style}-{self.seq.nextf('heading')}"
                self.canv.bookmarkPage(key)
                self.notify("TOCEntry", (level, text, self.page - TEXT_START_PAGE + 1, key))


class Rule(Flowable):
    def __init__(self, width=4.4 * cm, color=PURPLE, height=0.08 * cm):
        super().__init__()
        self.width = width
        self.color = color
        self.height = height

    def wrap(self, avail_width, avail_height):
        return self.width, self.height

    def draw(self):
        self.canv.setFillColor(self.color)
        self.canv.rect(0, 0, self.width, self.height, stroke=0, fill=1)


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverSchool", parent=styles["Normal"], fontName="Arial-Bold", fontSize=13,
    leading=18, alignment=TA_CENTER, spaceAfter=0,
))
styles.add(ParagraphStyle(
    name="CoverAuthors", parent=styles["Normal"], fontName="Arial", fontSize=12,
    leading=19, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Normal"], fontName="Arial-Bold", fontSize=16,
    leading=23, alignment=TA_CENTER, spaceAfter=11,
))
styles.add(ParagraphStyle(
    name="CoverSub", parent=styles["Normal"], fontName="Arial", fontSize=12,
    leading=18, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="AcademicTitle", parent=styles["Normal"], fontName="Arial-Bold", fontSize=12,
    leading=18, alignment=TA_CENTER,
))
styles.add(ParagraphStyle(
    name="Epigraph", parent=styles["Normal"], fontName="Arial", fontSize=10,
    leading=14, alignment=TA_LEFT, leftIndent=8.5 * cm,
))
styles.add(ParagraphStyle(
    name="Body", parent=styles["Normal"], fontName="Arial", fontSize=12,
    leading=18, alignment=TA_JUSTIFY, firstLineIndent=1.25 * cm, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="BodyNoIndent", parent=styles["Normal"], fontName="Arial", fontSize=12,
    leading=18, alignment=TA_JUSTIFY, spaceAfter=7,
))
styles.add(ParagraphStyle(
    name="H1", parent=styles["Normal"], fontName="Arial-Bold", fontSize=12,
    leading=18, alignment=TA_LEFT, spaceBefore=12, spaceAfter=14,
    keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="H2", parent=styles["Normal"], fontName="Arial-Bold", fontSize=12,
    leading=18, alignment=TA_LEFT, spaceBefore=10, spaceAfter=10,
    keepWithNext=True,
))
styles.add(ParagraphStyle(
    name="List", parent=styles["Normal"], fontName="Arial", fontSize=12,
    leading=18, alignment=TA_JUSTIFY, leftIndent=0.8 * cm, firstLineIndent=-0.5 * cm,
    spaceAfter=3,
))
styles.add(ParagraphStyle(
    name="Caption", parent=styles["Normal"], fontName="Arial", fontSize=10,
    leading=13, alignment=TA_LEFT, spaceBefore=8, spaceAfter=4,
))
styles.add(ParagraphStyle(
    name="Source", parent=styles["Normal"], fontName="Arial", fontSize=9,
    leading=11, alignment=TA_LEFT, spaceBefore=3, spaceAfter=9,
))
styles.add(ParagraphStyle(
    name="Table", parent=styles["Normal"], fontName="Arial", fontSize=8.3,
    leading=10.5, alignment=TA_LEFT,
))
styles.add(ParagraphStyle(
    name="TableHead", parent=styles["Normal"], fontName="Arial-Bold", fontSize=8.3,
    leading=10.5, alignment=TA_LEFT, textColor=colors.white,
))
styles.add(ParagraphStyle(
    name="HubCode", parent=styles["Normal"], fontName="CourierNew", fontSize=8.2,
    leading=11, leftIndent=0.35 * cm, rightIndent=0.35 * cm, backColor=HexColor("#F4F2F6"),
    borderColor=HexColor("#D9D3E0"), borderWidth=0.35, borderPadding=7, spaceBefore=5,
    spaceAfter=10,
))
styles.add(ParagraphStyle(
    name="TOC", parent=styles["Normal"], fontName="Arial", fontSize=10.5,
    leading=16, leftIndent=0, firstLineIndent=0,
))
styles.add(ParagraphStyle(
    name="Reference", parent=styles["Normal"], fontName="Arial", fontSize=10,
    leading=14, alignment=TA_LEFT, spaceAfter=8,
))


def P(text, style="Body"):
    return Paragraph(text, styles[style])


def title(text, level=1):
    return P(text, "H1" if level == 1 else "H2")


def bullet(text):
    return P(f"• {text}", "List")


def code(text):
    return [P(esc(text).replace("\n", "<br/>"), "HubCode")]


def caption(label, content):
    return P(f"{label} – {content}", "Caption")


def source(text="elaborado pelos autores (2026)."):
    return P(f"Fonte: {text}", "Source")


def table(label, title_text, headers, rows, widths):
    result = [caption(label, title_text)]
    data = [[P(str(x), "TableHead") for x in headers]]
    data += [[P(str(cell), "Table") for cell in row] for row in rows]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PURPLE),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.3, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, GREY]),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    result += [t, source()]
    return result


def diagram(label, title_text, cells):
    """Fluxo técnico legível no PDF, dispensando imagem externa."""
    story = [caption(label, title_text)]
    rendered = []
    for index, (name, desc) in enumerate(cells):
        card = Table([[P(f"<b>{name}</b><br/>{desc}", "Table")]], colWidths=[4.35 * cm])
        card.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), HexColor("#F6F2FA")),
            ("BOX", (0, 0), (-1, -1), 0.6, PURPLE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 8),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
        ]))
        rendered.append(card)
        if index < len(cells) - 1:
            rendered.append(Paragraph("→", ParagraphStyle("Arrow", fontName="Arial-Bold", fontSize=15, textColor=GOLD, alignment=TA_CENTER)))
    block = Table([rendered], colWidths=[4.35 * cm, 0.6 * cm, 4.35 * cm, 0.6 * cm, 4.35 * cm], hAlign="LEFT") if len(cells) == 3 else None
    if block:
        block.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
        story.append(block)
    else:
        story.extend(rendered)
    story.append(source())
    return story


def cover(story):
    authors = [
        "Abel Sobreira de Jesus", "David Gilz Noda de Souza", "Enzo Anselmo Sousa",
        "Laura Melges Moser", "Matheus Passiani Rosa", "Melissa Almeida Dias Rodrigues",
    ]
    story.extend([
        Spacer(1, 2.0 * cm), P("ESCOLA ESTADUAL MARIA AUGUSTA SIQUEIRA", "CoverSchool"),
        Spacer(1, 1.2 * cm), P("<br/>".join(authors), "CoverAuthors"),
        Spacer(1, 7.0 * cm), P("DOCUMENTAÇÃO TÉCNICA DO HUB DS", "CoverTitle"),
        P("Sistema web da turma 3º DS", "CoverSub"), Spacer(1, 5.2 * cm),
        P("Osasco", "CoverSub"), P("2026", "CoverSub"), PageBreak(),
        Spacer(1, 1.0 * cm), P("<br/>".join(authors), "CoverAuthors"),
        Spacer(1, 6.0 * cm), P("DOCUMENTAÇÃO TÉCNICA DO HUB DS", "CoverTitle"),
        P("Sistema web da turma 3º DS", "CoverSub"), Spacer(1, 2.3 * cm),
        P("Trabalho técnico apresentado ao curso de Desenvolvimento de Sistemas da Escola Estadual Maria Augusta Siqueira. Esta edição consolida a arquitetura atual do sistema, o conteúdo curricular e a integração com o Google Calendar.", "Epigraph"),
        Spacer(1, 3.7 * cm), P("Osasco", "CoverSub"), P("2026", "CoverSub"), PageBreak(),
    ])


def preliminaries(story):
    story += [P("RESUMO", "AcademicTitle"), Spacer(1, 0.8 * cm)]
    story += [P("O HUB DS é uma aplicação web da turma de Desenvolvimento de Sistemas (3º DS) da Escola Estadual Maria Augusta Siqueira. O sistema centraliza apresentação da turma, avisos, próximos eventos, calendário, grade curricular e contato. A versão documentada é uma aplicação de página única desenvolvida com React e Vite, com navegação por hash, tema claro/escuro, interface responsiva e recursos de acessibilidade. Sua principal evolução é a integração direta, autorizada pelo usuário, com a API Google Calendar: após o consentimento OAuth, o site lista, cria e exclui eventos do calendário principal da conta conectada e reaproveita esses dados nas áreas de avisos e próximos eventos. Esta documentação organiza os aspectos funcionais, técnicos, operacionais, de segurança e de manutenção do projeto, além de registrar os conteúdos acadêmicos dos 3º e 4º bimestres. O texto foi revisado com apresentação acadêmica baseada nas diretrizes da ABNT e atualizado a partir do código-fonte disponível em dezembro de 2026.", "Body")]
    story += [P("Palavras-chave: desenvolvimento web; React; Google Calendar; OAuth 2.0; acessibilidade; calendário.", "BodyNoIndent"), PageBreak()]
    story += [P("ABSTRACT", "AcademicTitle"), Spacer(1, 0.8 * cm)]
    story += [P("HUB DS is a web application for the Systems Development class (3rd DS) at Escola Estadual Maria Augusta Siqueira. It centralizes the class presentation, notices, upcoming events, calendar, curriculum and contact area. The documented version is a React and Vite single-page application with hash-based navigation, light/dark themes, responsive interface and accessibility features. Its main evolution is a direct, user-authorized integration with the Google Calendar API: after OAuth consent, the website lists, creates and deletes events from the signed-in account's primary calendar and reuses them in the notice and upcoming-event sections. This document records the functional, technical, operational, security and maintenance aspects of the project, as well as the academic content for the third and fourth terms. The text was reviewed using ABNT-inspired academic presentation rules and updated from the source code available in December 2026.", "Body")]
    story += [P("Keywords: web development; React; Google Calendar; OAuth 2.0; accessibility; calendar.", "BodyNoIndent"), PageBreak()]
    story += [P("LISTA DE FIGURAS", "AcademicTitle"), Spacer(1, 0.5 * cm)]
    for item in [
        "Figura 1 – Arquitetura geral do HUB DS",
        "Figura 2 – Relação entre o calendário e os painéis da página inicial",
        "Figura 3 – Fluxo de autorização e dados do Google Calendar",
    ]:
        story.append(P(item, "TOC"))
    story += [Spacer(1, 0.55 * cm), P("LISTA DE QUADROS", "AcademicTitle"), Spacer(1, 0.5 * cm)]
    for item in [
        "Quadro 1 – Identificação do projeto", "Quadro 2 – Tecnologias e responsabilidades",
        "Quadro 3 – Requisitos funcionais", "Quadro 4 – Requisitos não funcionais",
        "Quadro 5 – Regras de negócio", "Quadro 6 – Rotas e âncoras da interface",
        "Quadro 7 – Arquivos que compõem a integração", "Quadro 8 – Operações da Google Calendar API",
        "Quadro 9 – Mapeamento entre interface e recurso Event", "Quadro 10 – Situações e resposta da interface",
        "Quadro 11 – Estrutura interna de evento", "Quadro 12 – Acessibilidade presente",
        "Quadro 13 – Mapa resumido dos arquivos ativos", "Quadro 14 – Roteiro de testes",
        "Quadro 15 – Controles e cuidados de segurança", "Quadro 16 – Conteúdos por disciplina e bimestre",
        "Quadro 17 – Riscos e melhorias priorizadas",
    ]:
        story.append(P(item, "TOC"))
    story.append(PageBreak())
    story += [P("SUMÁRIO", "AcademicTitle"), Spacer(1, 0.35 * cm)]
    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle(name="TOC1", fontName="Arial", fontSize=10.5, leading=15, leftIndent=0, firstLineIndent=0, spaceBefore=2),
        ParagraphStyle(name="TOC2", fontName="Arial", fontSize=9.5, leading=13.5, leftIndent=0.65 * cm, firstLineIndent=0, textColor=MID_GREY),
    ]
    story += [toc, PageBreak()]


def add_intro(story):
    story += [title("1 INTRODUÇÃO")]
    story += [P("O HUB DS nasceu para reunir, em um só lugar, informações que normalmente circulam em mensagens, documentos e anotações individuais. A versão atual reúne identidade da turma, avisos, programação de eventos, calendário, grade curricular e contato em uma experiência única para computador e celular.")]
    story += [title("1.1 Atualização desta edição", 2)]
    story += [P("Esta edição substitui descrições obsoletas que tratavam o calendário como uma API genérica de criadores, eventos e upload de imagens. No código atual, a agenda é integrada ao Google Calendar diretamente no navegador, mediante autorização da conta Google do usuário. O fluxo antigo de <font name='CourierNew'>/api/creators</font>, <font name='CourierNew'>/api/events</font> e <font name='CourierNew'>/api/upload</font> não é usado pela tela React publicada pelo Vite.")]
    story += [title("1.2 Escopo e método", 2)]
    story += [P("A documentação foi produzida a partir da leitura do código-fonte, dos arquivos de configuração e do comportamento implementado nos componentes da pasta <font name='CourierNew'>src</font>. Foram considerados, principalmente, <font name='CourierNew'>App.jsx</font>, <font name='CourierNew'>CalendarioSection.jsx</font>, as seções de avisos, eventos, turma e grade curricular, <font name='CourierNew'>subjects.js</font>, <font name='CourierNew'>README.md</font>, <font name='CourierNew'>package.json</font>, <font name='CourierNew'>firebase.json</font> e <font name='CourierNew'>.env.example</font>.")]
    story += [P("A apresentação utiliza fonte Arial tamanho 12, espaçamento aproximado de 1,5, margens de 3 cm (superior e esquerda) e 2 cm (inferior e direita), títulos hierarquizados, citações de fontes e referências organizadas. A adequação segue a finalidade técnica deste documento; exigências específicas da escola devem prevalecer quando houver modelo institucional próprio.")]

    story += [title("2 IDENTIFICAÇÃO DO PROJETO")]
    story += table("Quadro 1", "Ficha de identificação do projeto", ["Item", "Descrição"], [
        ["Nome", "HUB DS (Hub da turma 3º DS)"],
        ["Tipo", "Aplicação web de página única (SPA)"],
        ["Público", "Estudantes, docentes, responsáveis e visitantes da turma"],
        ["Instituição", "Escola Estadual Maria Augusta Siqueira"],
        ["Tecnologia-base", "React 19, Vite 8, CSS e JavaScript"],
        ["Agenda", "Google Identity Services + Google Calendar REST API"],
        ["Hospedagem", "Firebase Hosting, projeto hub-3ds-site"],
        ["Versão documentada", "Código disponível em dezembro de 2026"],
    ], [4.2 * cm, 11.6 * cm])

    story += [title("3 PROBLEMA, PÚBLICO-ALVO E JUSTIFICATIVA")]
    story += [P("A rotina escolar concentra datas, atividades, provas, reuniões e conteúdos em diversos canais. Quando não existe um ponto comum de consulta, aumenta a chance de desencontro de informações, perda de prazos e dificuldade de apresentação da turma para novos visitantes.")]
    story += [P("O sistema atende prioritariamente a estudantes da turma, mas foi pensado para qualquer pessoa que precise consultar informações públicas. A conexão à agenda é uma decisão individual: cada pessoa conecta a própria conta Google e visualiza os eventos acessíveis por ela. Assim, o site não centraliza senhas, não cria uma conta interna e não transfere a responsabilidade da agenda para um banco de dados próprio.")]

    story += [title("4 OBJETIVOS")]
    story += [title("4.1 Objetivo geral", 2), P("Disponibilizar um hub digital responsivo, acessível e visualmente coerente para centralizar as informações e a programação da turma 3º DS.")]
    story += [title("4.2 Objetivos específicos", 2)]
    story += [bullet("Apresentar a identidade e os integrantes da turma de modo visual e navegável."), bullet("Exibir avisos do dia e os próximos compromissos provenientes da agenda conectada."), bullet("Permitir que o usuário consulte, crie e exclua eventos do próprio Google Calendar, após consentimento."), bullet("Organizar as disciplinas em páginas próprias, com conteúdos dos 3º e 4º bimestres."), bullet("Oferecer tema claro/escuro, navegação por teclado, foco visível e adaptação a telas pequenas."), bullet("Documentar configuração, publicação, segurança e manutenção do projeto.")]


def add_overview_and_requirements(story):
    story += [title("5 VISÃO GERAL DO SISTEMA")]
    story += [P("Na página inicial, o visitante encontra a capa com a marca 3º DS e a pantera, a faixa de avisos, a seção da turma, os próximos eventos, o calendário e a grade curricular. A navegação superior conduz para as âncoras da página, enquanto cada disciplina é aberta em uma rota com hash próprio. O rodapé encerra a experiência com uma composição de vidro, atalhos e identidade do curso.")]
    story += diagram("Figura 1", "Arquitetura geral do HUB DS", [
        ("Navegador", "SPA React renderizada pelo Vite; estado local para tema, navegação e visualização."),
        ("Google Identity Services", "Janela de escolha de conta e consentimento OAuth 2.0 iniciado pelo usuário."),
        ("Google Calendar API", "Leitura, criação e exclusão de eventos no calendário principal autorizado."),
    ])
    story += [P("O Firebase Hosting entrega os arquivos estáticos gerados em <font name='CourierNew'>dist</font>. A integração da agenda não exige servidor próprio na arquitetura atual: as requisições autenticadas saem do navegador para a API oficial do Google. O projeto possui também uma pasta <font name='CourierNew'>app</font> com rotas de uma estrutura Next legada; ela não é o caminho usado pela aplicação Vite descrita neste documento.")]

    story += table("Quadro 2", "Tecnologias e responsabilidades", ["Tecnologia", "Uso no projeto"], [
        ["React 19", "Componentização, estado, efeitos e renderização da SPA."],
        ["Vite 8", "Servidor de desenvolvimento e geração do build de produção."],
        ["Framer Motion", "Entradas, transições e microinterações das seções."],
        ["CSS", "Layout, temas, responsividade, efeitos de vidro e identidade visual."],
        ["Google Identity Services", "Obtenção do token OAuth por interação explícita do usuário."],
        ["Google Calendar API v3", "Lista, inserção e exclusão de eventos do calendário."],
        ["Firebase Hosting", "Publicação estática e redirecionamento para a SPA."],
        ["ESLint", "Verificação estática do código JavaScript e JSX."],
    ], [4.5 * cm, 11.3 * cm])

    story += [title("6 USUÁRIOS, REQUISITOS E REGRAS DE NEGÓCIO")]
    story += [title("6.1 Perfis", 2), P("O site é público e não mantém cadastro interno. O visitante consulta a página; o usuário que autoriza uma conta Google também pode manipular os eventos permitidos pelo escopo OAuth. A autorização pertence à conta Google selecionada e não transforma o site em um sistema de login de alunos.")]
    story += table("Quadro 3", "Requisitos funcionais", ["Código", "Requisito", "Componente principal"], [
        ["RF01", "Alternar tema claro/escuro e lembrar a escolha localmente.", "App.jsx / Navbar.jsx"],
        ["RF02", "Navegar pelas seções e pelas páginas de disciplina por hash.", "Navbar.jsx / App.jsx"],
        ["RF03", "Apresentar integrantes em cards e carrosséis animados.", "Turma.jsx"],
        ["RF04", "Exibir os avisos do dia a partir da agenda conectada.", "Avisos.jsx"],
        ["RF05", "Exibir até três compromissos futuros em ordem cronológica.", "Eventos.jsx"],
        ["RF06", "Solicitar consentimento e conectar ao Google Calendar.", "CalendarioSection.jsx"],
        ["RF07", "Visualizar eventos por mês e criar eventos com ou sem horário.", "CalendarioSection.jsx"],
        ["RF08", "Excluir evento mediante confirmação na interface.", "CalendarioSection.jsx"],
        ["RF09", "Listar sete disciplinas e abrir seus conteúdos por bimestre.", "GradeSection.jsx / SubjectPage.jsx"],
    ], [1.5 * cm, 9.5 * cm, 4.8 * cm])
    story += table("Quadro 4", "Requisitos não funcionais", ["Código", "Descrição"], [
        ["RNF01", "Layout responsivo para telas estreitas e largas; sem dependência de uma resolução fixa."],
        ["RNF02", "Interface em português do Brasil, com semântica HTML, foco e textos alternativos."],
        ["RNF03", "Integração segura por HTTPS, OAuth e escopo mínimo aplicável ao caso de uso."],
        ["RNF04", "Tema preferido armazenado somente no navegador, com funcionamento degradado se o armazenamento falhar."],
        ["RNF05", "Build e análise estática executáveis por comandos npm padronizados."],
    ], [2 * cm, 13.8 * cm])
    story += table("Quadro 5", "Regras de negócio relevantes", ["Código", "Regra"], [
        ["RN01", "O tema escuro é o padrão; a preferência usa a chave local 3ds-theme."],
        ["RN02", "Para salvar um evento, título, data e nome de quem cria são obrigatórios."],
        ["RN03", "Horário inicial e final devem ser informados juntos; se ambos ficarem vazios, o evento é de dia inteiro."],
        ["RN04", "O calendário exibido é o primary da conta Google autorizada."],
        ["RN05", "Somente após conexão os painéis Avisos e Próximos eventos recebem dados do Google Calendar."],
        ["RN06", "Em 401, o token armazenado na sessão é removido e o usuário é orientado a reconectar."],
        ["RN07", "Tipo, criador e responsáveis são dados privados estendidos do evento, sem substituir título, data ou descrição do Google."],
    ], [2 * cm, 13.8 * cm])


def add_modules(story):
    story += [title("7 MÓDULOS E EXPERIÊNCIA DA INTERFACE")]
    story += [title("7.1 Componente raiz e navegação", 2)]
    story += [P("<font name='CourierNew'>App.jsx</font> é o ponto de coordenação da interface. Ele mantém o modo de cor, monitora <font name='CourierNew'>window.location.hash</font>, ajusta o título da aba e alterna entre a página inicial e a página de uma disciplina. A escolha de tema é registrada em <font name='CourierNew'>localStorage</font> sob a chave <font name='CourierNew'>3ds-theme</font>; se esse armazenamento não estiver disponível, a interface continua utilizável com o tema padrão.")]
    story += table("Quadro 6", "Rotas e âncoras da interface", ["Endereço", "Resultado"], [
        ["#inicio", "Topo da página inicial."], ["#turma", "Seção de integrantes."], ["#eventos", "Seção Próximos eventos."],
        ["#calendario", "Seção Agenda e conexão com o Google Calendar."], ["#materias", "Grade curricular."],
        ["#/materias/<id>", "Tela individual da disciplina; exemplo: #/materias/front-end."], ["#contato", "Rodapé de contato."],
    ], [4.5 * cm, 11.3 * cm])
    story += [title("7.2 Avisos, eventos e calendário", 2)]
    story += [P("O calendário é a fonte dos compromissos quando existe uma conta conectada. <font name='CourierNew'>CalendarioSection</font> disponibiliza duas coleções para o componente raiz: eventos futuros e eventos do dia. <font name='CourierNew'>Eventos</font> ordena e exibe os três primeiros compromissos futuros; <font name='CourierNew'>Avisos</font> filtra os eventos cuja data coincide com o dia corrente. Antes da autorização, ambas as áreas apresentam uma orientação para conectar a agenda.")]
    story += diagram("Figura 2", "Relação entre calendário, avisos e próximos eventos", [
        ("CalendarioSection", "Busca eventos do mês, os próximos 24 itens e os itens de hoje."),
        ("App.jsx", "Armazena googleEvents e todayGoogleEvents no estado compartilhado."),
        ("Avisos / Eventos", "Apresentam compromissos de hoje e os três próximos, respectivamente."),
    ])
    story += [title("7.3 Turma, grade e contato", 2)]
    story += [P("A seção Turma monta cartões a partir de uma lista de integrantes e utiliza cópias da lista para manter os dois carrosséis contínuos. A Grade Curricular percorre o array <font name='CourierNew'>subjects</font> e monta um cartão por disciplina. Cada item contém id, nome, professor, resumo e conteúdos dos dois bimestres; adicionar uma disciplina ao array atualiza a grade e a navegação de continuação de forma automática.")]
    story += [P("O rodapé é uma área de contato com composição translúcida e chamadas para os canais da turma. Ele também fornece a navegação de retorno ao início. Essa escolha preserva a identidade de roxo, amarelo e superfícies com vidro usada no restante da experiência.")]


def add_calendar(story):
    story += [title("8 INTEGRAÇÃO COM GOOGLE CALENDAR")]
    story += [title("8.1 Objetivo e delimitação", 2)]
    story += [P("A integração coloca a agenda real do usuário na experiência do HUB DS. Ela não usa uma chave de API nem um segredo OAuth no front-end. Em vez disso, o botão <b>Conectar Google Calendar</b> abre o fluxo oficial de escolha de conta e consentimento. Depois da aprovação, o navegador recebe um token de acesso temporário e faz requisições REST autenticadas à API do Google.")]
    story += [P("O escopo aplicado é o seguinte:")]
    story += code("https://www.googleapis.com/auth/calendar.events.owned")
    story += [P("Ele permite ver, criar, alterar e excluir eventos em calendários que a conta possui. O sistema trabalha com o identificador <font name='CourierNew'>primary</font>, que representa o calendário principal da conta selecionada. Portanto, a visualização pode variar de pessoa para pessoa, de acordo com a conta e as permissões concedidas.")]
    story += diagram("Figura 3", "Fluxo de autorização e dados do Google Calendar", [
        ("1. Gesto do usuário", "Clique em Conectar Google Calendar inicia a solicitação."),
        ("2. Google Identity Services", "Conta, autenticação e consentimento retornam um access token temporário."),
        ("3. Calendar API v3", "O token Bearer autoriza GET, POST e DELETE no calendário primary."),
    ])

    story += [title("8.2 Arquivos envolvidos", 2)]
    story += table("Quadro 7", "Arquivos que compõem a integração", ["Arquivo", "Responsabilidade"], [
        ["index.html", "Carrega a biblioteca Google Identity Services: accounts.google.com/gsi/client."],
        [".env.example", "Documenta a variável VITE_GOOGLE_CLIENT_ID."],
        ["CalendarioSection.jsx", "Solicita token, chama a API, formata dados, cria e exclui eventos."],
        ["App.jsx", "Recebe listas de eventos para alimentar Avisos e Eventos."],
        ["Avisos.jsx / Eventos.jsx", "Apresentam eventos de hoje e próximos eventos após a conexão."],
        ["README.md", "Registra configuração local e de produção do OAuth."],
        ["firebase.json / .firebaserc", "Publicação estática no Firebase Hosting hub-3ds-site."],
    ], [4.6 * cm, 11.2 * cm])

    story += [title("8.3 Configuração no Google Cloud", 2)]
    story += [P("A configuração é uma etapa externa ao repositório, pois envolve credenciais e políticas da conta Google. O procedimento recomendado é o seguinte:")]
    for item in [
        "No projeto Google Cloud associado ao site, ativar a Google Calendar API.",
        "Configurar a tela de consentimento OAuth e informar os dados solicitados pela plataforma.",
        "Criar uma credencial OAuth 2.0 do tipo Aplicativo da Web.",
        "Cadastrar as origens JavaScript autorizadas: https://hub-3ds-site.web.app em produção e http://localhost:5173 no desenvolvimento local.",
        "Copiar .env.example para .env.local e preencher o Client ID. Arquivos .env.local não devem ser publicados no repositório.",
        "Publicar o build depois de validar a origem autorizada e a tela de consentimento.",
    ]:
        story.append(bullet(item))
    story += code("# .env.local\nVITE_GOOGLE_CLIENT_ID=seu-client-id.apps.googleusercontent.com")
    story += [P("O Client ID identifica o aplicativo e pode ficar no código entregue ao navegador. O client secret não pode ser usado nem armazenado no front-end. A proteção do acesso decorre do consentimento da conta e do token de curta duração emitido pelo Google.")]

    story += [title("8.4 Autorização OAuth no navegador", 2)]
    story += [P("Ao clicar no botão, o código verifica se a variável de ambiente e a biblioteca Google estão disponíveis. Em seguida, chama <font name='CourierNew'>google.accounts.oauth2.initTokenClient()</font> com o Client ID e o escopo necessário. A chamada <font name='CourierNew'>requestAccessToken()</font> só acontece como consequência direta do clique, o que respeita o modelo de interação esperado pelo Google.")]
    story += code("const tokenClient = window.google.accounts.oauth2.initTokenClient({\n  client_id: GOOGLE_CLIENT_ID,\n  scope: 'https://www.googleapis.com/auth/calendar.events.owned',\n  callback: onTokenResponse,\n});\ntokenClient.requestAccessToken();")
    story += [P("Quando a resposta não contém erro, o token é mantido no estado do componente e salvo em <font name='CourierNew'>sessionStorage</font> na chave <font name='CourierNew'>3ds-google-calendar-access</font>, acompanhado de <font name='CourierNew'>expiresAt</font>. O carregamento posterior aceita o token apenas se ainda houver mais de 30 segundos de validade. Não há refresh token, nem armazenamento em banco de dados, cookie ou localStorage.")]

    story += [title("8.5 Operações consumidas", 2)]
    story += table("Quadro 8", "Operações da Google Calendar API usadas pelo site", ["Finalidade", "Método e caminho", "Parâmetros principais"], [
        ["Próximos eventos", "GET /calendars/primary/events", "singleEvents=true; orderBy=startTime; timeMin=agora; maxResults=24."],
        ["Eventos de hoje", "GET /calendars/primary/events", "Intervalo entre o início de hoje e o início de amanhã; maxResults=100."],
        ["Eventos do mês", "GET /calendars/primary/events", "Intervalo do primeiro dia do mês até o primeiro dia do mês seguinte; maxResults=250."],
        ["Criar evento", "POST /calendars/primary/events", "Corpo JSON com summary, description, start, end e extendedProperties.private."],
        ["Excluir evento", "DELETE /calendars/primary/events/{eventId}", "eventId codificado com encodeURIComponent; resposta esperada 204."],
    ], [3.2 * cm, 5.2 * cm, 7.4 * cm])
    story += [P("Todas as chamadas são relativas a <font name='CourierNew'>https://www.googleapis.com/calendar/v3</font> e levam o cabeçalho <font name='CourierNew'>Authorization: Bearer &lt;token&gt;</font>. Em respostas bem-sucedidas, a lista recebida é convertida para a estrutura usada pela interface.")]

    story += [title("8.6 Criação e mapeamento dos eventos", 2)]
    story += [P("O formulário exige título, data e nome de quem cria. Eventos com hora usam <font name='CourierNew'>dateTime</font> com o fuso retornado por <font name='CourierNew'>Intl.DateTimeFormat().resolvedOptions().timeZone</font>. Eventos sem horas são enviados como eventos de dia inteiro: a data final é o dia seguinte, pois a API interpreta o fim desse tipo de evento como exclusivo.")]
    story += table("Quadro 9", "Mapeamento entre interface e recurso Event", ["Campo no site", "Campo Google", "Observação"], [
        ["title", "summary", "Título legível do compromisso."],
        ["description", "description", "Descrição livre; pode ficar vazia."],
        ["eventDate + timeStart", "start.dateTime / start.date", "Com horário usa dateTime; sem horário usa date."],
        ["eventDate + timeEnd", "end.dateTime / end.date", "Fim do dia inteiro é o dia posterior."],
        ["type", "extendedProperties.private.threeDsType", "Categoria interna: Trabalho, Prova, Tarefa, Reunião, Evento ou Outro."],
        ["creatorName", "extendedProperties.private.threeDsCreator", "Identificação informada no formulário."],
        ["responsibleNames", "extendedProperties.private.threeDsResponsible", "Responsáveis informados no formulário."],
        ["id", "id", "Identificador retornado pelo Google e usado na exclusão."],
    ], [4.1 * cm, 5.8 * cm, 5.9 * cm])
    story += code("{\n  summary: form.title,\n  description: form.description,\n  start,\n  end,\n  extendedProperties: {\n    private: {\n      threeDsType: form.type,\n      threeDsCreator: creatorName,\n      threeDsResponsible: responsibleNames\n    }\n  }\n}")

    story += [title("8.7 Tratamento de sessão, erros e estados", 2)]
    story += [P("A função interna de requisições centraliza o tratamento de falhas. Ao receber HTTP 401, o componente limpa o token em memória e no sessionStorage, informa que a autorização expirou e devolve valores nulos para os painéis de avisos e eventos. Outros erros exibem a mensagem retornada em <font name='CourierNew'>error.message</font>, quando disponível. A interface também orienta sobre Client ID ausente ou carregamento incompleto da biblioteca de identidade.")]
    story += table("Quadro 10", "Situações observáveis e resposta da interface", ["Situação", "Comportamento"], [
        ["Variável VITE_GOOGLE_CLIENT_ID ausente", "Solicita a configuração antes de permitir a conexão."],
        ["Biblioteca GIS não disponível", "Orienta a atualizar a página para carregar o acesso do Google."],
        ["Consentimento recusado", "Informa que a conexão não foi autorizada; não há eventos carregados."],
        ["Token expirado ou revogado (401)", "Limpa sessão da agenda, define painéis como desconectados e pede nova conexão."],
        ["Falha da API", "Mantém feedback de erro e evita afirmar que o evento foi salvo/excluído."],
        ["Sem agenda conectada", "Avisos e próximos eventos mostram convite para conectar a agenda."],
    ], [5.3 * cm, 10.5 * cm])

    story += [title("8.8 Segurança, privacidade e limites", 2)]
    story += [P("O modelo atual evita que o projeto armazene credenciais permanentes. Ainda assim, o token de acesso no sessionStorage deve ser considerado dado sensível de sessão: scripts de terceiros não confiáveis e vulnerabilidades XSS seriam riscos relevantes. Por esse motivo, o projeto deve continuar evitando inserir conteúdo HTML não confiável, dependências sem revisão e segredos em variáveis expostas pelo Vite.")]
    story += [P("A autorização limita-se aos calendários que a conta possui, conforme o escopo solicitado. Isso não é um sistema de autorização por papel da turma: uma pessoa autorizada pode criar ou excluir eventos da própria agenda principal dentro das permissões da conta. Caso o projeto passe a administrar uma agenda única da turma, será necessário um backend seguro, regras de acesso, auditoria e uma conta/calendário organizacional adequadamente gerenciada.")]
    story += [P("A integração não envia imagem, anexo ou thumbnail, pois o fluxo atual não usa o antigo endpoint de upload. Também não implementa edição de eventos, recorrência, sincronização incremental, notificações próprias nem refresh token. Essas opções devem ser avaliadas antes de serem anunciadas como funcionalidades disponíveis.")]


def add_data_ux(story):
    story += [title("9 MODELO DE DADOS E ESTADO")]
    story += [P("O HUB DS não acessa um banco de dados próprio no fluxo da página Vite. Dados da grade e da turma são arquivos estáticos da aplicação. O conteúdo da agenda é lido do Google Calendar e normalizado para um objeto de interface. Essa separação diminui a duplicação de informações e deixa explícita a origem de cada dado.")]
    story += table("Quadro 11", "Estrutura interna normalizada de evento", ["Campo", "Tipo", "Origem"], [
        ["id", "texto", "item.id retornado pela API."],
        ["title", "texto", "item.summary; usa Sem título quando ausente."],
        ["description", "texto", "item.description ou texto vazio."],
        ["event_date", "AAAA-MM-DD", "start.dateTime ou start.date normalizado para a data local."],
        ["time_start / time_end", "HH:MM", "Derivados de dateTime; vazios nos eventos de dia inteiro."],
        ["type", "texto", "threeDsType ou Evento."],
        ["creator_name", "texto", "threeDsCreator, quando informado."],
        ["responsible_names", "texto", "threeDsResponsible, quando informado."],
        ["src", "texto", "Valor google, que identifica a origem do evento."],
    ], [4.6 * cm, 3.3 * cm, 7.9 * cm])
    story += [P("A função de formatação aceita tanto <font name='CourierNew'>dateTime</font> quanto <font name='CourierNew'>date</font>, o que permite apresentar compromissos com horário e eventos de dia inteiro de maneira consistente. A lista mensal é filtrada pelo prefixo ano-mês; as listas de painéis usam intervalos de data definidos no momento da consulta.")]

    story += [title("10 IDENTIDADE VISUAL, RESPONSIVIDADE E ACESSIBILIDADE")]
    story += [title("10.1 Identidade e interação", 2)]
    story += [P("A identidade usa roxo profundo, amarelo e fundo escuro como base do tema noturno. O tema claro continua disponível e conserva a hierarquia visual. Títulos, bordas, cartões e áreas de vidro dão consistência às seções; o rodapé usa a mesma linguagem de transparência para encerrar a página. Framer Motion é usado para transições de entrada e interação, observando a preferência de redução de movimento declarada em MotionConfig.")]
    story += [title("10.2 Responsividade", 2)]
    story += [P("O layout usa CSS responsivo, dimensões fluidas e pontos de quebra para reorganizar navegação, cartões, calendário e carrosséis. O objetivo é manter a leitura e os controles utilizáveis em telas a partir de aproximadamente 320 px, evitando a necessidade de rolagem horizontal. O calendário deve receber atenção especial em tela pequena, pois combina controles de mês, grade de dias, lista de eventos e formulário de criação.")]
    story += [title("10.3 Acessibilidade presente", 2)]
    story += table("Quadro 12", "Práticas de acessibilidade identificadas", ["Prática", "Aplicação"], [
        ["Idioma declarado", "Documento HTML configurado em pt-BR."],
        ["Textos alternativos", "Imagens da capa e avatares possuem alt descritivo."],
        ["Regiões nomeadas", "Seções e navegação usam rótulos e títulos identificáveis."],
        ["Foco de rota", "Ao abrir disciplina, o título recebe foco programático sem rolar novamente."],
        ["Status dinâmicos", "Mensagens da agenda e áreas de conteúdo usam role=status ou aria-live."],
        ["Redução de movimento", "MotionConfig considera a preferência de redução de movimento do usuário."],
        ["Botões nomeados", "Controles de tema, meses, conexão e exclusão mantêm propósito explícito."],
    ], [4.5 * cm, 11.3 * cm])
    story += [P("Como melhoria contínua, recomenda-se testar contraste com ferramentas automáticas, simular navegação apenas por teclado, validar o comportamento no leitor de tela e manter rótulos claros em novas ações do calendário.")]


def add_implementation(story):
    story += [title("11 ESTRUTURA DO CÓDIGO E MANUTENÇÃO")]
    story += [P("O código-fonte de produção do site está concentrado em <font name='CourierNew'>src</font>. A estratégia principal é separar dados de conteúdo e componentes de interface. Isso torna a manutenção da grade curricular menos dependente do JSX e concentra o comportamento da agenda em um componente próprio.")]
    story += table("Quadro 13", "Mapa resumido dos arquivos ativos", ["Arquivo", "Função"], [
        ["src/main.jsx", "Monta a raiz React no elemento #root."],
        ["src/App.jsx", "Coordena tema, hash, títulos de página e estado compartilhado da agenda."],
        ["src/subjects.js", "Dados de disciplinas, docentes, descrições e tópicos por bimestre."],
        ["src/components/CalendarioSection.jsx", "Agenda Google: OAuth, consultas, criação, exclusão e visualização mensal."],
        ["src/components/Avisos.jsx", "Mostra compromissos de hoje."],
        ["src/components/Eventos.jsx", "Mostra os três próximos compromissos."],
        ["src/components/Turma.jsx", "Monta cartões e faixas animadas de integrantes."],
        ["src/components/GradeSection.jsx", "Lista links para as disciplinas."],
        ["src/components/SubjectPage.jsx", "Mostra conteúdo da matéria selecionada e navegação de continuidade."],
        ["src/components/Footer.jsx", "Rodapé e chamada de contato."],
        ["src/components/*.css e App.css", "Estilos, temas, layout e pontos de quebra."],
    ], [6.0 * cm, 9.8 * cm])
    story += [title("11.1 Convenções recomendadas", 2)]
    story += [bullet("Manter conteúdo curricular em subjects.js e não duplicar textos em vários componentes."), bullet("Tratar o retorno da API como dado externo: validar campos e oferecer estado vazio/erro legível."), bullet("Não acrescentar segredos ao repositório, aos arquivos Vite ou ao código cliente."), bullet("Atualizar esta documentação quando escopo OAuth, rotas, dependências ou estratégia de publicação mudarem."), bullet("Diferenciar explicitamente a aplicação Vite ativa da estrutura app/ legada para evitar configuração indevida.")]

    story += [title("12 EXECUÇÃO, PUBLICAÇÃO E CONFIGURAÇÃO")]
    story += [title("12.1 Desenvolvimento local", 2)]
    story += code("npm install\nCopy-Item .env.example .env.local\n# preencher VITE_GOOGLE_CLIENT_ID\nnpm run dev")
    story += [P("O Vite abre, normalmente, em <font name='CourierNew'>http://localhost:5173</font>. Essa origem precisa constar nas origens JavaScript autorizadas do cliente OAuth. O arquivo <font name='CourierNew'>.env.local</font> deve permanecer fora do versionamento quando contiver valores específicos de ambiente.")]
    story += [title("12.2 Verificação e publicação", 2)]
    story += code("npm run lint\nnpm run build\nnpm run preview\nnpm run deploy")
    story += [P("O script de publicação executa o build e envia apenas o Hosting do Firebase. A configuração indica <font name='CourierNew'>dist</font> como pasta pública, o site <font name='CourierNew'>hub-3ds-site</font> e uma regra de rewrite para <font name='CourierNew'>/index.html</font>, permitindo que a SPA seja carregada mesmo ao abrir uma rota por hash ou um caminho encaminhado pelo Hosting.")]
    story += [P("Depois da publicação, é necessário testar o domínio final em uma janela anônima, conferir a origem OAuth em produção e validar a conexão com uma conta permitida na tela de consentimento. Se a aplicação estiver em modo de teste no Google Cloud, apenas usuários de teste cadastrados conseguirão concluir o consentimento.")]


def add_quality_security_manual(story):
    story += [title("13 QUALIDADE E PLANO DE TESTES")]
    story += [P("A verificação deve combinar análise estática, build de produção e testes manuais de fluxos críticos. Como a agenda depende de uma conta Google e de uma origem autorizada, o teste de integração precisa ser executado em navegador real e em um ambiente configurado.")]
    story += [title("13.1 Registro de verificação desta edição", 2)]
    story += [P("Na revisão desta documentação, em 4 de dezembro de 2026, o comando <font name='CourierNew'>npm run build</font> foi concluído com sucesso pelo Vite. O comando <font name='CourierNew'>npm run lint</font> não foi aprovado: foram identificados 14 erros e 1 aviso. As ocorrências abrangem, entre outros pontos, arquivos legados da pasta <font name='CourierNew'>app</font>/<font name='CourierNew'>lib</font> e imports/variáveis não utilizados em componentes de <font name='CourierNew'>src</font>.")]
    story += [P("Esse diagnóstico não impede o build estático atual, mas deve ser tratado como pendência de qualidade antes de considerar a verificação automatizada aprovada. A correção do lint não faz parte desta atualização documental e deve ser realizada em uma alteração de código própria, com nova execução dos comandos.")]
    story += table("Quadro 14", "Roteiro de testes priorizado", ["Código", "Cenário", "Resultado esperado"], [
        ["CT01", "Alternar tema e recarregar", "A preferência persiste e a interface mantém contraste e navegação."],
        ["CT02", "Abrir uma disciplina por hash", "Página correta é exibida; título recebe foco e é possível voltar."],
        ["CT03", "Conectar com Client ID configurado", "Janela de conta/consentimento é aberta e o status confirma a conexão."],
        ["CT04", "Recusar consentimento", "Não são exibidos dados de agenda; mensagem orienta a nova tentativa."],
        ["CT05", "Consultar agenda conectada", "Mês, avisos de hoje e próximos eventos refletem os dados autorizados."],
        ["CT06", "Criar evento de dia inteiro", "Evento usa start.date e end.date no dia posterior; aparece na data correta."],
        ["CT07", "Criar evento com horário", "Início e fim são gravados com fuso; o horário aparece na interface."],
        ["CT08", "Preencher apenas um horário", "Formulário bloqueia envio e informa que início e fim devem ser preenchidos juntos."],
        ["CT09", "Excluir evento", "Após confirmação, evento some da grade e dos painéis atualizados."],
        ["CT10", "Token inválido/expirado", "Sessão é limpa e o usuário recebe pedido de reconexão."],
        ["CT11", "Tela pequena", "Navegação, calendário, cards e formulário permanecem acessíveis sem corte horizontal."],
    ], [1.5 * cm, 6.0 * cm, 8.3 * cm])
    story += [P("Como evolução, recomenda-se adicionar testes de componentes com Vitest e Testing Library, além de uma esteira de CI que execute lint, testes e build a cada alteração. Testes end-to-end de OAuth devem usar uma conta de teste e dados descartáveis, pois dependem de uma interação externa controlada pelo Google.")]

    story += [title("14 SEGURANÇA, PRIVACIDADE E LGPD")]
    story += [P("O sistema trata nomes informados no formulário, títulos, descrições, datas, horários, categorias e responsáveis dos eventos. Quando a agenda está conectada, esses dados pertencem ao calendário da conta Google; o HUB DS faz leitura e escrita via token temporário e não possui servidor próprio para armazená-los nesse fluxo.")]
    story += table("Quadro 15", "Controles e cuidados de segurança", ["Tema", "Situação atual", "Recomendação"], [
        ["Autorização", "OAuth 2.0 com consentimento explícito e escopo calendar.events.owned.", "Manter o princípio de menor privilégio e revisar escopos antes de ampliar funções."],
        ["Token", "Memória e sessionStorage até expiração, sem refresh token.", "Evitar scripts externos desnecessários e mitigar XSS."],
        ["Segredos", "Não há API key ou client secret na interface.", "Nunca inserir segredo OAuth em VITE_*, README público ou repositório."],
        ["Dados pessoais", "Campos de evento são preenchidos por usuários e gravados no Google Calendar.", "Evitar inserir dados sensíveis desnecessários em título/descrição/responsáveis."],
        ["Administração", "Não existe perfil administrativo interno.", "Para agenda única de turma, criar backend, papéis, auditoria e política de retenção."],
    ], [3.2 * cm, 6.2 * cm, 6.4 * cm])
    story += [P("O tratamento dos dados deve observar a Lei Geral de Proteção de Dados Pessoais (LGPD). O projeto deve informar de forma clara que a conexão é opcional, qual agenda será acessada, qual escopo será solicitado e como o usuário pode revogar o acesso nas configurações de sua Conta Google.")]

    story += [title("15 MANUAL DO USUÁRIO")]
    story += [title("15.1 Consultar a página", 2)]
    story += [bullet("Use o menu para navegar para Turma, Eventos, Calendário, Matérias ou Contato."), bullet("Use o controle de tema na navegação para alternar entre modo claro e escuro."), bullet("Na grade, selecione uma disciplina para abrir conteúdos, professor(a) e tópicos dos 3º e 4º bimestres.")]
    story += [title("15.2 Conectar e usar a agenda", 2)]
    story += [bullet("Acesse Calendário e selecione Conectar Google Calendar."), bullet("Escolha a conta desejada e leia a tela de consentimento antes de autorizar."), bullet("Navegue pelos meses usando os controles laterais; o mês conectado é carregado da agenda principal."), bullet("Para adicionar, abra o formulário, informe título, data e seu nome; preencha os dois horários ou deixe os dois vazios."), bullet("Para excluir, escolha a ação do evento, confira a confirmação e aguarde o status de conclusão."), bullet("Se aparecer pedido de reconexão, autorize novamente a conta. Isso é esperado quando o token expira ou é revogado.")]


def add_curriculum(story):
    story += [title("16 GRADE CURRICULAR DOCUMENTADA")]
    story += [P("A grade curricular contém sete disciplinas. Cada uma possui uma página derivada do mesmo objeto de dados, com uma descrição, o docente responsável e dois conjuntos de tópicos: o primeiro representa o 3º bimestre e o segundo, o 4º bimestre. A seguir, registra-se o conteúdo atual para manutenção e consulta.")]
    curriculum = [
        ("Programação Back-End", "Prof. Willians Ramos", [
            "Servidores web, APIs e segurança: CORS, autenticação e vulnerabilidades; Express e Django; microsserviços, mensageria, arquitetura serverless e monitoramento.",
            "Frameworks back-end e integração com serviços externos; consolidação de servidores web, APIs e práticas de segurança.",
        ]),
        ("Projeto Multidisciplinar", "Profa. Paula Cristina", [
            "Execução, acompanhamento e avaliação do MVP (parte 2); sustentabilidade, inovação, gestão de projetos, refinamento, melhorias e avaliação final.",
            "Execução e acompanhamento das etapas finais; avaliação, divulgação e apresentação do projeto.",
        ]),
        ("Programação Front-End", "Profa. Paula Cristina", [
            "Estilização e performance; animações, SASS/LESS, APIs externas, WebSockets, CI/CD, testes automatizados, CSS avançado, mobile-first e acessibilidade.",
            "Integração com serviços externos e esteiras de entrega; estilização, ferramentas de desenvolvimento e performance.",
        ]),
        ("Modelagem e Desenvolvimento de Banco de Dados", "Prof. Patrick Faustini", [
            "SGBDs relacionais; MER e normalização; SQL, chaves, índices, transações, views, agregações, junções, subconsultas, janelas, CTE, UNION, CASE, DDL/DML, backup, segurança e migração.",
            "Levantamento e dimensionamento de requisitos; desenvolvimento e manutenção de sistemas; modelagem e desenvolvimento de bancos de dados.",
        ]),
        ("Programação Mobile", "Prof. Willians", [
            "Componentes avançados, acessibilidade e usabilidade; dados e repositórios, serviços de terceiros, nuvem e UX.",
            "Requisitos de software e negócio; desenvolvimento back-end, front-end, full stack, documentação e programação mobile.",
        ]),
        ("Versionamento de Código e Sistemas de Mensageria", "Profa. Paula Cristina", [
            "Git, histórico, branching, Git Flow, Trunk Based, Pull Request, Code Review, tags, versionamento semântico; filas, tópicos, RabbitMQ, Amazon SQS e Kafka.",
            "Aprofundamento em RabbitMQ, Amazon SQS, Apache Kafka, arquitetura de mensageria, práticas avançadas, IA generativa e personalização de mídias.",
        ]),
        ("Inteligência Artificial", "Prof. Patrick Faustini", [
            "IA generativa, ChatGPT, evolução da IA, pipeline de ML, dataset, modelo, métricas, qualidade/rotulagem de dados e features.",
            "Ferramentas e APIs de IA, automação, linguagem natural, aprendizado de máquina, personalização de conteúdo, integração de sistemas e avaliação técnica.",
        ]),
    ]
    story += table("Quadro 16", "Conteúdos por disciplina e bimestre", ["Disciplina / docente", "3º bimestre", "4º bimestre"], [
        [f"<b>{name}</b><br/>{teacher}", term3, term4] for name, teacher, (term3, term4) in curriculum
    ], [4.0 * cm, 5.9 * cm, 5.9 * cm])

    story += [title("17 RISCOS, LIMITAÇÕES E EVOLUÇÕES")]
    story += table("Quadro 17", "Riscos e melhorias priorizadas", ["Tema", "Situação atual", "Próxima evolução sugerida"], [
        ["Expiração de sessão", "O token não é renovado silenciosamente e pede nova conexão quando expira.", "Mensagem contextual, revogação explícita e reconexão sob demanda."],
        ["Edição de eventos", "A versão atual cria, lista e exclui; não edita.", "Implementar PATCH/UPDATE com confirmação e regras de propriedade."],
        ["Agenda compartilhada", "Cada pessoa usa o primary da própria conta.", "Definir modelo de calendário da turma e backend/gestão de acesso, se necessário."],
        ["Recorrência e alertas", "Não há criação de séries nem notificações próprias.", "Avaliar recorrência, lembretes e PWA após validar necessidade pedagógica."],
        ["Qualidade", "Há scripts de lint e build; testes automatizados não estão descritos no fluxo atual.", "Adicionar Vitest, Testing Library e CI."],
        ["Acessibilidade", "Há semântica e feedbacks importantes.", "Fazer auditorias periódicas com teclado, leitor de tela e contraste."],
    ], [3.2 * cm, 6.0 * cm, 6.6 * cm])

    story += [title("18 CONCLUSÃO")]
    story += [P("O HUB DS atende à proposta de reunir a identidade, as informações e o percurso curricular da turma em uma única aplicação web. A integração com o Google Calendar eleva o calendário de um elemento local para uma agenda conectada, baseada em autorização explícita e dados da conta do próprio usuário. O projeto mantém uma arquitetura leve, adequada à publicação estática, ao mesmo tempo em que deixa claros os limites do modelo atual: não há administração coletiva de uma agenda, refresh token, edição ou backend de governança.")]
    story += [P("A documentação atualizada substitui descrições antigas da API de eventos e registra uma base técnica suficiente para configurar o OAuth, operar a agenda, testar o fluxo e planejar melhorias futuras. A continuidade do projeto deve preservar o escopo mínimo, a clareza com o usuário e a acessibilidade como critérios de decisão.")]


def add_references(story):
    story += [PageBreak(), P("REFERÊNCIAS", "AcademicTitle"), Spacer(1, 0.6 * cm)]
    refs = [
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 6023: informação e documentação: referências: elaboração. Rio de Janeiro: ABNT, 2018.",
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 10520: citações em documentos: apresentação. Rio de Janeiro: ABNT, 2023.",
        "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 14724: informação e documentação: trabalhos acadêmicos: apresentação. Rio de Janeiro: ABNT, 2024.",
        "BRASIL. Lei nº 13.709, de 14 de agosto de 2018. Lei Geral de Proteção de Dados Pessoais (LGPD). Brasília, DF: Presidência da República, 2018. Disponível em: <link href='https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm' color='#30134F'>https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm</link>. Acesso em: 4 dez. 2026.",
        "FIREBASE. Firebase Hosting documentation. [S. l.], [s. d.]. Disponível em: <link href='https://firebase.google.com/docs/hosting' color='#30134F'>https://firebase.google.com/docs/hosting</link>. Acesso em: 4 dez. 2026.",
        "GOOGLE. Choose Google Calendar API scopes. Google for Developers. Disponível em: <link href='https://developers.google.com/workspace/calendar/api/auth' color='#30134F'>https://developers.google.com/workspace/calendar/api/auth</link>. Acesso em: 4 dez. 2026.",
        "GOOGLE. Events: insert. Google Calendar API v3 Reference. Disponível em: <link href='https://developers.google.com/workspace/calendar/api/v3/reference/events/insert' color='#30134F'>https://developers.google.com/workspace/calendar/api/v3/reference/events/insert</link>. Acesso em: 4 dez. 2026.",
        "GOOGLE. Events: list. Google Calendar API v3 Reference. Disponível em: <link href='https://developers.google.com/workspace/calendar/api/v3/reference/events/list' color='#30134F'>https://developers.google.com/workspace/calendar/api/v3/reference/events/list</link>. Acesso em: 4 dez. 2026.",
        "GOOGLE. Use the token model. Google Identity Services for Web. Disponível em: <link href='https://developers.google.com/identity/oauth2/web/guides/use-token-model' color='#30134F'>https://developers.google.com/identity/oauth2/web/guides/use-token-model</link>. Acesso em: 4 dez. 2026.",
        "REACT. React documentation. [S. l.], [s. d.]. Disponível em: <link href='https://react.dev' color='#30134F'>https://react.dev</link>. Acesso em: 4 dez. 2026.",
        "VITE. Vite documentation. [S. l.], [s. d.]. Disponível em: <link href='https://vite.dev' color='#30134F'>https://vite.dev</link>. Acesso em: 4 dez. 2026.",
        "W3C. Web Content Accessibility Guidelines (WCAG) 2.2. [S. l.]: W3C, 2023. Disponível em: <link href='https://www.w3.org/TR/WCAG22/' color='#30134F'>https://www.w3.org/TR/WCAG22/</link>. Acesso em: 4 dez. 2026.",
    ]
    for ref in refs:
        story.append(P(ref, "Reference"))


def add_appendices(story):
    story += [PageBreak(), P("APÊNDICE A – ROTEIRO DE CONFIGURAÇÃO DA AGENDA", "AcademicTitle"), Spacer(1, 0.4 * cm)]
    story += [P("Este roteiro resume a implantação da integração em uma nova máquina ou domínio. Ele deve ser realizado por uma pessoa com acesso ao projeto Google Cloud e ao Firebase Hosting.")]
    steps = [
        ("1", "Abrir o projeto Google Cloud usado pelo domínio e ativar a Google Calendar API."),
        ("2", "Configurar a tela de consentimento e, enquanto o aplicativo estiver em teste, cadastrar os usuários de teste."),
        ("3", "Criar/editar o cliente OAuth de Aplicativo da Web e cadastrar as origens autorizadas."),
        ("4", "Gerar ou copiar o Client ID; não copiar client secret para o projeto Vite."),
        ("5", "Criar .env.local com VITE_GOOGLE_CLIENT_ID e iniciar npm run dev."),
        ("6", "Autorizar uma conta de teste, criar um evento descartável, verificar os painéis e excluir o evento."),
        ("7", "Executar lint e build; publicar no Firebase; repetir o teste no domínio de produção."),
        ("8", "Se houver erro de origem, conferir o protocolo, domínio e porta exatamente como aparecem no navegador."),
    ]
    story += table("Quadro A1", "Roteiro operacional do Google Calendar", ["Etapa", "Ação"], steps, [2.2 * cm, 13.6 * cm])
    story += [P("Origem não é URL de página completa. Para este projeto, a configuração esperada é <font name='CourierNew'>https://hub-3ds-site.web.app</font> em produção e <font name='CourierNew'>http://localhost:5173</font> em desenvolvimento. Mudanças de domínio, porta ou protocolo exigem atualizar essa lista no Google Cloud.")]

    story += [PageBreak(), P("APÊNDICE B – EXEMPLO DE CICLO DE DADOS", "AcademicTitle"), Spacer(1, 0.4 * cm)]
    story += [P("O exemplo abaixo ilustra o caminho de um compromisso criado no calendário. Os valores de categoria, criador e responsáveis são metadados privados do HUB DS dentro do recurso do Google; eles não substituem os campos padrão visualizados em outros clientes de calendário.")]
    story += code("Interface do HUB DS\n  título: Entrega do protótipo\n  data: 2026-12-10\n  início: 14:00\n  fim: 16:00\n  tipo: Trabalho\n\nRecurso enviado para o Google Calendar\n  summary: Entrega do protótipo\n  start: { dateTime: 2026-12-10T14:00:00, timeZone: America/Sao_Paulo }\n  end:   { dateTime: 2026-12-10T16:00:00, timeZone: America/Sao_Paulo }\n  extendedProperties.private.threeDsType: Trabalho")
    story += [P("Após a resposta da API, o item recebe o identificador retornado pelo Google. Esse id é conservado no estado da interface e usado no caminho DELETE caso o usuário confirme a exclusão. Os painéis de hoje e de próximos eventos são recarregados depois de uma criação ou exclusão bem-sucedida.")]

    story += [PageBreak(), P("APÊNDICE C – GLOSSÁRIO", "AcademicTitle"), Spacer(1, 0.4 * cm)]
    story += table("Quadro C1", "Termos técnicos", ["Termo", "Significado"], [
        ["SPA", "Aplicação de página única; o navegador mantém a página e altera o conteúdo sem recarregar toda a aplicação."],
        ["React", "Biblioteca de interface baseada em componentes e estado."],
        ["Vite", "Ferramenta de desenvolvimento e build para aplicações web."],
        ["Hash", "Parte da URL após #; usada pelo projeto para âncoras e páginas das disciplinas."],
        ["OAuth 2.0", "Protocolo de autorização que permite conceder acesso limitado sem compartilhar senha."],
        ["Access token", "Credencial temporária enviada no cabeçalho Bearer para acessar uma API."],
        ["Scope", "Permissão solicitada pelo aplicativo durante o consentimento OAuth."],
        ["Google Identity Services", "Biblioteca do Google usada para solicitar autorização e receber token no navegador."],
        ["Google Calendar API", "Serviço REST do Google para consultar e manipular calendários e eventos."],
        ["sessionStorage", "Armazenamento do navegador limitado à sessão da aba/origem, usado para o token temporário."],
        ["CORS", "Mecanismo de navegador que controla chamadas entre origens diferentes."],
        ["LGPD", "Lei brasileira que regula o tratamento de dados pessoais."],
    ], [4.7 * cm, 11.1 * cm])


def on_page(canvas, doc):
    """Cabeçalho/rodapé discretos: pré-textuais ficam limpos."""
    if doc.page >= TEXT_START_PAGE:
        canvas.saveState()
        canvas.setStrokeColor(LINE)
        canvas.setLineWidth(0.35)
        canvas.line(3 * cm, PAGE_H - 2.1 * cm, PAGE_W - 2 * cm, PAGE_H - 2.1 * cm)
        canvas.setFont("Arial", 8.5)
        canvas.setFillColor(MID_GREY)
        canvas.drawString(3 * cm, PAGE_H - 1.7 * cm, "HUB DS — Documentação técnica")
        canvas.drawRightString(PAGE_W - 2 * cm, 1.35 * cm, str(doc.page - TEXT_START_PAGE + 1))
        canvas.restoreState()


def build():
    doc = HubDoc(
        str(OUT), pagesize=A4,
        leftMargin=3 * cm, rightMargin=2 * cm, topMargin=3 * cm, bottomMargin=2 * cm,
        title="Documentação Técnica do HUB DS", author="Turma 3º DS",
        subject="Sistema web da turma 3º DS e integração Google Calendar",
    )
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
    doc.addPageTemplates([PageTemplate(id="All", frames=[frame], onPage=on_page)])
    story = []
    cover(story)
    preliminaries(story)
    add_intro(story)
    add_overview_and_requirements(story)
    add_modules(story)
    add_calendar(story)
    add_data_ux(story)
    add_implementation(story)
    add_quality_security_manual(story)
    add_curriculum(story)
    add_references(story)
    add_appendices(story)
    doc.multiBuild(story)
    print(f"PDF gerado: {OUT}")


if __name__ == "__main__":
    build()
