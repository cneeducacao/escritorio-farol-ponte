#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gerar_docx.py: transforma um texto em Markdown num documento do Word
no padrão visual do escritório.

Uso:
    python3 gerar_docx.py <entrada.md> [<saida.docx>] [--final] [--base <pasta>] [--pdf]

Sem --final, o documento sai como MINUTA: marca no cabeçalho e na capa, e
"MINUTA - " no nome do arquivo. Com --final, sai limpo, e o script se recusa
a gerar enquanto houver [PENDENTE: ...] no texto.

Cores, fontes e dados do escritório são lidos da base de conhecimento:
    fundacao/identidade-visual.md   (seções "Marca", "Cores" e "Tipografia")
    fundacao/escritorio.md          (seção "Dados para documentos")

Usa só a biblioteca padrão do Python. Não instala nada.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import zipfile
from xml.sax.saxutils import escape

# ----------------------------------------------------------------------------
# Medidas da página (A4), em twips: 1 cm = 567 twips
# ----------------------------------------------------------------------------
PAG_L, PAG_A = 11906, 16838
MARGEM_LADO = 1418                       # 2,5 cm
MARGEM_TOPO, MARGEM_BASE = 1800, 1500
LARGURA_TEXTO = PAG_L - 2 * MARGEM_LADO  # 9070
# A capa é um painel colorido dentro das margens da página. O documento tem
# uma seção só, porque nem todo programa respeita margens diferentes por seção.
ALTURA_CAPA = PAG_A - MARGEM_TOPO - MARGEM_BASE - 200
RECUO_CAPA = 700

PADRAO = {
    "nome": "Escritório",
    "assinatura": "",
    "primaria": "1F3A5F",
    "destaque": "B7791F",
    "texto": "2B2B2B",
    "fundo": "F2F2F2",
    "fonte_titulo": "Georgia",
    "fonte_texto": "Calibri",
    "tam_titulo": 15.0,
    "tam_texto": 11.0,
    "entrelinha": 1.4,
    "endereco": "",
    "telefone": "",
    "email": "",
    "site": "",
}

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def x(texto):
    """Escapa texto para XML."""
    return escape(texto, {'"': "&quot;"})


# ----------------------------------------------------------------------------
# Leitura da base
# ----------------------------------------------------------------------------
def achar_base(inicio, indicada=None):
    """Sobe as pastas a partir do arquivo de entrada até achar fundacao/."""
    if indicada:
        return os.path.abspath(indicada)
    for partida in (inicio, os.getcwd()):
        pasta = os.path.abspath(partida)
        while True:
            if os.path.isfile(os.path.join(pasta, "fundacao", "identidade-visual.md")):
                return pasta
            acima = os.path.dirname(pasta)
            if acima == pasta:
                break
            pasta = acima
    return None


def secao(texto, titulo):
    """Devolve o trecho entre '## <titulo>' e o próximo '## '."""
    m = re.search(r"^##\s+" + re.escape(titulo) + r"\b.*?$", texto, re.M | re.I)
    if not m:
        return ""
    resto = texto[m.end():]
    fim = re.search(r"^##\s+", resto, re.M)
    return resto[: fim.start()] if fim else resto


