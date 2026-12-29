#!/usr/bin/env python3
"""Passo 5: gera a página pública de resultados (resultados/index.html + en/ + es/).

Uso: python3 arena/galeria.py
"""
import html
import json
import math
import shutil

from comum import ARENA, RES, arquivo_rodada, competidores, da_rodada, painel, texto_pedido, ultima_rodada

TXT = {
    "pt": {
        "lang": "pt-BR", "title": "Arena da Capivara — resultados",
        "h1": "Quem desenha melhor uma <span class='amb'>capivara de bicicleta</span>?",
        "lead": "{n} modelos de IA receberam o mesmo pedido. Nenhum deles é gerador de imagem: todos escrevem código SVG. Outras IAs, como juízes, compararam os desenhos dois a dois. Desde a rodada 2, elas não veem o nome de quem fez cada um.",
        "prompt": "O pedido, igual para todos (a rodada 6 usou a versão em inglês)",
        "como": "Como foi medido",
        "como_itens": [
            "{n} modelos: {loc} rodando no próprio computador (Ollama) e {nuv} pela assinatura (Claude Code e Codex). Nenhuma API paga.",
            "Uma tentativa por modelo, no dia {data}. Rode de novo e o desenho muda: é uma foto, não uma sentença.",
            "Juiz principal: <b>{juiz}</b>. Viu {j} confrontos, cada par nas duas ordens (esquerda/direita), sem os nomes na imagem.",
            "Lado esquerdo venceu {viesA} das vezes (50% = sem viés de posição).",
            "{conc}",
            "Ranking pela taxa de vitória. O ELO (média de 200 ordens sorteadas) vem ao lado só para comparar.",
        ],
        "conc": "Segundo juiz (<b>{j2}</b>) refez {p} confrontos sorteados e concordou em {t}.",
        "conc_nao": "Sem segundo juiz nesta rodada.",
        "podio": "Pódio", "ranking": "Ranking completo",
        "cols": ["#", "Desenho", "Modelo", "Onde roda", "Vitórias", "Taxa", "ELO", "Tempo"],
        "fam": {"Local": "no seu PC", "Anthropic": "assinatura Claude", "OpenAI": "assinatura ChatGPT/Codex"},
        "sem": "não entregou SVG válido", "naorodou": "não rodou",
        "duelo": "O confronto mais desigual", "duelo_txt": "Primeiro contra último colocado. O que o juiz escreveu:",
        "local": "E os modelos locais?",
        "local_txt": "O melhor modelo que roda no próprio computador foi <b>{m}</b>, em {p}º lugar de {n}. O pior da nuvem ficou em {pn}º.",
        "galeria": "Todos os desenhos", "resposta": "resposta crua", "svg": "SVG",
        "motivo_nota": "",
        "rodape": "Inspirado no benchmark do pelicano de bicicleta de Simon Willison. Kit aberto para você rodar com os seus modelos:",
        "guia": "Como montar o seu", "seg": "s",
    },
    "en": {
        "lang": "en", "title": "Capybara Arena — results",
        "h1": "Which AI draws the best <span class='amb'>capybara riding a bicycle</span>?",
        "lead": "{n} AI models received the same prompt. None of them is an image generator: they all write SVG code. Other AIs, acting as judges, compared the drawings two at a time. Since round 2, they haven't seen the name of who made each one.",
        "prompt": "The request, identical for everyone (in Portuguese; Round 6 used the English version)",
        "como": "How it was measured",
        "como_itens": [
            "{n} models: {loc} running on the computer itself (Ollama) and {nuv} through the subscription (Claude Code and Codex). No paid API.",
            "One attempt per model, on {data}. Run it again and the drawing changes: it is a snapshot, not a verdict.",
            "Main judge: <b>{juiz}</b>. It saw {j} matchups, each pair in both orders (left/right), without names in the image.",
            "The left side won {viesA} of the time (50% = no position bias).",
            "{conc}",
            "Ranked by win rate. ELO (average over 200 shuffled orders) is shown alongside for comparison.",
        ],
        "conc": "A second judge (<b>{j2}</b>) redid {p} random matchups and agreed on {t}.",
        "conc_nao": "No second judge in this round.",
        "podio": "Podium", "ranking": "Full ranking",
        "cols": ["#", "Drawing", "Model", "Runs on", "Wins", "Rate", "ELO", "Time"],
        "fam": {"Local": "your own PC", "Anthropic": "Claude subscription", "OpenAI": "ChatGPT/Codex subscription"},
        "sem": "no valid SVG", "naorodou": "did not run",
        "duelo": "The most lopsided matchup", "duelo_txt": "First place against last place. What the judge wrote (in Portuguese):",
        "local": "What about local models?",
        "local_txt": "The best model running on the computer itself was <b>{m}</b>, ranked {p} of {n}. The weakest cloud model ranked {pn}.",
        "galeria": "Every drawing", "resposta": "raw answer", "svg": "SVG",
        "motivo_nota": " (judge wrote in Portuguese)",
        "rodape": "Inspired by Simon Willison's pelican-riding-a-bicycle benchmark. Open kit so you can run it with your own models:",
        "guia": "Build your own", "seg": "s",
    },
    "es": {
        "lang": "es", "title": "Arena del Capibara — resultados",
        "h1": "¿Qué IA dibuja mejor un <span class='amb'>capibara en bicicleta</span>?",
        "lead": "{n} modelos de IA recibieron el mismo pedido. Ninguno de ellos es un generador de imágenes: todos escriben código SVG. Otras IA, como jueces, compararon los dibujos de dos en dos. Desde la ronda 2, no ven el nombre de quién hizo cada uno.",
        "prompt": "El pedido, igual para todos (en portugués; la ronda 6 usó la versión en inglés)",
        "como": "Cómo se midió",
        "como_itens": [
            "{n} modelos: {loc} corriendo en la propia computadora (Ollama) y {nuv} por la suscripción (Claude Code y Codex). Ninguna API paga.",
            "Un intento por modelo, el {data}. Si lo corres de nuevo el dibujo cambia: es una foto, no una sentencia.",
            "Juez principal: <b>{juiz}</b>. Vio {j} enfrentamientos, cada par en los dos órdenes (izquierda/derecha), sin nombres en la imagen.",
            "El lado izquierdo ganó {viesA} de las veces (50% = sin sesgo de posición).",
            "{conc}",
            "Ranking por tasa de victorias. El ELO (promedio de 200 órdenes sorteados) aparece al lado solo para comparar.",
        ],
        "conc": "Un segundo juez (<b>{j2}</b>) rehízo {p} enfrentamientos sorteados y coincidió en {t}.",
        "conc_nao": "Sin segundo juez en esta ronda.",
        "podio": "Podio", "ranking": "Ranking completo",
        "cols": ["#", "Dibujo", "Modelo", "Dónde corre", "Victorias", "Tasa", "ELO", "Tiempo"],
        "fam": {"Local": "en tu PC", "Anthropic": "suscripción Claude", "OpenAI": "suscripción ChatGPT/Codex"},
        "sem": "no entregó SVG válido", "naorodou": "no se ejecutó",
        "duelo": "El enfrentamiento más desigual", "duelo_txt": "Primero contra último. Lo que escribió el juez (en portugués):",
        "local": "¿Y los modelos locales?",
        "local_txt": "El mejor modelo que corre en la propia computadora fue <b>{m}</b>, en el puesto {p} de {n}. El más débil de la nube quedó en el puesto {pn}.",
        "galeria": "Todos los dibujos", "resposta": "respuesta cruda", "svg": "SVG",
        "motivo_nota": " (el juez escribió en portugués)",
        "rodape": "Inspirado en el benchmark del pelícano en bicicleta de Simon Willison. Kit abierto para que lo corras con tus modelos:",
        "guia": "Arma el tuyo", "seg": "s",
    },
}

