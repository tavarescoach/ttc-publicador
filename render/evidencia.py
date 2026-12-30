"""Revisão da Linha Editorial v4 (diretrizes/evidencia.md; decidida pelo Luan em 25/12/2026).

Duas partes, usadas por render/revisar.py:
- revisar_evidencia: carrossel do ciclo no Formato Evidência (ficha `pauta_evidencia`, estudos com DOI ou PMID
  conferidos na PubMed ou na Crossref, capa com o Luan, sem famoso).
- revisar_instagram: regras de legenda do Instagram para todo post de feed a partir de INICIO_V4
  (um pedido principal + uma pergunta de conversa, sem isca, `palavra_chave` nos primeiros 125 caracteres).

Também roda sozinho: python render/evidencia.py render/pedidos/<id>.json
Sem rede (ou com REVISAR_SEM_REDE=1), a conferência dos estudos vira aviso e o resto da revisão continua.
"""
import json
import os
import re
import sys
import unicodedata
import urllib.parse
import urllib.request

INICIO_V4 = "2026-12-28"  # primeiro ciclo da Linha Editorial v4
MIDIA = "supabase.co/storage/v1/object/public/midia/"
OBJETIVOS = {"BAR", "PLA", "CAR", "DOR", "AGD", "EXA", "ENE", "LON"}
PERSONAS = {"rafael", "thiago", "feminina"}
PEDIDOS = {"salvar", "enviar", "comentar", "metodo"}
# Princípios do conteúdo (25/12/2026): um pedido principal + uma pergunta de conversa.
# Comentar não conta como segundo pedido; dois pedidos principais continuam barrados.
PEDIDOS_PRINCIPAIS = {"salvar", "enviar", "metodo"}
ISCA = r"\bcomenta (?:sim|eu|eu quero|ai|aí)\b|\bmarca (?:um|uma|aquele|aquela|quem|algu[eé]m|o seu|a sua)\b"
CORTE_LEGENDA = 125  # caracteres antes do "mais" no Instagram
ID_CARROSSEL_CICLO = re.compile(r"^k-\d{4}-\d{2}-\d{2}-carrossel$")
FORMATOS_FEED = {None, "carrossel", "estatico_v2", "estatico", "foto", "meme", "dor_movimento"}
VOCE = re.compile(r"\b(?:voc[eê]s?|seu|sua|seus|suas|te|teu|tua)\b", re.I)
VERBO = re.compile(r"^[A-Za-zÁÉÍÓÚÂÊÔÃÕÇáéíóúâêôãõç]+(?:e|a|ie|ue|em|am)\b")
CERTEZA = re.compile(r"comprovad[oa]s?|cientificamente provad|a ci[eê]ncia garante|prova cient[ií]fica definitiva", re.I)
NUM_UNIDADE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:%|kg\b|g\b|cm\b|quilos?\b|gramas?\b)", re.I)

# pedidos que a legenda pode fazer (diretrizes/evidencia.md, seção 8; copy-social-ttc/references/instagram.md)
PEDIDO_RX = {
    "salvar": r"\bsalv[ae]\b(?! vidas)|\bguarda (?:esse|este|essa|esta) (?:post|carrossel|conte)",
    "enviar": r"\bmanda (?:para|pra|isso|esse|este|essa|esta)\b(?! .{0,15}\bno direct)|\benvia (?:para|pra)\b|\bcompartilh[ae]\b",
    "comentar": r"\bcomenta\b|\bme conta (?:aqui|nos coment)|\bdeixa (?:aqui )?nos coment|\bescreve aqui",
    "metodo": r"\bm[ée]todo\b[^.\n]{0,20}\bno direct|\bme manda \S+ no direct|\bmanda \S+ no direct|\bchama no direct",
}