def linhas_de_tabela(trecho):
    """Linhas de uma tabela Markdown como listas de células, sem o separador."""
    saida = []
    for linha in trecho.splitlines():
        linha = linha.strip()
        if not linha.startswith("|"):
            continue
        celulas = [c.strip() for c in linha.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", c) for c in celulas if c) and any(celulas):
            continue
        saida.append(celulas)
    return saida


def limpa(valor):
    return re.sub(r"[`*\"“”]", "", valor).strip()


def ler_identidade(base):
    ident = dict(PADRAO)
    avisos = []
    if not base:
        avisos.append("base não encontrada: usando o padrão interno de cores e fontes")
        return ident, avisos

    caminho = os.path.join(base, "fundacao", "identidade-visual.md")
    if os.path.isfile(caminho):
        texto = open(caminho, encoding="utf-8").read()

        marca = secao(texto, "Marca")
        m = re.search(r"\*\*Nome:\*\*\s*(.+)", marca)
        if m:
            ident["nome"] = limpa(m.group(1)).rstrip(".")
        m = re.search(r"\*\*Assinatura:\*\*\s*(.+)", marca)
        if m:
            ident["assinatura"] = limpa(m.group(1))

        achadas = 0
        for celulas in linhas_de_tabela(secao(texto, "Cores")):
            linha = " | ".join(celulas)
            cod = re.search(r"#([0-9A-Fa-f]{6})\b", linha)
            if not cod:
                continue
            uso = celulas[0].lower()
            for chave, pista in (("primaria", "tulo"), ("destaque", "destaque"),
                                 ("fundo", "fundo"), ("texto", "texto")):
                if pista in uso:
                    ident[chave] = cod.group(1).upper()
                    achadas += 1
                    break
        if achadas < 4:
            avisos.append(f"identidade-visual.md: só {achadas} das 4 cores foram reconhecidas; o resto veio do padrão interno")

        tipo = secao(texto, "Tipografia")
        for celulas in linhas_de_tabela(tipo):
            if len(celulas) < 2:
                continue
            uso = celulas[0].lower()
            fonte = limpa(celulas[1])
            tam = None
            if len(celulas) > 2:
                mt = re.search(r"\d+(?:[.,]\d+)?", celulas[2])
                tam = float(mt.group(0).replace(",", ".")) if mt else None
            if "tulo" in uso and fonte and fonte.lower() != "fonte":
                ident["fonte_titulo"] = fonte
                if tam:
                    ident["tam_titulo"] = tam
            elif "texto" in uso and fonte:
                ident["fonte_texto"] = fonte
                if tam:
                    ident["tam_texto"] = tam
        m = re.search(r"[Ee]ntrelinha\D{0,12}(\d+[.,]\d+)", tipo)
        if m:
            ident["entrelinha"] = float(m.group(1).replace(",", "."))
    else:
        avisos.append("fundacao/identidade-visual.md não existe: usando o padrão interno")

    caminho = os.path.join(base, "fundacao", "escritorio.md")
    if os.path.isfile(caminho):
        texto = open(caminho, encoding="utf-8").read()
        for celulas in linhas_de_tabela(secao(texto, "Dados para documentos")):
            if len(celulas) < 2:
                continue
            campo = celulas[0].lower()
            for chave, pista in (("endereco", "endere"), ("telefone", "telefone"),
                                 ("email", "mail"), ("site", "site")):
                if pista in campo:
                    ident[chave] = limpa(celulas[1])
    else:
        avisos.append("fundacao/escritorio.md não existe: o rodapé sai só com o número da página")
    return ident, avisos


# ----------------------------------------------------------------------------
# Leitura do arquivo de entrada
# ----------------------------------------------------------------------------
def separar_cabecalho(texto):
    """Separa o cabeçalho (entre duas linhas ---) do corpo."""
    dados = {}
    m = re.match(r"\s*---\s*\n(.*?)\n---\s*\n", texto, re.S)
    if not m:
        return dados, texto
    for linha in m.group(1).splitlines():
        if ":" in linha and not linha.strip().startswith("#"):
            chave, valor = linha.split(":", 1)
            dados[chave.strip().lower()] = valor.strip().strip('"')
    return dados, texto[m.end():]


RE_TITULO = re.compile(r"^(#{1,4})\s+(.*)$")
RE_MARCADOR = re.compile(r"^(\s*)[-*+]\s+(.*)$")
RE_NUMERADO = re.compile(r"^(\s*)\d+[.)]\s+(.*)$")
RE_QUEBRA = re.compile(r"^\[quebra de p[aá]gina\]$", re.I)
RE_LOCAL = re.compile(r"^\[local e data\]$", re.I)
RE_ASSINA = re.compile(r"^\[assinatura:\s*(.+?)\]$", re.I)
RE_REGUA = re.compile(r"^(-{3,}|\*{3,}|_{3,})$")
RE_PENDENTE = re.compile(r"\[PENDENTE:[^\]]*\]")


def ler_blocos(corpo):
    """Transforma o Markdown numa lista de blocos."""
    blocos, paragrafo, i = [], [], 0
    linhas = corpo.splitlines()

    def fecha():
        if paragrafo:
            blocos.append(("p", "\n".join(paragrafo)))
            paragrafo.clear()

    while i < len(linhas):
        bruta = linhas[i]
        linha = bruta.strip()
        if not linha:
            fecha()
            i += 1
            continue
        if RE_QUEBRA.match(linha):
            fecha(); blocos.append(("quebra",)); i += 1; continue
        if RE_LOCAL.match(linha):
            fecha(); blocos.append(("local",)); i += 1; continue
        m = RE_ASSINA.match(linha)
        if m:
            fecha()
            partes = [p.strip() for p in m.group(1).split("|")]
            blocos.append(("assinatura", partes[0], partes[1] if len(partes) > 1 else ""))
            i += 1
            continue
        if RE_REGUA.match(linha):
            fecha(); i += 1; continue
        m = RE_TITULO.match(linha)
        if m:
            fecha(); blocos.append(("h", len(m.group(1)), m.group(2).strip())); i += 1; continue
        if linha.startswith("|"):
            fecha()
            trecho = []
            while i < len(linhas) and linhas[i].strip().startswith("|"):
                trecho.append(linhas[i])
                i += 1
            alinh = []
            for l in trecho:
                cels = [c.strip() for c in l.strip().strip("|").split("|")]
                if cels and all(re.fullmatch(r":?-{2,}:?", c) for c in cels):
                    alinh = ["right" if c.endswith(":") and not c.startswith(":") else
                             "center" if c.endswith(":") and c.startswith(":") else "left"
                             for c in cels]
                    break
            blocos.append(("tabela", linhas_de_tabela("\n".join(trecho)), alinh))
            continue
        if linha.startswith(">"):
            fecha()
            blocos.append(("quadro", linha.lstrip(">").strip()))
            i += 1
            continue
        m = RE_MARCADOR.match(bruta)
        if m:
            fecha()
            nivel = 1 if len(m.group(1).replace("\t", "  ")) >= 2 else 0
            blocos.append(("marcador", nivel, m.group(2).strip()))
            i += 1
            continue
        m = RE_NUMERADO.match(bruta)
        if m:
            fecha()
            blocos.append(("numerado", m.group(2).strip()))
            i += 1
            continue
        paragrafo.append(linha)
        i += 1
    fecha()
    return blocos


# ----------------------------------------------------------------------------
# Montagem do XML
# ----------------------------------------------------------------------------
def rpr(b=False, i=False, cor=None, tam=None, fonte=None, caps=False, esp=None):
    """Formatação de um trecho. A ordem dos elementos segue o esquema do Word."""
    partes = []
    if fonte:
        f = x(fonte)
        partes.append(f'<w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:eastAsia="{f}" w:cs="{f}"/>')
    if b:
        partes.append("<w:b/><w:bCs/>")
    if i:
        partes.append("<w:i/><w:iCs/>")
    if caps:
        partes.append("<w:caps/>")
    if cor:
        partes.append(f'<w:color w:val="{cor}"/>')
    if esp:
        partes.append(f'<w:spacing w:val="{esp}"/>')
    if tam:
        meio = int(round(tam * 2))
        partes.append(f'<w:sz w:val="{meio}"/><w:szCs w:val="{meio}"/>')
    return "<w:rPr>" + "".join(partes) + "</w:rPr>" if partes else ""


def trecho(texto, **fmt):
    if texto == "":
        return ""
    return f'<w:r>{rpr(**fmt)}<w:t xml:space="preserve">{x(texto)}</w:t></w:r>'


RE_INLINE = re.compile(
    r"(\*\*.+?\*\*"
    r"|\[PENDENTE:[^\]]*\]"
    r"|\*(?=\S)[^*\n]+?(?<=\S)\*"
    r"|`[^`\n]+`"
    r"|\[[^\]\n]+\]\([^)\n]+\))"
)


class Montador:
    def __init__(self, ident, minuta):
        self.i = ident
        self.minuta = minuta
        self.listas_numeradas = 0

    # --- texto com negrito, itálico e pendências ---------------------------
    def inline(self, texto, **fmt):
        saida = []
        linhas = texto.split("\n")
        for n, linha in enumerate(linhas):
            if n:
                saida.append("<w:r><w:br/></w:r>")
            for parte in RE_INLINE.split(linha):
                if not parte:
                    continue
                if parte.startswith("**") and parte.endswith("**") and len(parte) > 4:
                    saida.append(self.inline(parte[2:-2], **dict(fmt, b=True)))
                elif parte.startswith("[PENDENTE:"):
                    saida.append(trecho(parte, **dict(fmt, b=True, cor=self.i["destaque"])))
                elif parte.startswith("*") and parte.endswith("*") and len(parte) > 2:
                    saida.append(self.inline(parte[1:-1], **dict(fmt, i=True)))
                elif parte.startswith("`") and parte.endswith("`") and len(parte) > 2:
                    saida.append(trecho(parte[1:-1], **fmt))
                elif parte.startswith("[") and "](" in parte and parte.endswith(")"):
                    saida.append(trecho(parte[1: parte.index("](")], **fmt))
                else:
                    saida.append(trecho(parte, **fmt))
        return "".join(saida)

    # --- parágrafo ---------------------------------------------------------
    def p(self, conteudo, estilo=None, jc=None, antes=None, depois=None, linha=None,
          regra="auto", lista=None, borda="", fundo=None, tabs="", recuo="",
          junto=False, inteiro=False, quebra=False, secao=""):
        pp = []
        if estilo:
            pp.append(f'<w:pStyle w:val="{estilo}"/>')
        if junto:
            pp.append("<w:keepNext/>")
        if inteiro:
            pp.append("<w:keepLines/>")
        if quebra:
            pp.append("<w:pageBreakBefore/>")
        if lista:
            pp.append(f'<w:numPr><w:ilvl w:val="{lista[1]}"/><w:numId w:val="{lista[0]}"/></w:numPr>')
        if borda:
            pp.append(f"<w:pBdr>{borda}</w:pBdr>")
        if fundo:
            pp.append(f'<w:shd w:val="clear" w:color="auto" w:fill="{fundo}"/>')
        if tabs:
            pp.append(f"<w:tabs>{tabs}</w:tabs>")
        if antes is not None or depois is not None or linha is not None:
            a = "" if antes is None else f' w:before="{antes}"'
            d = "" if depois is None else f' w:after="{depois}"'
            l = "" if linha is None else f' w:line="{linha}" w:lineRule="{regra}"'
            pp.append(f"<w:spacing{a}{d}{l}/>")
        if recuo:
            pp.append(f"<w:ind {recuo}/>")
        if jc:
            pp.append(f'<w:jc w:val="{jc}"/>')
        if secao:
            pp.append(secao)
        ppr = "<w:pPr>" + "".join(pp) + "</w:pPr>" if pp else ""
        return f"<w:p>{ppr}{conteudo}</w:p>"

    # --- capa ----------------------------------------------------------------
    def capa(self, dados):
        i = self.i
        branco, claro = "FFFFFF", i["fundo"]
        ft, fx = i["fonte_titulo"], i["fonte_texto"]
        dentro = f'w:left="{RECUO_CAPA}" w:right="{RECUO_CAPA}"'
        p = []
        # espaço no alto: um parágrafo vazio de altura fixa, que todo programa respeita
        p.append(self.p("", antes=0, depois=0, linha=1100, regra="exact"))
        p.append(self.p(
            trecho(i["nome"].upper(), fonte=ft, cor=branco, tam=12, esp=40),
            antes=0, depois=60, linha=276,
            borda=f'<w:top w:val="single" w:sz="6" w:space="8" w:color="{branco}"/>',
            recuo=f'w:left="{RECUO_CAPA}" w:right="{max(LARGURA_TEXTO - RECUO_CAPA - 5400, RECUO_CAPA)}"'))
        if i["assinatura"]:
            p.append(self.p(trecho(i["assinatura"], i=True, cor=claro, tam=10, fonte=fx),
                            antes=0, depois=0, linha=276, recuo=dentro))
        if self.minuta:
            p.append(self.p(
                trecho("MINUTA PARA APROVAÇÃO INTERNA. NÃO ENVIAR.", b=True,
                       cor=i["destaque"], tam=10, fonte=fx, esp=20),
                antes=600, depois=0, linha=276, recuo=dentro))
        p.append(self.p(
            trecho(dados.get("documento", "Documento").upper(), fonte=fx,
                   cor=claro if self.minuta else i["destaque"], tam=10, esp=40, b=True),
            antes=2400 if self.minuta else 3200, depois=160, linha=276, recuo=dentro))
        titulo = dados["titulo"]
        p.append(self.p(trecho(titulo, fonte=ft, cor=branco, tam=21 if len(titulo) > 70 else 25),
                        antes=0, depois=0, linha=264, jc="left", recuo=dentro))
        p.append(self.p(trecho("PREPARADO PARA", fonte=fx, cor=claro, tam=8.5, esp=40),
                        antes=1200, depois=60, linha=276, recuo=dentro))
        p.append(self.p(trecho(dados["cliente"], fonte=fx, cor=branco, tam=14, b=True),
                        antes=0, depois=60, linha=276, recuo=dentro))
        p.append(self.p(trecho(dados["data"], fonte=fx, cor=claro, tam=11),
                        antes=0, depois=0, linha=276, recuo=dentro))
        return (
            "<w:tbl><w:tblPr>"
            f'<w:tblW w:w="{LARGURA_TEXTO}" w:type="dxa"/>'
            '<w:tblLayout w:type="fixed"/>'
            '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="0" w:type="dxa"/>'
            '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar>'
            f'</w:tblPr><w:tblGrid><w:gridCol w:w="{LARGURA_TEXTO}"/></w:tblGrid>'
            f'<w:tr><w:trPr><w:trHeight w:val="{ALTURA_CAPA}" w:hRule="exact"/></w:trPr>'
            f'<w:tc><w:tcPr><w:tcW w:w="{LARGURA_TEXTO}" w:type="dxa"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{i["primaria"]}"/></w:tcPr>'
            + "".join(p) + "</w:tc></w:tr></w:tbl>"
        )

    # --- tabela ---------------------------------------------------------------
    def tabela(self, linhas, alinh):
        i = self.i
        ncol = max(len(l) for l in linhas)
        linhas = [l + [""] * (ncol - len(l)) for l in linhas]
        # largura: a coluna curta recebe o que precisa para caber numa linha;
        # as longas dividem o que sobra
        precisa = []
        for c in range(ncol):
            maior = max(len(re.sub(r"[*`]", "", l[c])) for l in linhas)
            precisa.append(max(maior, 6) * 125 + 340)
        larguras = [0] * ncol
        livres, sobra = list(range(ncol)), LARGURA_TEXTO
        while livres:
            cota = sobra / len(livres)
            cabem = [c for c in livres if precisa[c] <= cota]
            if not cabem:
                total = sum(precisa[c] for c in livres)
                for c in livres:
                    larguras[c] = int(sobra * precisa[c] / total)
                break
            for c in cabem:
                larguras[c] = precisa[c]
                sobra -= precisa[c]
                livres.remove(c)
        resto = LARGURA_TEXTO - sum(larguras)
        if resto > 0:
            alvo = [c for c in range(ncol) if larguras[c] < precisa[c]] or [ncol - 1]
            for c in alvo:
                larguras[c] += resto // len(alvo)
        larguras[-1] += LARGURA_TEXTO - sum(larguras)

        saida = [
            "<w:tbl><w:tblPr>",
            f'<w:tblW w:w="{LARGURA_TEXTO}" w:type="dxa"/>',
            '<w:tblBorders><w:insideH w:val="single" w:sz="8" w:space="0" w:color="FFFFFF"/></w:tblBorders>',
            '<w:tblLayout w:type="fixed"/>',
            '<w:tblCellMar><w:top w:w="90" w:type="dxa"/><w:left w:w="150" w:type="dxa"/>'
            '<w:bottom w:w="90" w:type="dxa"/><w:right w:w="150" w:type="dxa"/></w:tblCellMar>',
            "</w:tblPr><w:tblGrid>",
            "".join(f'<w:gridCol w:w="{w}"/>' for w in larguras),
            "</w:tblGrid>",
        ]
        for n, linha in enumerate(linhas):
            topo = n == 0
            saida.append("<w:tr><w:trPr><w:cantSplit/>" + ("<w:tblHeader/>" if topo else "") + "</w:trPr>")
            for c, celula in enumerate(linha):
                jc = alinh[c] if c < len(alinh) and alinh[c] != "left" else None
                if topo:
                    conteudo = self.inline(re.sub(r"\*\*", "", celula), b=True, cor="FFFFFF")
                    fundo = i["primaria"]
                else:
                    conteudo = self.inline(celula)
                    fundo = i["fundo"]
                saida.append(
                    f'<w:tc><w:tcPr><w:tcW w:w="{larguras[c]}" w:type="dxa"/>'
                    f'<w:shd w:val="clear" w:color="auto" w:fill="{fundo}"/></w:tcPr>'
                    + self.p(conteudo, estilo="Tabela", jc=jc) + "</w:tc>")
            saida.append("</w:tr>")
        saida.append("</w:tbl>")
        saida.append(self.p("", antes=0, depois=0, linha=160, regra="exact"))
        return "".join(saida)

    # --- corpo ----------------------------------------------------------------
    def corpo(self, blocos):
        i = self.i
        saida, quebra, anterior = [], True, None   # o corpo começa na página seguinte à capa
        num_atual = None
        for bloco in blocos:
            tipo = bloco[0]
            if tipo != "numerado":
                num_atual = None
            if tipo == "quebra":
                quebra = True
                continue
            q, quebra = quebra, False
            if tipo == "h":
                nivel, texto = bloco[1], bloco[2]
                estilo = {1: "Title", 2: "Heading1", 3: "Heading2"}.get(nivel, "Heading3")
                saida.append(self.p(self.inline(re.sub(r"\*\*", "", texto)), estilo=estilo, quebra=q))
            elif tipo == "p":
                texto = bloco[1]
                jc = "left" if "\n" in texto or len(texto) < 90 else None
                saida.append(self.p(self.inline(texto), estilo="Corpo", jc=jc, quebra=q))
            elif tipo == "marcador":
                saida.append(self.p(self.inline(bloco[2]), estilo="Lista", lista=(1, bloco[1]), quebra=q))
            elif tipo == "numerado":
                if num_atual is None:
                    self.listas_numeradas += 1
                    num_atual = 1 + self.listas_numeradas
                saida.append(self.p(self.inline(bloco[1]), estilo="Lista", lista=(num_atual, 0), quebra=q))
            elif tipo == "quadro":
                saida.append(self.p(
                    self.inline(bloco[1]), estilo="Corpo", jc="left", fundo=i["fundo"], quebra=q,
                    borda=f'<w:left w:val="single" w:sz="18" w:space="8" w:color="{i["primaria"]}"/>',
                    antes=0 if anterior == "quadro" else 120, depois=0,
                    recuo='w:left="240" w:right="240"'))
            elif tipo == "tabela":
                if q:
                    saida.append(self.p("", antes=0, depois=0, linha=20, regra="exact", quebra=True))
                saida.append(self.tabela(bloco[1], bloco[2]))
            elif tipo == "local":
                saida.append(self.p(trecho("Local e data: ") + trecho("_" * 44),
                                    estilo="Corpo", jc="left", antes=360, depois=240, quebra=q))
            elif tipo == "assinatura":
                # a linha é a borda de baixo de um parágrafo vazio de altura fixa:
                # dá o espaço para assinar e não encosta no nome
                saida.append(self.p(
                    "", antes=0, depois=0, linha=760, regra="exact", junto=True, quebra=q,
                    borda=f'<w:bottom w:val="single" w:sz="6" w:space="1" w:color="{i["texto"]}"/>',
                    recuo=f'w:right="{LARGURA_TEXTO - 4600}"'))
                conteudo = self.inline(bloco[1], b=True)
                if bloco[2]:
                    conteudo += "<w:r><w:br/></w:r>" + self.inline(bloco[2], tam=i["tam_texto"] - 1)
                saida.append(self.p(conteudo, estilo="Corpo", jc="left", antes=120, depois=200,
                                    linha=276, inteiro=True))
            anterior = tipo
        return "".join(saida)

    # --- documento inteiro ------------------------------------------------------
    def documento(self, dados, blocos):
        fim = (
            "<w:sectPr>"
            '<w:headerReference w:type="default" r:id="rId4"/>'
            '<w:footerReference w:type="default" r:id="rId5"/>'
            '<w:headerReference w:type="first" r:id="rId6"/>'
            '<w:footerReference w:type="first" r:id="rId7"/>'
            f'<w:pgSz w:w="{PAG_L}" w:h="{PAG_A}"/>'
            f'<w:pgMar w:top="{MARGEM_TOPO}" w:right="{MARGEM_LADO}" w:bottom="{MARGEM_BASE}" '
            f'w:left="{MARGEM_LADO}" w:header="760" w:footer="620" w:gutter="0"/>'
            "<w:titlePg/></w:sectPr>"
        )
        return (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>'
            + self.capa(dados) + self.corpo(blocos) + fim + "</w:body></w:document>"
        )

    def cabecalho(self, dados):
        i = self.i
        linha = self.p(
            trecho(i["nome"].upper(), fonte=i["fonte_titulo"], cor=i["primaria"], tam=8, esp=30)
            + "<w:r><w:tab/></w:r>"
            + trecho(dados["cliente"], cor=i["texto"], tam=8),
            tabs=f'<w:tab w:val="right" w:pos="{LARGURA_TEXTO}"/>',
            borda=f'<w:bottom w:val="single" w:sz="6" w:space="6" w:color="{i["destaque"]}"/>',
            antes=0, depois=0, linha=240)
        marca = ""
        if self.minuta:
            marca = self.p(
                trecho("MINUTA PARA APROVAÇÃO INTERNA. NÃO ENVIAR.", b=True, cor=i["destaque"], tam=8, esp=20),
                jc="center", antes=100, depois=0, linha=240)
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:hdr xmlns:w="{W_NS}" xmlns:r="{R_NS}">{linha}{marca}</w:hdr>')

    @staticmethod
    def vazio(tipo):
        """Cabeçalho ou rodapé em branco, para a página da capa."""
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:{tipo} xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:p/></w:{tipo}>')

    def rodape(self):
        i = self.i
        cinza = "6B6B6B"
        contato = "  ·  ".join(v for v in (i["endereco"], i["telefone"], i["site"] or i["email"]) if v)
        pagina = (trecho("Página ", cor=cinza, tam=8)
                  + '<w:fldSimple w:instr=" PAGE ">' + trecho("1", cor=cinza, tam=8) + "</w:fldSimple>")
        linha = self.p(
            trecho(contato, cor=cinza, tam=8) + "<w:r><w:tab/></w:r>" + pagina,
            tabs=f'<w:tab w:val="right" w:pos="{LARGURA_TEXTO}"/>',
            antes=0, depois=0, linha=240)
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:ftr xmlns:w="{W_NS}" xmlns:r="{R_NS}">{linha}</w:ftr>')


def estilos(i):
    ft, fx = x(i["fonte_titulo"]), x(i["fonte_texto"])
    tx = int(round(i["tam_texto"] * 2))
    t1 = int(round(i["tam_titulo"] * 2))
    t2 = int(round((i["tam_titulo"] - 2.5) * 2))
    linha = int(round(240 * i["entrelinha"]))

    def fonte(f):
        return f'<w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:eastAsia="{f}" w:cs="{f}"/>'

    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        f'<w:styles xmlns:w="{W_NS}">'
        "<w:docDefaults><w:rPrDefault><w:rPr>"
        f'{fonte(fx)}<w:color w:val="{i["texto"]}"/><w:sz w:val="{tx}"/><w:szCs w:val="{tx}"/>'
        '<w:lang w:val="pt-BR" w:eastAsia="pt-BR" w:bidi="ar-SA"/>'
        "</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>"
        f'<w:spacing w:after="150" w:line="{linha}" w:lineRule="auto"/>'
        "</w:pPr></w:pPrDefault></w:docDefaults>"

        '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'

        '<w:style w:type="paragraph" w:styleId="Corpo"><w:name w:val="Corpo"/><w:basedOn w:val="Normal"/>'
        '<w:qFormat/><w:pPr><w:jc w:val="both"/></w:pPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Corpo"/><w:qFormat/><w:pPr><w:keepNext/><w:spacing w:before="0" w:after="240" w:line="276" w:lineRule="auto"/></w:pPr>'
        f'<w:rPr>{fonte(ft)}<w:color w:val="{i["primaria"]}"/><w:sz w:val="{t1 + 10}"/><w:szCs w:val="{t1 + 10}"/></w:rPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Corpo"/><w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/>'
        f'<w:pBdr><w:left w:val="single" w:sz="24" w:space="10" w:color="{i["destaque"]}"/></w:pBdr>'
        '<w:spacing w:before="440" w:after="190" w:line="276" w:lineRule="auto"/><w:ind w:left="240"/>'
        '<w:outlineLvl w:val="0"/></w:pPr>'
        f'<w:rPr>{fonte(ft)}<w:color w:val="{i["primaria"]}"/><w:sz w:val="{t1}"/><w:szCs w:val="{t1}"/></w:rPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Corpo"/><w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/>'
        '<w:spacing w:before="300" w:after="120" w:line="276" w:lineRule="auto"/><w:outlineLvl w:val="1"/></w:pPr>'
        f'<w:rPr>{fonte(ft)}<w:color w:val="{i["primaria"]}"/><w:sz w:val="{t2}"/><w:szCs w:val="{t2}"/></w:rPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/>'
        '<w:next w:val="Corpo"/><w:uiPriority w:val="9"/><w:qFormat/><w:pPr><w:keepNext/><w:keepLines/>'
        '<w:spacing w:before="220" w:after="80" w:line="276" w:lineRule="auto"/><w:outlineLvl w:val="2"/></w:pPr>'
        f'<w:rPr><w:b/><w:bCs/><w:color w:val="{i["primaria"]}"/></w:rPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Lista"><w:name w:val="Lista"/><w:basedOn w:val="Normal"/>'
        '<w:qFormat/><w:pPr><w:spacing w:after="90"/></w:pPr></w:style>'

        '<w:style w:type="paragraph" w:styleId="Tabela"><w:name w:val="Tabela"/><w:basedOn w:val="Normal"/>'
        '<w:qFormat/><w:pPr><w:spacing w:before="0" w:after="0" w:line="276" w:lineRule="auto"/></w:pPr>'
        f'<w:rPr><w:sz w:val="{tx - 1}"/><w:szCs w:val="{tx - 1}"/></w:rPr></w:style>'
        "</w:styles>"
    )