# Textos das rodadas seguintes (PT é a fonte; EN/ES em arena/textos-rodadas.json, pelo tradutor central).
RODADAS = json.loads((ARENA / "textos-rodadas.json").read_text())
for _t in RODADAS.values():  # o que faltar no texto da rodada vem do "padrao"
    for _n in range(2, ultima_rodada() + 1):
        _t[str(_n)] = {**_t["padrao"], **_t.get(str(_n), {})} if painel(_n) else _t[str(_n)]

CSS = """
:root{--bg:#0b0d10;--card:#13171c;--line:#232a33;--tx:#e8e6e1;--mut:#9aa3ad;--amb:#E2A23B;--sky:#38bdf8;--pro:#cbd5e1}
body.light{--bg:#f7f5f0;--card:#fff;--line:#e3ded3;--tx:#1d1d1b;--mut:#5d636b;--pro:#b45309}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.6 Inter,system-ui,sans-serif}
h1,h2,h3{font-family:Sora,Inter,sans-serif;line-height:1.2}a{color:var(--amb)}
.amb{color:var(--amb)}.wrap{max-width:1100px;margin:0 auto;padding:0 16px}
nav{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 88%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;gap:12px;align-items:center;height:56px;flex-wrap:nowrap;overflow:hidden}
nav .logo{font-weight:700;color:var(--amb);text-decoration:none;white-space:nowrap}
nav .inema{color:var(--sky);text-decoration:none;font-weight:600}nav .pro{color:var(--pro);text-decoration:none;font-weight:700}
nav .sp{flex:1}nav .lang a{color:var(--mut);text-decoration:none;margin-left:6px;font-size:14px}nav .lang a.on{color:var(--amb);font-weight:700}
nav button{background:none;border:1px solid var(--line);color:var(--tx);border-radius:8px;padding:4px 8px;cursor:pointer}
header{padding:48px 0 16px}header h1{font-size:clamp(28px,5vw,46px);margin:0 0 12px}.lead{color:var(--mut);font-size:18px;max-width:760px}
.prompt{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--amb);border-radius:10px;padding:14px 16px;font-family:'JetBrains Mono',monospace;font-size:15px;overflow-wrap:anywhere}
section{padding:28px 0}.mut{color:var(--mut)}
ul.como{padding-left:20px}ul.como li{margin:6px 0}
.podio{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.card img{width:100%;display:block;background:#fff;aspect-ratio:1}
.card .info{padding:12px 14px}.card .pos{font-family:Sora;font-size:28px;color:var(--amb);font-weight:800}
.card .nm{font-weight:700}.tag{display:inline-block;font-size:12px;border:1px solid var(--line);border-radius:99px;padding:1px 8px;color:var(--mut)}
.tag.Local{color:#4ade80;border-color:#166534}.tag.Anthropic{color:#f0a868;border-color:#7c4a1e}.tag.OpenAI{color:#7dd3fc;border-color:#1e4e6c}
.tbl{width:100%;border-collapse:collapse;font-size:15px}.tbl th,.tbl td{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left;vertical-align:middle}
.tbl th{color:var(--mut);font-weight:600;font-size:13px}.tbl img{width:56px;height:56px;border-radius:6px;background:#fff;display:block}
.bar{height:8px;background:var(--line);border-radius:9px;min-width:60px}.bar i{display:block;height:100%;background:var(--amb);border-radius:9px}
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;padding:0 8px 8px}.tri img{border-radius:6px}
.tblw{overflow-x:auto}
.duelo img{width:100%;border-radius:12px;border:1px solid var(--line)}
blockquote{margin:12px 0;padding:10px 16px;border-left:3px solid var(--amb);background:var(--card);border-radius:8px}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:14px}
.gal .card .info{font-size:14px}.gal a{font-size:13px}
.chip{display:inline-block;background:var(--amb);color:#111;font-weight:700;border-radius:99px;padding:3px 12px;font-size:14px}
.rodada{border-top:1px solid var(--line);margin-top:20px;padding-top:28px}.novo td{background:color-mix(in srgb,var(--amb) 14%,transparent)}
.nota{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--amb);border-radius:10px;padding:12px 16px}
footer{border-top:1px solid var(--line);padding:24px 0 48px;color:var(--mut);font-size:14px}
.nivs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr));gap:16px}.niv{display:grid;grid-template-columns:1fr 1fr}.niv .info{font-size:14px}
@media(max-width:720px){.podio{grid-template-columns:1fr}.hide-m{display:none}nav .sec{display:none}nav .wrap{flex-wrap:wrap;height:auto;padding-top:8px;padding-bottom:8px;row-gap:4px;gap:8px;font-size:14px}nav .sp{flex-basis:100%;height:0}}
"""


