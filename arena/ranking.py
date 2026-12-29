#!/usr/bin/env python3
"""Passo 4: transforma os julgamentos em ranking.

Mostra três números por modelo:
- vitórias/confrontos (taxa bruta: o mais honesto)
- ELO médio de 200 ordens embaralhadas (ELO de uma passada só depende da ordem)
- concordância com o 2º juiz, se houver julgamentos-codex.jsonl

Cada rodada tem o seu arquivo: a rodada 1 fica em resultados/ranking.json e as seguintes em
resultados/ranking-rodada<N>.json, cada um com os próprios julgamentos (julgamentos-rodada<N>.jsonl).
A rodada N conta os modelos com "rodada" <= N em modelos.json: modelo novo não muda número já publicado.

Uso: python3 arena/ranking.py --tabela [--rodada N]     (sem --rodada: todas)
"""
import argparse
import itertools
import json
import random
from collections import defaultdict

from comum import RES, arquivo_rodada, competidores, da_rodada, do_juiz, painel, pares_de_idioma, so_mesmo_modelo


def carregar(arq):
    if not arq.exists():
        return []
    regs = [json.loads(l) for l in arq.read_text().splitlines() if l.strip()]
    return [r for r in regs if r["vencedor"]]


def elo(jogos, k=24, rodadas=200):
    soma = defaultdict(float)
    rnd = random.Random(7)
    for _ in range(rodadas):
        r = defaultdict(lambda: 1000.0)
        ordem = jogos[:]
        rnd.shuffle(ordem)
        for j in ordem:
            v = j["vencedor"]
            p = j["b"] if v == j["a"] else j["a"]
            esperado = 1 / (1 + 10 ** ((r[p] - r[v]) / 400))
            r[v] += k * (1 - esperado)
            r[p] -= k * (1 - esperado)
        for m, x in r.items():
            soma[m] += x
    return {m: s / rodadas for m, s in soma.items()}


def concordancia(principal, segundo):
    idx = {(r["a"], r["b"]): r["vencedor"] for r in principal}
    comuns = [(idx[(r["a"], r["b"])], r["vencedor"]) for r in segundo if (r["a"], r["b"]) in idx]
    if not comuns:
        return None
    iguais = sum(1 for x, y in comuns if x == y)
    return {"pares": len(comuns), "iguais": iguais, "taxa": round(iguais / len(comuns), 3)}


def vies_posicao(jogos):
    if not jogos:
        return None
    return round(sum(1 for j in jogos if j["vencedor_lado"] == "A") / len(jogos), 3)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tabela", action="store_true")
    ap.add_argument("--rodada", type=int)
    a = ap.parse_args()
    todas = sorted({c.get("rodada", 1) for c in competidores()})
    for n in ([a.rodada] if a.rodada else todas):
        calcular(n, a.tabela)


def resumo_painel(juizes, votos, linhas):
    """Placar de cada juiz, quanto eles concordam e se puxam para a própria empresa. Ninguém vota no próprio desenho."""
    fam = {l["id"]: l["familia"] for l in linhas}
    idx = {j: {(v["a"], v["b"]): v["vencedor"] for v in vs} for j, vs in votos.items()}
    proprios = {j["id"]: do_juiz(j) for j in juizes}
    for l in linhas:
        l["por_juiz"] = {j: None if l["id"] in proprios[j] else [sum(v["vencedor"] == l["id"] for v in vs), sum(l["id"] in (v["a"], v["b"]) for v in vs)]
                         for j, vs in votos.items()}
    acordo = {}
    for a, b in itertools.combinations(idx, 2):
        comuns = [k for k in idx[a] if k in idx[b]]
        acordo[f"{a}|{b}"] = {"iguais": sum(idx[a][k] == idx[b][k] for k in comuns), "pares": len(comuns)}
    todos = [k for k in next(iter(idx.values())) if all(k in i for i in idx.values())]
    # Anthropic x OpenAI, só nos confrontos que os quatro julgaram: mesma base para todos
    cruz = [k for k in todos if {fam[k[0]], fam[k[1]]} == {"Anthropic", "OpenAI"}]
    return {"juiz": None, "juizes": juizes, "acordo": acordo,
            "unanimes": {"iguais": sum(len({i[k] for i in idx.values()}) == 1 for k in todos), "pares": len(todos)},
            "claude_x_gpt": {j: {"claude": sum(fam[i[k]] == "Anthropic" for k in cruz), "pares": len(cruz)} for j, i in idx.items()}}