def numeracao(i, listas_numeradas):
    fx = x(i["fonte_texto"])
    partes = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
        f'<w:numbering xmlns:w="{W_NS}">',
        '<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>',
        '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="•"/><w:lvlJc w:val="left"/>'
        f'<w:pPr><w:ind w:left="568" w:hanging="284"/></w:pPr><w:rPr><w:rFonts w:ascii="{fx}" w:hAnsi="{fx}" w:cs="{fx}"/>'
        f'<w:color w:val="{i["primaria"]}"/></w:rPr></w:lvl>',
        '<w:lvl w:ilvl="1"><w:start w:val="1"/><w:numFmt w:val="bullet"/><w:lvlText w:val="–"/><w:lvlJc w:val="left"/>'
        f'<w:pPr><w:ind w:left="1000" w:hanging="284"/></w:pPr><w:rPr><w:rFonts w:ascii="{fx}" w:hAnsi="{fx}" w:cs="{fx}"/></w:rPr></w:lvl>',
        "</w:abstractNum>",
        '<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="hybridMultilevel"/>',
        '<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="decimal"/><w:lvlText w:val="%1."/><w:lvlJc w:val="left"/>'
        f'<w:pPr><w:ind w:left="568" w:hanging="340"/></w:pPr><w:rPr><w:b/><w:color w:val="{i["primaria"]}"/></w:rPr></w:lvl>',
        "</w:abstractNum>",
        '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>',
    ]
    for n in range(listas_numeradas):
        partes.append(
            f'<w:num w:numId="{n + 2}"><w:abstractNumId w:val="1"/>'
            '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    partes.append("</w:numbering>")
    return "".join(partes)


TIPOS = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
    '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
    '<Default Extension="xml" ContentType="application/xml"/>'
    '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
    '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
    '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
    '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
    '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
    '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
    '<Override PartName="/word/header2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
    '<Override PartName="/word/footer2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
    '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
    "</Types>"
)