def pct(x):
    return f"{round((x or 0) * 100)}%"


def bloco(lg, dados, data, outubro=None):
    """As seções de UMA rodada: pódio, como foi medido, ranking e confronto."""
    t = TXT[lg]
    pre = "" if lg == "pt" else "../"
    rk = dados["ranking"]
    validos = [r for r in rk if r["valido"]]
    n = len([r for r in rk if r["rodou"]])
    loc = len([r for r in rk if r["rodou"] and r["familia"] == "Local"])
    conc = dados.get("concordancia")
    conc_txt = (t["conc"].format(j2=dados["segundo_juiz"].split(":", 1)[1], p=conc["pares"], t=pct(conc["taxa"]))
                if conc else t["conc_nao"])
    rod = dados.get("rodada", 1)
    itens = [s.format(n=n, loc=loc, nuv=n - loc, data=data, juiz=(dados["juiz"] or "").split(":", 1)[-1],
                      j=dados["julgamentos"], viesA=pct(dados["vies_lado_A"]), conc=conc_txt) for s in t["como_itens"]]
    tx = RODADAS[lg][str(rod)]
    dois = rod > 1 and "vitorias_2o_juiz" in rk[0]
    juizes = dados.get("juizes", [])
    nota = f"<p class='nota'>{tx['nota'].format(**outubro)}</p>" if rod == 1 and outubro else ""
    novos = set(dados.get("novos", []))
    if rod > 1:
        extra = {"n": len(validos), "velhos": len(validos) - len(novos), "novo": " / ".join([m["rotulo"] for m in dados["modelos"]] if dados.get("modelos") else [x["rotulo"] for x in rk if x["id"] in novos]),
                 "data": data, "j": dados["julgamentos"], "juiz": (dados["juiz"] or "").split(":", 1)[-1], **dados.get("extra", {}), "viesA": pct(dados["vies_lado_A"]), **dados["troca"],
                 "j2": (dados["segundo_juiz"] or ":").split(":", 1)[1], "p": (conc or {}).get("pares"), "ig2": (conc or {}).get("iguais"),
                 "pn": (dados.get("concordancia_novos") or {}).get("pares"), "ign": (dados.get("concordancia_novos") or {}).get("iguais"), **outubro}
        itens = [s.format(**extra) for s in tx["como"]]

    if dados.get("bracos"):
        return bloco_bracos(lg, dados, tx, itens, data, pre, extra)
    if dados.get("modelos"):
        return bloco_modelos(lg, dados, tx, itens, data, pre, extra)

    def img(r):
        return f"{pre}png/{r['id']}.png"

    def fam(r):
        return f"<span class='tag {r['familia']}'>{t['fam'][r['familia']]}</span>"

    def placar(r):
        return f" · {r['vitorias']}/{r['confrontos']}" if juizes else ""

    podio = "".join(
        f"<div class='card'><img src='{img(r)}' alt='{html.escape(r['rotulo'])}' loading='lazy'>"
        f"<div class='info'><div class='pos'>{r['posicao']}º</div><div class='nm'>{html.escape(r['rotulo'])}</div>"
        f"{fam(r)} <span class='mut'>{pct(r['taxa'])}{placar(r)}</span></div></div>" for r in validos[:3])

    linhas = []
    for r in rk:
        if not r["rodou"]:
            continue
        if r["valido"]:
            linhas.append(
                f"<tr{' class=novo' if r['id'] in novos and not dados.get('esforcos') else ''}><td><b>{r['posicao']}</b></td><td><img src='{img(r)}' alt='' loading='lazy'></td>"
                f"<td><b>{html.escape(r['rotulo'])}</b><br><code class='mut'>{html.escape(r['modelo'])}</code></td>"
                f"<td>{fam(r)}</td><td>{r['vitorias']}/{r['confrontos']}</td>"
                + (f"<td>{r['vitorias_2o_juiz']}/{r['confrontos']}</td>" if dois else "")
                + "".join("<td class='mut'>–</td>" if r["por_juiz"][j["id"]] is None else "<td>{}/{}</td>".format(*r["por_juiz"][j["id"]]) for j in juizes) +
                f"<td><div class='bar'><i style='width:{pct(r['taxa'])}'></i></div>{pct(r['taxa'])}</td>"
                f"<td class='hide-m'>{r['elo']}</td><td class='hide-m'>{r['segundos']}{t['seg']}</td></tr>")
        else:
            linhas.append(
                f"<tr><td>–</td><td></td><td><b>{html.escape(r['rotulo'])}</b><br><code class='mut'>{html.escape(r['modelo'])}</code></td>"
                f"<td>{fam(r)}</td><td colspan='{(5 if dois else 4) + len(juizes)}' class='mut'>{t['sem']}</td></tr>")

    duelo = ""
    motivo = dados.get("duelo_motivo")
    if len(validos) >= 2 and not dados.get("sem_duelo"):
        img_duelo = "duelo.png" if rod == 1 else f"duelo-rodada{rod}.png"
        tit, sub = (t["duelo"], t["duelo_txt"]) if rod == 1 else (r_duelo(lg, dados), RODADAS[lg][str(rod)]["duelo_txt"])
        nome1 = f"<b>{dados['juiz'].split(':', 1)[1]}:</b> " if dados.get("duelo_motivo2") else ""
        duelo = (f"<section><h2>{tit}</h2><p class='mut'>{sub}</p>"
                 f"<div class='duelo'><img src='{pre}{img_duelo}' alt='' loading='lazy'></div>"
                 + (f"<blockquote>{nome1}{html.escape(motivo)}{t['motivo_nota']}</blockquote>" if motivo else "")
                 + (f"<blockquote><b>{dados['segundo_juiz'].split(':', 1)[1]}:</b> {html.escape(dados['duelo_motivo2'])}{t['motivo_nota']}</blockquote>" if dados.get("duelo_motivo2") else "")
                 + "".join(f"<blockquote><b>{html.escape(n)} → {lado}:</b> {html.escape(tx['motivos'][n]) if n in tx.get('motivos', {}) else html.escape(m) + t['motivo_nota']}</blockquote>" for n, lado, m in dados.get("duelo_motivos", []))
                 + "</section>")

    niveis = ""
    if dados.get("esforcos"):  # o mesmo modelo em esforços diferentes, lado a lado
        por_id = {r["id"]: r for r in rk}
        ordem = ["low", "medium", "high", "xhigh", "max", "ultra"]
        cartoes = ""
        for d in sorted(dados["esforcos"].values(), key=lambda d: min(por_id[i]["posicao"] or 99 for i in d["ids"].values())):
            figs = "".join(
                f"<div><img src='{img(por_id[i])}' alt='{html.escape(por_id[i]['rotulo'])}' loading='lazy'><div class='info'><b>{e}</b> · "
                f"{por_id[i]['posicao']}º · {pct(por_id[i]['taxa'])}<br><span class='mut'>{tx['direto'].format(v=d['votos'][e], t=sum(d['votos'].values()))}"
                f" · {por_id[i]['segundos']}{t['seg']}</span></div></div>" for e, i in sorted(d["ids"].items(), key=lambda x: ordem.index(x[0])) if por_id[i]["valido"])
            nome = por_id[next(iter(d["ids"].values()))]["rotulo"].split(" · ")[0]
            cartoes += f"<div class='card'><div class='info nm'>{html.escape(nome)}</div><div class='niv'>{figs}</div></div>"
        niveis = f"<section><h2>{tx['niveis']}</h2><p class='mut'>{tx['niveis_txt']}</p><div class='nivs'>{cartoes}</div></section>"

    idiomas = ""
    if dados.get("idiomas"):  # o mesmo modelo e esforço, com o pedido em outro idioma
        cartoes = ""
        for d in dados["idiomas"]:
            tot = d["votos_antes"] + d["votos_novo"]
            figs = "".join(
                f"<div><img src='{pre}png/{i}.png' alt='{html.escape(nome)}' loading='lazy'><div class='info'><b>{nome}</b><br>"
                f"<span class='mut'>{tx['votos'].format(v=v, t=tot)}</span></div></div>"
                for i, nome, v in ((d["antes"], tx["idioma_antes"], d["votos_antes"]), (d["novo"], tx["idioma_novo"], d["votos_novo"])))
            rot = next(r["rotulo"] for r in rk if r["id"] == d["novo"]).rsplit(" · ", 1)[0]
            cartoes += f"<div class='card'><div class='info nm'>{html.escape(rot)}</div><div class='niv'>{figs}</div></div>"
        idiomas = f"<section><h2>{tx['idiomas']}</h2><p>{tx['idiomas_txt']}</p><div class='nivs'>{cartoes}</div></section>"
    pedido = f"<h3>{tx['pedido_h']}</h3><div class='prompt'>{html.escape(dados['pedido'])}</div>" if dados.get("pedido") else ""

    local = ""
    locs = [r for r in validos if r["familia"] == "Local"]
    nuvs = [r for r in validos if r["familia"] != "Local"]
    if locs and nuvs and rod == 1:
        local = (f"<section><h2>{t['local']}</h2><p>"
                 + t["local_txt"].format(m=html.escape(locs[0]["rotulo"]), p=locs[0]["posicao"], n=len(validos), pn=nuvs[-1]["posicao"])
                 + "</p></section>")

    cab = (f"<span class='chip'>{RODADAS[lg]['chip'].format(n=rod, data=data)}</span>"
           + (f"<h2>{tx['titulo'].format(**extra)}</h2><p>{tx['intro']}</p>{pedido}" if rod > 1 else nota))
    cols = "".join(f"<th class='{'hide-m' if i > 5 else ''}'>{c}</th>" for i, c in enumerate(t["cols"]))
    if juizes:  # um placar por juiz do painel
        cab_v = f"<th class=''>{t['cols'][4]}</th>"
        cols = cols.replace(cab_v, f"<th>{tx['total']}</th>" + "".join(f"<th>{html.escape(j['rotulo'])}</th>" for j in juizes))
    if dois:  # os dois placares lado a lado
        cols = cols.replace(f">{t['cols'][5]}</th>", f">{tx.get('taxa', t['cols'][5])}</th>")
        cab_v = f"<th class=''>{t['cols'][4]}</th>"
        cols = cols.replace(cab_v, f"<th>{t['cols'][4]} · {dados['juiz'].split(':', 1)[1]}</th><th>{t['cols'][4]} · {dados['segundo_juiz'].split(':', 1)[1]}</th>")
    return f"""<div class="rodada" id="rodada{rod}">{cab}
<section><h2>{t['podio']}</h2><div class="podio">{podio}</div></section>
{idiomas}{niveis}{duelo if rod > 1 else ''}<section><h2>{t['ranking']}</h2><div class="tblw"><table class="tbl"><thead><tr>{cols}</tr></thead>
<tbody>{''.join(linhas)}</tbody></table></div></section>
<section><h2>{t['como']}</h2><ul class="como">{''.join(f'<li>{i}</li>' for i in itens)}</ul></section>
{local}{duelo if rod == 1 else ''}</div>"""