def comparar_bracos(comps, jogos):
    """O mesmo modelo em duas condições ("braco"), com vários desenhos de cada. Critério gravado antes da rodada 7:
    parte dos votos do 2º braço nos confrontos entre os braços, contra todas as divisões possíveis dos mesmos desenhos."""
    def parte(grupo, resto, venceu, total):
        t = sum(total[frozenset((x, y))] for x in grupo for y in resto)
        return sum(venceu[x, y] for x in grupo for y in resto) / t

    modelos, nulos, reais = {}, [], []
    for m in dict.fromkeys(c["modelo"] for c in comps):
        ids = [c["id"] for c in comps if c["modelo"] == m]
        limpo = tuple(c["id"] for c in comps if c["modelo"] == m and c["braco"] == "limpo")
        outro = tuple(i for i in ids if i not in limpo)
        if not limpo or not outro:  # sem os dois jeitos não há o que comparar
            continue
        venceu, total = defaultdict(int), defaultdict(int)
        for j in jogos:
            if j["a"] in ids and j["b"] in ids:
                venceu[j["vencedor"], j["b"] if j["vencedor"] == j["a"] else j["a"]] += 1
                total[frozenset((j["a"], j["b"]))] += 1
        nulo = [parte(g, [i for i in ids if i not in g], venceu, total) for g in itertools.combinations(ids, len(limpo))]
        real = parte(limpo, outro, venceu, total)
        nulos.append(nulo)
        reais.append(real)
        modelos[m] = {"limpo": sum(venceu[x, y] for x in limpo for y in outro), "votos": sum(total[frozenset((x, y))] for x in limpo for y in outro),
                      "parte_limpo": round(real, 3), "p": round(sum(abs(v - .5) >= abs(real - .5) - 1e-9 for v in nulo) / len(nulo), 3),
                      # sorte: entre dois desenhos da MESMA condição, quanto dos votos leva o preferido (50% = iguais)
                      "mesma_condicao": [round(max(venceu[x, y], venceu[y, x]) / total[frozenset((x, y))], 3)
                                         for g in (limpo, outro) for x, y in itertools.combinations(g, 2)],
                      "entre_condicoes": [round(max(venceu[x, y], venceu[y, x]) / total[frozenset((x, y))], 3) for x in limpo for y in outro]}
    if not reais:
        return None
    media = sum(reais) / len(reais)
    combinadas = [sum(c) / len(c) for c in itertools.product(*nulos)]
    p = sum(abs(v - .5) >= abs(media - .5) - 1e-9 for v in combinadas) / len(combinadas)
    lados = {(v > .5) - (v < .5) for v in reais}
    return {"modelos": modelos, "media_limpo": round(media, 3), "p": round(p, 4), "divisoes": len(combinadas), "mudou": len(lados) == 1 and 0 not in lados and p < .05}