def _norm(s):
    s = unicodedata.normalize("NFKD", str(s or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s).strip()


def _txt(v):
    if isinstance(v, str):
        return re.sub(r"\*\*", "", v)
    if isinstance(v, list):
        return "\n".join(_txt(x) for x in v)
    return ""


def _texto_slide(s):
    return "\n".join(_txt(s.get(k)) for k in ("rotulo", "titulo", "subtitulo", "texto", "nota", "numero", "unidade", "cta"))


def _data(p):
    return str(p.get("data") or p.get("quando") or "")[:10]


def e_v4(p):
    return _data(p) >= INICIO_V4 and not str(p.get("id", "")).startswith(("teste", "e-teste"))


def aplica_evidencia(p):
    if p.get("formato") not in ("carrossel", None) or not p.get("slides"):
        return False
    if p.get("pauta_evidencia") or p.get("evidencia"):
        return True
    return e_v4(p) and bool(ID_CARROSSEL_CICLO.match(str(p.get("id", ""))))


# ------------------------------------------------------------ pedidos da legenda
def _corpo_legenda(legenda):
    """Legenda sem a parte de referências (depois de "Referência") e sem hashtags, em minúsculas."""
    corpo = re.split(r"\n\s*refer[eê]ncias?\s*:?", legenda or "", flags=re.I)[0]
    return re.sub(r"#\w+", "", corpo).lower()


def tem_pergunta(legenda):
    """A legenda faz uma pergunta ao leitor (abre conversa nos comentários)."""
    return "?" in _corpo_legenda(legenda)


def pedidos_da_legenda(legenda):
    """Tipos de pedido que a legenda faz. A parte de referências (depois de "Referência") não conta."""
    corpo = _corpo_legenda(legenda)
    achados = []
    for nome, rx in PEDIDO_RX.items():
        if re.search(rx, corpo):
            achados.append(nome)
    # "me manda MÉTODO no direct" também casa com "manda ... para" em frases longas: o direct vence
    if "metodo" in achados and "enviar" in achados:
        sem_direct = re.sub(PEDIDO_RX["metodo"] + r"[^.\n]*", "", corpo)
        if not re.search(PEDIDO_RX["enviar"], sem_direct):
            achados.remove("enviar")
    return achados


def revisar_instagram(p):
    """Regras de legenda do Instagram (desde INICIO_V4). Devolve (problemas, avisos)."""
    if not e_v4(p) or p.get("formato") not in FORMATOS_FEED:
        return [], []
    legenda = p.get("legenda") or ""
    problemas, avisos = [], []
    pedidos = pedidos_da_legenda(legenda)
    principais = [x for x in pedidos if x in PEDIDOS_PRINCIPAIS]
    if len(principais) > 1:
        problemas.append("Mais de um pedido principal na legenda (" + ", ".join(principais) + "): escolha um só "
                         "(salvar, enviar ou palavra no direct). Uma pergunta para comentar pode ficar junto.")
    elif not pedidos and not tem_pergunta(legenda):
        avisos.append("Legenda sem pedido (salvar, enviar, comentar ou palavra no direct) e sem pergunta.")
    corpo = _corpo_legenda(legenda)
    if re.search(ISCA, corpo):
        problemas.append("Isca de engajamento na legenda (\"comenta SIM\", \"marca um amigo\"): troque por uma pergunta de verdade.")
    chave = str(p.get("palavra_chave") or "").strip()
    if not chave:
        problemas.append("Falta `palavra_chave` (a palavra que a pessoa buscaria, ex. \"barriga\"), que vai na 1ª linha da legenda.")
    elif _norm(chave) not in _norm(legenda[:CORTE_LEGENDA]):
        problemas.append(f"A palavra-chave \"{chave}\" não aparece nos primeiros {CORTE_LEGENDA} caracteres da legenda "
                         "(antes do \"mais\").")
    return problemas, avisos


# ------------------------------------------------------------ conferência dos estudos (rede)
EUTILS = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
_CACHE = {}


def _get(url, json_=True, timeout=20):
    if url in _CACHE:
        return _CACHE[url]
    req = urllib.request.Request(url, headers={"User-Agent": "ttc-publicador/1.0 (revisao; mailto:ttcstudiodepersonal@gmail.com)"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        dado = r.read().decode("utf-8", "replace")
    dado = json.loads(dado) if json_ else dado
    _CACHE[url] = dado
    return dado


def _pmid_por_doi(doi):
    r = _get(EUTILS + "esearch.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "term": f"{doi}[doi]", "retmode": "json"}))
    ids = r.get("esearchresult", {}).get("idlist", [])
    return ids[0] if len(ids) == 1 else None


def _pubmed(pmid):
    r = _get(EUTILS + "esummary.fcgi?" + urllib.parse.urlencode({"db": "pubmed", "id": pmid, "retmode": "json"}))
    d = r.get("result", {}).get(str(pmid))
    if not d or d.get("error"):
        return None
    autores = d.get("authors") or []
    return {"ano": str(d.get("pubdate", ""))[:4], "autor": autores[0].get("name", "") if autores else "",
            "titulo": d.get("title", ""),
            "doi": next((a.get("value") for a in d.get("articleids", []) if a.get("idtype") == "doi"), "")}


def _resumo(pmid):
    return _get(EUTILS + "efetch.fcgi?" + urllib.parse.urlencode(
        {"db": "pubmed", "id": pmid, "rettype": "abstract", "retmode": "text"}), json_=False)


def _crossref(doi):
    r = _get("https://api.crossref.org/works/" + urllib.parse.quote(doi))
    m = r.get("message", {})
    autores = m.get("author") or []
    partes = (m.get("issued") or m.get("published") or {}).get("date-parts") or [[None]]
    return {"ano": str(partes[0][0] or ""), "autor": autores[0].get("family", "") if autores else "",
            "titulo": (m.get("title") or [""])[0]}


def _sobrenome(s):
    """"Ramírez-Campillo R", "Ramírez-Campillo" ou "Van Gaal L" → sobrenome sem iniciais."""
    return " ".join(t for t in re.split(r"[ ,.]+", _norm(s)) if len(t) > 2)


def _mesmo_autor(informado, real):
    a, b = _sobrenome(informado), _sobrenome(real)
    return bool(a and b) and (a in b or b in a)


def _numeros(s):
    return {n.replace(",", ".") for n in re.findall(r"\d+(?:[.,]\d+)?", str(s or ""))}


def conferir_estudo(e):
    """Devolve (problemas, avisos) de um item de `evidencia`, consultando a PubMed ou a Crossref."""
    nome = e.get("doi") or e.get("pmid") or "?"
    if os.environ.get("REVISAR_SEM_REDE"):
        return [], [f"Estudo {nome}: conferência na PubMed desligada (REVISAR_SEM_REDE)."]
    try:
        pmid = str(e.get("pmid") or "") or (_pmid_por_doi(e["doi"]) if e.get("doi") else None)
        if pmid:
            real = _pubmed(pmid)
            if not real:
                return [f"Estudo {nome}: o PMID {pmid} não existe na PubMed."], []
            if e.get("doi") and real.get("doi") and _norm(real["doi"]) != _norm(e["doi"]):
                return [f"Estudo {nome}: o DOI informado não é o do PMID {pmid} ({real['doi']})."], []
        else:
            real = _crossref(e["doi"])
    except Exception as erro:  # sem rede ou fora do ar: não trava o post
        return [], [f"Estudo {nome}: não deu para conferir agora ({str(erro)[:60]})."]
    problemas, avisos = [], []
    try:
        if real.get("ano") and abs(int(real["ano"]) - int(str(e.get("ano"))[:4])) > 1:
            problemas.append(f"Estudo {nome}: ano informado {e.get('ano')}, na base é {real['ano']}.")
    except ValueError:
        problemas.append(f"Estudo {nome}: ano inválido ({e.get('ano')}).")
    if not _mesmo_autor(e.get("primeiro_autor"), real.get("autor")):
        problemas.append(f"Estudo {nome}: primeiro autor informado \"{e.get('primeiro_autor')}\", na base é \"{real.get('autor')}\".")
    if pmid and e.get("trecho"):
        try:
            resumo = _resumo(pmid)
            faltam = sorted(_numeros(e["trecho"]) - _numeros(resumo))
            if faltam:
                problemas.append(f"Estudo {nome}: o trecho cita {', '.join(faltam[:4])}, que não está no resumo da PubMed.")
        except Exception as erro:
            avisos.append(f"Estudo {nome}: não deu para ler o resumo agora ({str(erro)[:60]}).")
    elif not pmid:
        avisos.append(f"Estudo {nome}: sem PMID; o trecho não foi conferido no resumo.")
    return problemas, avisos


# ------------------------------------------------------------ Formato Evidência
def revisar_evidencia(p, conferir=conferir_estudo):
    """Carrossel do ciclo no Formato Evidência. Devolve (problemas, avisos)."""
    if not aplica_evidencia(p):
        return [], []
    problemas, avisos = [], []
    slides = p.get("slides") or []
    legenda = p.get("legenda") or ""
    ficha = p.get("pauta_evidencia") or {}

    # ficha da pauta (seção 5)
    if not ficha:
        problemas.append("Formato Evidência: falta a ficha `pauta_evidencia` (diretrizes/evidencia.md, seção 5).")
    else:
        if ficha.get("objetivo") not in OBJETIVOS:
            problemas.append("`pauta_evidencia.objetivo` precisa ser uma sigla de diretrizes/temas.md (BAR, PLA, CAR, DOR, AGD, EXA, ENE, LON).")
        if ficha.get("dia_ciclo") not in (1, 2, 3):
            problemas.append("`pauta_evidencia.dia_ciclo` precisa ser 1, 2 ou 3.")
        if ficha.get("persona") not in PERSONAS:
            problemas.append("`pauta_evidencia.persona` precisa ser rafael, thiago ou feminina.")
        for campo in ("cena", "erro", "vilao", "criterio", "guia"):
            if not str(ficha.get(campo) or "").strip():
                problemas.append(f"Ficha da pauta sem `{campo}`.")
        passos = ficha.get("aplicacao") or []
        if not isinstance(passos, list) or len(passos) != 3:
            problemas.append("`pauta_evidencia.aplicacao` precisa de 3 passos.")
        elif not all(VERBO.match(str(x).strip()) for x in passos):
            avisos.append("Algum passo da aplicação não começa com verbo.")
        pedido = ficha.get("pedido")
        if pedido not in PEDIDOS:
            problemas.append("`pauta_evidencia.pedido` precisa ser salvar, enviar, comentar ou metodo.")
        else:
            achados = pedidos_da_legenda(legenda)
            principais = [x for x in achados if x in PEDIDOS_PRINCIPAIS]
            if achados and pedido not in achados:
                problemas.append(f"O pedido da ficha é \"{pedido}\" e a legenda pede {', '.join(achados)}.")
            elif pedido == "comentar" and principais:
                problemas.append(f"O pedido da ficha é \"comentar\" e a legenda pede {', '.join(principais)} como pedido principal.")
            if ficha.get("dia_ciclo") == 3 and pedido != "metodo":
                problemas.append("Carrossel do D3: o pedido é MÉTODO (diretrizes/evidencia.md, seção 8).")
            cta = next((s for s in reversed(slides) if s.get("tipo") == "cta"), None)
            if cta is not None:
                texto_cta = _txt(cta.get("cta") or "Me manda MÉTODO no direct.")
                tem_metodo = "metodo" in _norm(texto_cta)
                if pedido == "metodo" and not tem_metodo:
                    problemas.append("O pedido é MÉTODO e o slide final não tem MÉTODO.")
                if pedido != "metodo" and tem_metodo:
                    problemas.append(f"O slide final pede MÉTODO e o pedido do post é \"{pedido}\": escreva o `cta` por extenso.")

    # gatilhos mentais (copy-social-ttc/references/gatilhos.md): só aviso
    if not p.get("gatilhos"):
        avisos.append("Sem `gatilhos` no pedido (um de credibilidade e um de emoção, references/gatilhos.md).")

    # estudos (seção 4)
    estudos = p.get("evidencia") or []
    if not estudos:
        problemas.append("Formato Evidência: falta `evidencia` (pelo menos um estudo com DOI ou PMID).")
    trechos = ""
    for i, e in enumerate(estudos, 1):
        if not (e.get("doi") or e.get("pmid")):
            problemas.append(f"Estudo {i} sem DOI nem PMID.")
            continue
        for campo in ("primeiro_autor", "ano", "tipo", "populacao", "resultado", "trecho"):
            if not str(e.get(campo) or "").strip():
                problemas.append(f"Estudo {e.get('doi') or e.get('pmid')} sem `{campo}`.")
        trechos += " " + str(e.get("trecho") or "") + " " + str(e.get("resultado") or "")
        if conferir:
            pr, av = conferir(e)
            problemas += pr
            avisos += av
    doi_ou_pmid = [str(e.get("doi") or e.get("pmid")) for e in estudos if e.get("doi") or e.get("pmid")]
    if estudos and not any(_norm(x) in _norm(legenda) for x in doi_ou_pmid):
        avisos.append("A legenda não traz a referência com DOI ou PMID de nenhum estudo.")

    # números com unidade precisam vir de algum trecho (aviso: conta feita pelo texto, como "90 kg", passa)
    nums_ok = _numeros(trechos)
    corpo = "\n".join(_texto_slide(s) for s in slides) + "\n" + legenda
    soltos = sorted({n.replace(",", ".") for n in NUM_UNIDADE.findall(corpo)} - nums_ok)
    if soltos:
        avisos.append("Números sem trecho de estudo que os sustente: " + ", ".join(soltos[:5]) + ". Confira se é conta ou exemplo.")

    m = CERTEZA.search(corpo)
    if m:
        problemas.append(f"Certeza demais (\"{m.group(0)}\"): diga \"em média\" ou \"na maioria dos participantes\".")

    # capa com o Luan, sem famoso (seção 6)
    capa = slides[0] if slides else {}
    if capa.get("pessoa") or capa.get("foto_reproducao") or p.get("pessoa"):
        problemas.append("Formato Evidência não usa famoso: tire `pessoa`/`foto_reproducao` da capa e use foto do Luan.")
    foto = str(capa.get("foto_url") or capa.get("foto") or "")
    banco = foto.startswith(("https://images.unsplash.com/", "https://images.pexels.com/")) and capa.get("foto_motivo")
    if capa.get("tipo") == "capa" and not (MIDIA in foto or foto.startswith("drive:") or banco):  # banco: diretrizes/arte.md
        problemas.append("Capa do Formato Evidência sem foto do Luan do acervo (URL do bucket `midia` ou drive:<id>).")

    # o leitor entra no slide 2; slide 9 = o que eu faço, com o Luan
    if len(slides) >= 4 and not any(VOCE.search(_texto_slide(s)) for s in slides[1:4]):
        problemas.append("Nenhum \"você\" entre os slides 2 e 4: o leitor precisa entrar no slide 2.")
    if len(slides) >= 9:
        s9 = slides[8]
        f9 = str(s9.get("foto_url") or s9.get("foto") or "")
        objeto_banco = f9.startswith(("https://images.unsplash.com/", "https://images.pexels.com/")) and s9.get("foto_motivo")
        if s9.get("tipo") != "texto_foto" or not (MIDIA in f9 or objeto_banco):  # banco só de objeto, sem pessoa (diretrizes/arte.md)
            problemas.append("Slide 9 (o que eu faço com meus alunos) precisa ser `texto_foto` com foto do Luan do acervo.")
    return problemas, avisos


if __name__ == "__main__":
    for caminho in sys.argv[1:]:
        with open(caminho, encoding="utf-8") as f:
            pedido = json.load(f)
        pr, av = revisar_evidencia(pedido)
        pr2, av2 = revisar_instagram(pedido)
        print(json.dumps({"arquivo": caminho, "problemas": pr + pr2, "avisos": av + av2}, ensure_ascii=False, indent=1))