def no_acaso(votos):
    """Parte dos votos que o preferido de um par levaria se cada voto fosse no cara ou coroa (com poucos votos, bem mais que 50%)."""
    return sum(math.comb(votos, k) * max(k, votos - k) for k in range(votos + 1)) / 2 ** votos / votos


def bloco_bracos(lg, dados, tx, itens, data, pre, extra):
    """Rodada com o mesmo modelo em duas condições: sem pódio nem ranking, porque os modelos não se enfrentam."""
    t = TXT[lg]
    cartoes, linhas = "", ""
    for m, d in dados["bracos"]["modelos"].items():
        rs = [r for r in dados["ranking"] if r["modelo"] == m and r["valido"]]
        nome = html.escape(rs[0]["rotulo"].split(" · ")[0])
        votos = {"limpo": d["limpo"], "maquina": d["votos"] - d["limpo"]}
        filas = "".join(
            f"<div class='info'><b>{tx['braco_' + b]}</b> · <span class='mut'>{tx['votos'].format(v=votos[b], t=d['votos'])}</span></div><div class='tri'>"
            + "".join(f"<img src='{pre}png/{r['id']}.png' alt='{nome}, {tx['braco_' + b]}, {r['amostra']}' loading='lazy'>" for r in sorted(rs, key=lambda r: r["amostra"]) if r["braco"] == b)
            + "</div>" for b in ("maquina", "limpo"))
        cartoes += f"<div class='card'><div class='info nm'>{nome}</div>{filas}</div>"
        linhas += (f"<tr><td><b>{nome.replace('-', '&#8209;', 1)}</b></td><td>{votos['maquina']}/{d['votos']}</td><td>{votos['limpo']}/{d['votos']}</td>"
                   f"<td>{pct(sum(d['entre_condicoes']) / len(d['entre_condicoes']))}</td><td>{pct(sum(d['mesma_condicao']) / len(d['mesma_condicao'])) if d['mesma_condicao'] else '–'}</td></tr>")
    cols = "".join(f"<th>{c}</th>" for c in tx["bracos_cols"])
    por_par = [round(d["votos"] / len(d["entre_condicoes"])) for d in dados["bracos"]["modelos"].values()]
    acaso = sum(map(no_acaso, por_par)) / len(por_par)
    return f"""<div class="rodada" id="rodada{dados['rodada']}"><span class='chip'>{RODADAS[lg]['chip'].format(n=dados['rodada'], data=data)}</span><h2>{tx['titulo'].format(**extra)}</h2><p>{tx['intro']}</p>
<section><h2>{tx['bracos']}</h2><p>{tx['bracos_txt']}</p><div class="tblw"><table class="tbl"><thead><tr>{cols}</tr></thead><tbody>{linhas}</tbody></table></div><p class="mut">{tx['bracos_nota'].format(acaso=pct(acaso))}</p><div class="nivs">{cartoes}</div></section>
<section><h2>{t['como']}</h2><ul class="como">{''.join(f'<li>{i}</li>' for i in itens)}</ul></section></div>"""