RELS_RAIZ = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
    "</Relationships>"
)

RELS_DOC = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
    '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
    '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
    '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>'
    '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
    '<Relationship Id="rId6" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header2.xml"/>'
    '<Relationship Id="rId7" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer2.xml"/>'
    "</Relationships>"
)

AJUSTES = (
    '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
    f'<w:settings xmlns:w="{W_NS}"><w:zoom w:percent="100"/><w:defaultTabStop w:val="708"/>'
    "<w:compat><w:doNotExpandShiftReturn/>"
    '<w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/>'
    '</w:compat><w:themeFontLang w:val="pt-BR"/></w:settings>'
)


def propriedades(titulo, autor):
    return (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f"<dc:title>{x(titulo)}</dc:title><dc:creator>{x(autor)}</dc:creator>"
        "</cp:coreProperties>"
    )


def gravar(caminho, partes):
    with zipfile.ZipFile(caminho, "w", zipfile.ZIP_DEFLATED) as z:
        for nome, conteudo in partes:
            info = zipfile.ZipInfo(nome, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, conteudo.encode("utf-8"))


def gerar_pdf(docx):
    programa = shutil.which("soffice") or shutil.which("libreoffice")
    if not programa and os.path.isfile("/Applications/LibreOffice.app/Contents/MacOS/soffice"):
        programa = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    if not programa:
        return None
    pasta = os.path.dirname(os.path.abspath(docx))
    try:
        subprocess.run([programa, "--headless", "--convert-to", "pdf", "--outdir", pasta, docx],
                       check=True, capture_output=True, timeout=180)
    except Exception:
        return None
    pdf = os.path.splitext(docx)[0] + ".pdf"
    return pdf if os.path.isfile(pdf) else None


