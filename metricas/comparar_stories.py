"""Compara o story único (desde 26/12/2026) com o arco antigo de 5 telas.

Uso: python metricas/comparar_stories.py [AAAA-MM-DD-inicio-do-unico] [dias]
Padrão: início 2026-12-26, 14 dias. Lê metricas/stories.json (coletado 2x por dia) e metricas/historico.json.

Medidas por story: alcance, respostas, saídas (toque para sair) e "pulou a conta" (deslizou para a próxima conta).
Taxa de saída = (saiu + pulou_conta) / views. Por dia: alcance somado dos stories e respostas somadas.
Conta: alcance de 7 dias e seguidores no início e no fim de cada janela.
"""
import datetime as dt
import json
import os
import statistics as st
import sys

PASTA = os.path.dirname(os.path.abspath(__file__))


def ler(nome, padrao):
    try:
        with open(os.path.join(PASTA, nome), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return padrao


def med(v):
    v = [x for x in v if x is not None]
    return round(st.median(v), 1) if v else None


def resumo(itens):
    if not itens:
        return {"stories": 0}
    dias = {}
    for i in itens:
        d = dias.setdefault(i["quando"][:10], {"alcance": 0, "respostas": 0})
        d["alcance"] += i.get("alcance") or 0
        d["respostas"] += i.get("respostas") or 0
    taxas = []
    for i in itens:
        v = i.get("views") or i.get("alcance")
        if v and (i.get("saiu") is not None or i.get("pulou_conta") is not None):
            taxas.append(100 * ((i.get("saiu") or 0) + (i.get("pulou_conta") or 0)) / v)
    return {"stories": len(itens), "dias_com_dado": len(dias),
            "alcance_mediano_por_story": med([i.get("alcance") for i in itens]),
            "alcance_mediano_por_dia": med([d["alcance"] for d in dias.values()]),
            "respostas_por_dia": med([d["respostas"] for d in dias.values()]),
            "respostas_total": sum(d["respostas"] for d in dias.values()),
            "taxa_saida_mediana_pct": med(taxas)}


def conta(hist, ini, fim):
    janela = [h for h in hist if ini <= h.get("dia", "") <= fim]
    if not janela:
        return {}
    return {"seguidores_inicio": janela[0].get("seguidores"), "seguidores_fim": janela[-1].get("seguidores"),
            "alcance_7d_mediano": med([h.get("reach_7d") for h in janela])}


def main(argv):
    ini = dt.date.fromisoformat(argv[0]) if argv else dt.date(2026, 12, 26)
    dias = int(argv[1]) if len(argv) > 1 else 14
    fim = ini + dt.timedelta(days=dias - 1)
    antes_ini = ini - dt.timedelta(days=dias)
    itens = list(ler("stories.json", {}).get("itens", {}).values())
    novo = [i for i in itens if ini.isoformat() <= i["quando"][:10] <= fim.isoformat()]
    velho = [i for i in itens if antes_ini.isoformat() <= i["quando"][:10] < ini.isoformat()]
    hist = ler("historico.json", [])
    out = {"janela_unico": [ini.isoformat(), fim.isoformat()],
           "janela_antes": [antes_ini.isoformat(), (ini - dt.timedelta(days=1)).isoformat()],
           "unico": resumo(novo), "arco_antigo": resumo(velho),
           "conta_unico": conta(hist, ini.isoformat(), fim.isoformat()),
           "conta_antes": conta(hist, antes_ini.isoformat(), (ini - dt.timedelta(days=1)).isoformat()),
           "aviso": ("Os stories do arco antigo só começaram a ser coletados em 25/12/2026: a comparação por story "
                     "usa poucos dias do formato antigo. Complete com os números do app (Insights > Stories).")}
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