def bloco_modelos(lg, dados, tx, itens, data, pre, extra):
    """Rodada com vários desenhos por modelo, todos contra todos: placar do modelo, e uma empresa contra a outra."""
    t = TXT[lg]
    seg = {r["id"]: r["segundos"] for r in dados["ranking"]}
    nb = lambda nome: html.escape(nome).replace("-", "&#8209;", 1)
    cartoes, linhas = "", ""
    for n, m in enumerate(dados["modelos"], 1):
        if not m["votos"]:
            continue
        nome = html.escape(m["rotulo"])
        tag = f"<span class='tag {m['familia']}'>{t['fam'][m['familia']]}</span>"
        tempos = [seg[d["id"]] for d in m["desenhos"]]
        linhas += (f"<tr><td><b>{n}</b></td><td><b>{nb(m['rotulo'])}</b><span class='hide-m'><br>{tag}</span></td><td>{m['vitorias']}/{m['votos']}</td>"
                   f"<td><div class='bar'><i style='width:{pct(m['taxa'])}'></i></div>{pct(m['taxa'])}</td>"
                   f"<td>{' · '.join(pct(d['vitorias'] / d['votos']) for d in m['desenhos'] if d['votos'])}</td><td class='hide-m'>{round(sum(tempos) / len(tempos))}{t['seg']}</td></tr>")
        cartoes += (f"<div class='card'><div class='info'><b class='nm'>{n}º · {nome}</b> <span class='mut'>{pct(m['taxa'])}</span></div><div class='tri'>"
                    + "".join(f"<div><img src='{pre}png/{d['id']}.png' alt='{nome}, {i}' loading='lazy'><small class='mut'>{tx['votos'].format(v=d['vitorias'], t=d['votos'])}</small></div>"
                              for i, d in enumerate(m["desenhos"], 1)) + "</div></div>")
    cols = "".join(f"<th{' class=hide-m' if i == 5 else ''}>{c}</th>" for i, c in enumerate(tx["modelos_cols"]))
    empresas, e = "", dados.get("empresas")
    if e:
        rot = {m["modelo"]: nb(m["rotulo"]) for m in dados["modelos"]}
        ordem = [m["modelo"] for m in dados["modelos"]]
        contra = sorted({c["contra"] for c in e["cruzamentos"]}, key=ordem.index)
        placar = {(c["modelo"], c["contra"]): f"{c['vitorias']}/{c['votos']}" for c in e["cruzamentos"]}
        corpo = "".join(f"<tr><td><b>{rot[m]}</b></td>" + "".join(f"<td>{placar.get((m, c), '–')}</td>" for c in contra) + "</tr>"
                        for m in ordem if any((m, c) in placar for c in contra))
        empresas = (f"<section><h2>{tx['empresas']}</h2><p>{tx['empresas_txt'].format(**extra)}</p><div class='tblw'><table class='tbl'><thead><tr><th>{tx['empresas_col']}</th>"
                    + "".join(f"<th>{rot[c]}</th>" for c in contra) + f"</tr></thead><tbody>{corpo}</tbody></table></div></section>")
    return f"""<div class="rodada" id="rodada{dados['rodada']}"><span class='chip'>{RODADAS[lg]['chip'].format(n=dados['rodada'], data=data)}</span><h2>{tx['titulo'].format(**extra)}</h2><p>{tx['intro'].format(**extra)}</p>
{empresas}<section><h2>{tx['modelos']}</h2><p>{tx['modelos_txt']}</p><div class="tblw"><table class="tbl"><thead><tr>{cols}</tr></thead><tbody>{linhas}</tbody></table></div><div class="nivs" style="margin-top:20px">{cartoes}</div></section>
<section><h2>{t['como']}</h2><ul class="como">{''.join(f'<li>{i}</li>' for i in itens)}</ul></section></div>"""