def calcular(rodada, tabela):
    comps = da_rodada(rodada)
    dentro = {c["id"] for c in comps}
    juizes = painel(rodada)
    votos = {j["id"]: carregar(arquivo_rodada(f"painel-{j['id']}", rodada, "jsonl")) for j in juizes}
    jogos = [v for vs in votos.values() for v in vs] or carregar(arquivo_rodada("julgamentos", rodada, "jsonl"))
    segundo = carregar(arquivo_rodada("julgamentos-codex", rodada, "jsonl"))
    vit, tot = defaultdict(int), defaultdict(int)
    for j in jogos:
        tot[j["a"]] += 1
        tot[j["b"]] += 1
        vit[j["vencedor"]] += 1
    notas = elo(jogos)
    linhas = []
    for c in comps:
        meta_arq = RES / "respostas" / f"{c['id']}.json"
        meta = json.loads(meta_arq.read_text()) if meta_arq.exists() else {}
        linhas.append({
            "id": c["id"], "rotulo": c["rotulo"], "familia": c["familia"],
            "motor": c["motor"], "modelo": c["modelo"],
            "valido": bool(meta.get("renderizou")), "rodou": bool(meta),
            "segundos": meta.get("segundos"), "erro": meta.get("erro"),
            "vitorias": vit[c["id"]], "confrontos": tot[c["id"]],
            "taxa": round(vit[c["id"]] / tot[c["id"]], 3) if tot[c["id"]] else 0.0,
            "elo": round(notas.get(c["id"], 0)) if c["id"] in notas else None,
            **({"esforco": c["esforco"]} if c.get("esforco") else {}),
            **({"braco": c["braco"], "amostra": c.get("amostra")} if c.get("braco") else {}),
        })
    linhas.sort(key=lambda x: (x["valido"], x["taxa"], x["elo"] or 0), reverse=True)
    for i, l in enumerate(linhas, 1):
        l["posicao"] = i if l["valido"] and not so_mesmo_modelo(rodada) else None  # só mesmo modelo: não há posição geral
    resumo = {
        "juiz": jogos[0]["juiz"] if jogos else None,
        "julgamentos": len(jogos),
        "vies_lado_A": vies_posicao(jogos),
        "segundo_juiz": segundo[0]["juiz"] if segundo else None,
        "concordancia": concordancia(jogos, segundo),
        "ranking": linhas,
    }
    if rodada > 1:
        resumo = {"rodada": rodada, "novos": [c["id"] for c in comps if c.get("rodada", 1) == rodada], **resumo}
    if segundo and len(segundo) == len(jogos):  # o 2º juiz refez todos: dá para mostrar os dois placares
        for l in linhas:
            l["vitorias_2o_juiz"] = sum(j["vencedor"] == l["id"] for j in segundo)
        novos = set(resumo.get("novos", []))
        resumo["concordancia_novos"] = concordancia(jogos, [j for j in segundo if {j["a"], j["b"]} & novos])
    if juizes:
        resumo.update(resumo_painel(juizes, votos, linhas))
    niveis = defaultdict(dict)  # o mesmo modelo em esforços diferentes: placar direto entre os desenhos dele
    for l in linhas:
        if l.get("esforco") and not so_mesmo_modelo(rodada):
            niveis[l["modelo"]][l["esforco"]] = l["id"]
    if niveis:
        resumo["esforcos"] = {m: {"ids": ids, "votos": {e: sum(j["vencedor"] == i for j in jogos if {j["a"], j["b"]} <= set(ids.values()))
                                                        for e, i in ids.items()}} for m, ids in niveis.items()}
    if so_mesmo_modelo(rodada):
        resumo["bracos"] = comparar_bracos([c for c in comps if next(l for l in linhas if l["id"] == c["id"])["valido"]], jogos) if jogos else None
        if not resumo["bracos"]:  # sem comparação não há o que publicar; as outras rodadas seguem
            arquivo_rodada("ranking", rodada, "json").unlink(missing_ok=True)
            print(f"[pula] rodada {rodada}: sem votos, ou nenhum modelo com desenhos válidos dos dois jeitos (\"braco\"). Ela fica fora da página.")
            return
    if pares_de_idioma(rodada):  # fora do ranking: cada desenho contra o do mesmo modelo com o pedido no outro idioma
        vs = [v for j in juizes for v in carregar(arquivo_rodada(f"idioma-{j['id']}", rodada, "jsonl"))]
        resumo["idiomas"] = [{"antes": x, "novo": y, "votos_antes": sum(v["vencedor"] == x for v in vs if {v["a"], v["b"]} == {x, y}),
                              "votos_novo": sum(v["vencedor"] == y for v in vs if {v["a"], v["b"]} == {x, y})} for x, y in pares_de_idioma(rodada)]
    arquivo_rodada("ranking", rodada, "json").write_text(json.dumps(resumo, ensure_ascii=False, indent=2))
    if tabela:
        print(f"\n== rodada {rodada} ==")
        print(f"juiz: {resumo['juiz']} | julgamentos: {len(jogos)} | lado A venceu {resumo['vies_lado_A']}")
        if juizes:
            if resumo.get("bracos"):
                print("condições:", json.dumps(resumo["bracos"], ensure_ascii=False, indent=1))
            print("acordo:", resumo["acordo"], "| unânimes:", resumo["unanimes"], "| Claude x GPT:", resumo["claude_x_gpt"])
        if resumo["concordancia"]:
            print(f"concordância com {resumo['segundo_juiz']}: {resumo['concordancia']}")
        print(f"{'#':>2} {'modelo':<20} {'família':<10} {'vit/conf':>9} {'taxa':>6} {'ELO':>6}")
        for l in linhas:
            pos = l["posicao"] or "-"
            vc = f"{l['vitorias']}/{l['confrontos']}"
            print(f"{pos:>2} {l['rotulo']:<20} {l['familia']:<10} {vc:>9} {l['taxa']:>6.0%} {str(l['elo'] or '-'):>6}"
                  + "".join(f" {'próprio' if v is None else f'{v[0]}/{v[1]}':>8}" for v in l.get("por_juiz", {}).values())
                  + ("" if l["valido"] else ("  (sem SVG válido)" if l["rodou"] else "  (não rodou)")))


if __name__ == "__main__":
    main()