def main():
    ap = argparse.ArgumentParser(description="Gera um documento do Word no padrão visual do escritório.")
    ap.add_argument("entrada", help="arquivo de texto (Markdown) com o cabeçalho de capa")
    ap.add_argument("saida", nargs="?", help="arquivo .docx a gerar (padrão: mesmo nome da entrada)")
    ap.add_argument("--final", action="store_true", help="versão final, sem a marca de minuta")
    ap.add_argument("--base", help="pasta da base de conhecimento (padrão: procura acima da entrada)")
    ap.add_argument("--pdf", action="store_true", help="tenta gerar também o PDF, se houver LibreOffice")
    a = ap.parse_args()

    if not os.path.isfile(a.entrada):
        sys.exit(f"ERRO: não achei o arquivo {a.entrada}")
    texto = open(a.entrada, encoding="utf-8").read()
    dados, corpo = separar_cabecalho(texto)
    faltam = [c for c in ("titulo", "cliente", "data") if not dados.get(c)]
    if faltam:
        sys.exit("ERRO: faltam no cabeçalho do arquivo os campos: " + ", ".join(faltam)
                 + ". O arquivo deve começar com um bloco entre duas linhas '---' "
                 "contendo documento, titulo, cliente e data.")

    pendentes = RE_PENDENTE.findall(corpo) + RE_PENDENTE.findall(" ".join(dados.values()))
    if a.final and pendentes:
        print("RECUSADO: a versão final não pode ter pendências. Resolva e gere de novo:")
        for item in pendentes:
            print("  -", item)
        sys.exit(2)

    base = achar_base(os.path.dirname(os.path.abspath(a.entrada)), a.base)
    ident, avisos = ler_identidade(base)

    saida = a.saida or os.path.splitext(a.entrada)[0] + ".docx"
    if not saida.lower().endswith(".docx"):
        saida += ".docx"
    pasta, nome = os.path.split(os.path.abspath(saida))
    if not a.final and not nome.upper().startswith("MINUTA"):
        nome = "MINUTA - " + nome
    saida = os.path.join(pasta, nome)
    os.makedirs(pasta, exist_ok=True)

    blocos = ler_blocos(corpo)
    m = Montador(ident, minuta=not a.final)
    documento = m.documento(dados, blocos)
    gravar(saida, [
        ("[Content_Types].xml", TIPOS),
        ("_rels/.rels", RELS_RAIZ),
        ("docProps/core.xml", propriedades(dados["titulo"], ident["nome"])),
        ("word/document.xml", documento),
        ("word/_rels/document.xml.rels", RELS_DOC),
        ("word/styles.xml", estilos(ident)),
        ("word/numbering.xml", numeracao(ident, m.listas_numeradas)),
        ("word/settings.xml", AJUSTES),
        ("word/header1.xml", m.cabecalho(dados)),
        ("word/footer1.xml", m.rodape()),
        ("word/header2.xml", m.vazio("hdr")),
        ("word/footer2.xml", m.vazio("ftr")),
    ])

    conta = {}
    for b in blocos:
        conta[b[0]] = conta.get(b[0], 0) + 1
    print("Gerado:", saida)
    print("Versão:", "FINAL" if a.final else "MINUTA (para aprovação interna)")
    print("Identidade lida de:", os.path.join(base, "fundacao") if base else "padrão interno")
    print(f"  escritório: {ident['nome']} | cores: #{ident['primaria']} #{ident['destaque']} "
          f"#{ident['texto']} #{ident['fundo']} | fontes: {ident['fonte_titulo']} / {ident['fonte_texto']} {ident['tam_texto']:g}")
    print("Conteúdo: {} seções, {} parágrafos, {} itens de lista, {} tabelas, {} campos de assinatura".format(
        sum(1 for b in blocos if b[0] == "h" and b[1] == 2), conta.get("p", 0),
        conta.get("marcador", 0) + conta.get("numerado", 0), conta.get("tabela", 0), conta.get("assinatura", 0)))
    for aviso in avisos:
        print("AVISO:", aviso)
    if pendentes:
        print(f"PENDÊNCIAS ({len(pendentes)}), destacadas no documento:")
        for item in pendentes:
            print("  -", item)
    else:
        print("Pendências: nenhuma")
    if a.pdf:
        pdf = gerar_pdf(saida)
        print("PDF:", pdf if pdf else "não gerado (LibreOffice não encontrado). "
              "Abra o documento no Word e use Arquivo > Salvar como > PDF.")


if __name__ == "__main__":
    main()