def r_duelo(lg, dados):
    rot = {c["id"]: c["rotulo"] for c in competidores()}
    return RODADAS[lg][str(dados["rodada"])]["duelo"].format(antes=html.escape(rot[dados["duelo_par"][0]]), novo=html.escape(rot[dados["duelo_par"][1]]))


def fechada(dados):
    return bool(dados.get("esforcos") or dados.get("bracos") or dados.get("modelos"))


def pagina(lg, rodadas, prompt, outubro):
    """rodadas: [(dados, data)], da mais nova para a mais antiga."""
    t = TXT[lg]
    pre = "" if lg == "pt" else "../"
    # número de modelos e galeria vêm da última rodada aberta; as fechadas (mesmos modelos, outro esforço) entram no fim da galeria
    aberta = next(d for d, _ in rodadas if not fechada(d))
    rk = aberta["ranking"]
    validos = [r for r in rk if r["valido"]]
    n = len([r for r in rk if r["rodou"]])
    fechados = [{**r, "rod": d["rodada"]} for d, _ in rodadas if fechada(d) for r in d["ranking"] if r["valido"]]
    blocos = "".join(bloco(lg, d, dt, outubro) for d, dt in rodadas)

    def img(r):
        return f"{pre}png/{r['id']}.png"

    gal = "".join(
        f"<div class='card'><img src='{img(r)}' alt='{html.escape(r['rotulo'])}' loading='lazy'><div class='info'>"
        + (f"<b>{r['posicao']}º</b> " if r["posicao"] else "") + html.escape(r["rotulo"])
        + (f" <span class='tag'>{RODADAS[lg]['chip'].split(' · ')[0].format(n=r['rod'])}</span>" if r.get("rod") else "") + "<br>"
        f"<a href='{pre}svgs/{r['id']}.svg'>{t['svg']}</a> · <a href='{pre}respostas/{r['id']}.txt'>{t['resposta']}</a></div></div>"
        for r in validos + fechados)

    langs = "".join(f"<a href='{(pre + ('' if l == 'pt' else l + '/')) or './'}' class='{'on' if l == lg else ''}'>{l.upper()}</a>"
                    for l in ("pt", "en", "es"))
    guia = "../guia/" + ("" if lg == "pt" else f"{lg}/")
    guia = ("../" if lg != "pt" else "") + guia
    return f"""<!doctype html><html lang="{t['lang']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{t['title']}</title>
<meta name="description" content="{html.escape(t['lead'].format(n=n))}">
<link rel="alternate" hreflang="pt-BR" href="https://inematds.github.io/arena-capivara/resultados/">
<link rel="alternate" hreflang="en" href="https://inematds.github.io/arena-capivara/resultados/en/">
<link rel="alternate" hreflang="es" href="https://inematds.github.io/arena-capivara/resultados/es/">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Sora:wght@700;800&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<nav><div class="wrap"><a class="logo" href="{guia}">🦫 Arena da Capivara</a><span class="mut">|</span>
<a class="inema" href="https://inema.club" target="_blank">INEMA.CLUB</a><span class="mut">-</span><a class="pro" href="https://inema.pro" target="_blank">PRO</a>
<span class="sp"></span><a class="sec" href="{guia}">{t['guia']}</a><span class="lang">{langs}</span>
<button id="tg" aria-label="tema">🌙</button></div></nav>
<header class="wrap"><h1>{t['h1']}</h1><p class="lead">{t['lead'].format(n=n)}</p>
<h3>{t['prompt']}</h3><div class="prompt">{html.escape(prompt)}</div></header>
<main class="wrap">
{blocos}
<section><h2>{t['galeria']}</h2><div class="gal">{gal}</div></section>
</main>
<footer class="wrap">{t['rodape']} <a href="https://github.com/inematds/arena-capivara">github.com/inematds/arena-capivara</a> · <a href="{guia}">{t['guia']}</a> · <a href="https://inema.club" target="_blank" style="color:var(--sky)">INEMA.CLUB</a></footer>
<script>
const tgBtn=document.getElementById('tg');
function aplicaTema(l){{document.body.classList.toggle('light',l);tgBtn.textContent=l?'☀️':'🌙'}}
try{{aplicaTema(localStorage.getItem('tema')==='light')}}catch(e){{}}
tgBtn.onclick=()=>{{const l=!document.body.classList.contains('light');aplicaTema(l);try{{localStorage.setItem('tema',l?'light':'dark')}}catch(e){{}}}};
</script></body></html>"""


def data_de(ids):
    return max(json.loads((RES / "respostas" / f"{i}.json").read_text())["data"][:10] for i in ids)


def linhas_de(arq):
    return arq.read_text().splitlines() if arq.exists() else []  # juiz que ainda não votou


def registro(arq, a, b):
    for linha in linhas_de(arq):
        j = json.loads(linha)
        if j["a"] == a and j["b"] == b and j["vencedor"]:
            return j


def veredito(arq, a, b):
    return (registro(arq, a, b) or {}).get("motivo")


def troca_de_lado(arq):
    """Em quantos pares o vencedor mudou quando os desenhos trocaram de lado."""
    v = {(j["a"], j["b"]): j["vencedor"] for j in map(json.loads, linhas_de(arq))}
    pares = [k for k in v if k[0] < k[1] and k[::-1] in v]
    return {"virou": sum(v[k] != v[k[::-1]] for k in pares), "pares": len(pares)}


def repetidos():
    """Quantos vereditos publicados na rodada 1 (nome dos modelos no arquivo) se repetiram na rodada 2, às cegas."""
    def ler(n):
        return {(j["a"], j["b"]): j["vencedor"] for j in map(json.loads, arquivo_rodada("julgamentos", n, "jsonl").read_text().splitlines())}
    r1, r2 = ler(1), ler(2)
    comuns = [k for k in r1 if k in r2]
    return {"ig": sum(r1[k] == r2[k] for k in comuns), "tot": len(comuns)}


def main():
    info = {c["id"]: c for c in competidores()}
    rodadas = []
    for n in range(ultima_rodada(), 0, -1):
        if not arquivo_rodada("ranking", n, "json").exists():
            print(f"[pula] rodada {n}: sem ranking")
            continue
        dados = json.loads(arquivo_rodada("ranking", n, "json").read_text())
        validos = [r["id"] for r in dados["ranking"] if r["valido"]]
        if n == 1:
            par, destino = (validos[0], validos[-1]), "duelo.png"
            data = data_de([r["id"] for r in dados["ranking"] if r["rodou"]])
        else:  # a versão anterior contra a nova
            novo = next((i for i in dados["novos"] if i in validos), validos[0])
            par = tuple(RODADAS["pt"][str(n)].get("par") or (info[novo].get("anterior", validos[-1]), novo))
            destino = f"duelo-rodada{n}.png"
            data = data_de(dados["novos"])
        origem = RES / "pares" / f"{par[0]}__{par[1]}.png"
        dados["sem_duelo"] = bool(dados.get("modelos")) or not origem.exists() or (n > 1 and not set(dados["novos"]) & set(validos))  # modelo novo sem SVG válido não tem confronto
        if not dados["sem_duelo"]:
            shutil.copy(origem, RES / destino)  # pares/ não vai pro git
        dados["duelo_par"] = par
        outro = next((c["prompt"] for c in da_rodada(n) if c.get("prompt")), None)
        if outro:
            dados["pedido"] = texto_pedido(outro)
        if painel(n):
            arqs = {j["rotulo"]: arquivo_rodada(f"painel-{j['id']}", n, "jsonl") for j in painel(n)}
            regs = [(r, registro(a, *par)) for r, a in arqs.items()]
            if not any(x for _, x in regs):  # confronto entre idiomas: os votos ficam à parte
                extras = {j["rotulo"]: arquivo_rodada(f"idioma-{j['id']}", n, "jsonl") for j in painel(n)}
                regs = [(r, registro(a, *par)) for r, a in extras.items() if a.exists()]
            dados["duelo_motivos"] = [(r, x["vencedor_lado"], x["motivo"]) for r, x in regs if x]
            trocas = [troca_de_lado(a) for a in arqs.values()]
            dados["troca"] = {k: sum(x[k] for x in trocas) for k in ("virou", "pares")}
            cg = [v for v in dados["claude_x_gpt"].values()]
            dados["extra"] = {"un": dados["unanimes"]["iguais"], "unp": dados["unanimes"]["pares"], "cg": cg[0]["pares"],
                              **{f"c{i}": v["claude"] for i, v in enumerate(cg, 1)}}
            if dados.get("empresas"):
                e = dados["empresas"]
                dados["extra"] |= {"ev": e["vitorias"], "et": e["votos"], "empresa": e["empresa"], "outra": e["outra"]}
            rodadas.append((dados, data))
            continue
        dados["duelo_motivo"] = veredito(arquivo_rodada("julgamentos", n, "jsonl"), *par)
        if n > 1 and "par" in RODADAS["pt"][str(n)]:  # confronto em que os juízes discordaram: os dois motivos
            dados["duelo_motivo2"] = veredito(arquivo_rodada("julgamentos-codex", n, "jsonl"), *par)
        dados["troca"] = troca_de_lado(arquivo_rodada("julgamentos", n, "jsonl"))
        rodadas.append((dados, data))
    prompt = texto_pedido()
    outubro = repetidos() if ultima_rodada() > 1 else None
    for lg in ("pt", "en", "es"):
        pasta = RES if lg == "pt" else RES / lg
        pasta.mkdir(exist_ok=True)
        rs = [(d, dt if lg == "en" else "/".join(reversed(dt.split("-")))) for d, dt in rodadas]
        (pasta / "index.html").write_text(pagina(lg, rs, prompt, outubro))
    print("resultados/index.html + en/ + es/ gerados")


if __name__ == "__main__":
    main()
