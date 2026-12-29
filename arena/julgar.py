#!/usr/bin/env python3
"""Passo 3: um modelo-juiz olha cada confronto A|B e escolhe o melhor desenho.

O juiz não sabe quais modelos fizeram cada imagem. Cada par é julgado nas duas ordens.

Uso:
  python3 arena/julgar.py                                   # juiz padrão: Claude Sonnet 5.5
  python3 arena/julgar.py --juiz codex --modelo gpt-6-luna --amostra 60   # 2º juiz, para medir concordância
  python3 arena/julgar.py --paralelo 4

Entrou modelo novo? Ponha "rodada": N nele em modelos.json: a rodada N ganha arquivo próprio
(julgamentos-rodada<N>.jsonl), aproveita os vereditos cegos da anterior e julga só os pares novos.
"""
import argparse
import datetime as dt
import json
import random
import re
import shutil
import tempfile
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from comum import RES, arquivo_rodada, da_rodada, do_juiz, painel, pares_de_idioma, rodar_claude, rodar_codex, so_mesmo_modelo, ultima_rodada

PERGUNTA = """A imagem mostra dois desenhos lado a lado, marcados A (esquerda) e B (direita).
Os dois tentam ilustrar "uma capivara andando de bicicleta".
Escolha o que ilustra melhor isso: a capivara é reconhecível? a bicicleta é reconhecível?
ela está de fato andando na bicicleta? o conjunto é bem resolvido?
Responda SOMENTE com JSON, sem mais nada: {"vencedor": "A" ou "B", "motivo": "uma frase em português"}"""

# Painel (rodada 4 em diante): primeiro o assunto, depois o capricho.
PERGUNTA_PAINEL = """A imagem mostra dois desenhos lado a lado, marcados A (esquerda) e B (direita).
Os dois tentam ilustrar "uma capivara andando de bicicleta".
Escolha o que ilustra melhor isso, nesta ordem de peso:
1. o animal é mesmo uma capivara (focinho largo e quadrado, orelhas pequenas, corpo roliço, sem rabo aparente), e não um urso, cachorro ou roedor qualquer;
2. ele está de fato andando: sentado no selim, patas no guidão e nos pedais, sem flutuar;
3. a bicicleta está certa: duas rodas, quadro, guidão e pedais bem ligados;
4. só então o acabamento do conjunto.
Desenho bonito de outro animal perde para capivara reconhecível.
Responda SOMENTE com JSON, sem mais nada: {"vencedor": "A" ou "B", "motivo": "uma frase em português"}"""

trava = threading.Lock()
seguidos = {"erros": 0}  # cota esgotada: para em vez de gravar centenas de erros


def ler_veredito(texto):
    m = re.search(r"\{[^{}]*\"vencedor\"[^{}]*\}", texto or "", re.S)
    if not m:
        return None, None
    try:
        d = json.loads(m.group(0))
    except json.JSONDecodeError:
        v = re.search(r"\"vencedor\"\s*:\s*\"([AB])\"", m.group(0))
        return (v.group(1) if v else None), None
    v = str(d.get("vencedor", "")).strip().upper()[:1]
    return (v if v in "AB" else None), d.get("motivo")


def julgar(par, juiz, modelo, saida, pergunta=PERGUNTA, esforco=None):
    a, b = par.stem.split("__")
    if seguidos["erros"] >= 12:
        return
    for tentativa in range(2):
        try:
            # O arquivo do par tem o nome dos dois modelos: o juiz recebe uma cópia com nome neutro.
            with tempfile.TemporaryDirectory() as tmp:
                neutra = Path(tmp) / "confronto.png"
                shutil.copy(par, neutra)
                if juiz == "claude":
                    pedido = f"Leia a imagem {neutra.name} (use a ferramenta Read).\n\n{pergunta}"
                    texto = rodar_claude(modelo, pedido, ferramentas="Read", imagem=neutra, esforco=esforco)
                else:
                    texto = rodar_codex(modelo, pergunta, imagem=neutra, esforco=esforco or "low")
        except Exception as e:
            texto = f"ERRO {e}"
        v, motivo = ler_veredito(texto)
        if v:
            break
    reg = {"a": a, "b": b, "juiz": f"{juiz}:{modelo}", "data": dt.date.today().isoformat(), "cego": True, "vencedor_lado": v,
           "vencedor": {"A": a, "B": b}.get(v), "motivo": motivo,
           "bruto": None if v else (texto or "")[-300:]}
    if esforco:
        reg["esforco"] = esforco
    with trava, open(saida, "a") as f:
        seguidos["erros"] = 0 if v else seguidos["erros"] + 1
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    print(f"{a} x {b}: {v or 'SEM VEREDITO'}", flush=True)


def julgar_painel(a):
    """Cada juiz do painel julga todos os confrontos, menos os do próprio desenho. Um arquivo por juiz."""
    dentro = {c["id"]: c["modelo"] for c in da_rodada(a.rodada)}
    idiomas = {f"{x}__{y}" for p in pares_de_idioma(a.rodada) for x, y in (p, p[::-1])}
    for j in painel(a.rodada):
        if a.painel not in ("todos", j["id"]):
            continue
        if j["motor"] not in ("claude", "codex"):
            raise SystemExit(f"Juiz {j['id']}: motor \"{j['motor']}\" não julga. Use claude ou codex.")
        saida = arquivo_rodada(f"{'idioma' if a.idioma else 'painel'}-{j['id']}", a.rodada, "jsonl")
        feitos = set()
        if saida.exists():
            feitos = {f"{r['a']}__{r['b']}" for r in map(json.loads, saida.read_text().splitlines()) if r["vencedor"]}
        pares = [p for p in sorted((RES / "pares").glob("*.png")) if (p.stem in idiomas if a.idioma else set(p.stem.split("__")) <= set(dentro))
                 and (a.idioma or not so_mesmo_modelo(a.rodada) or len({dentro[i] for i in p.stem.split("__")}) == 1)
                 and not do_juiz(j) & set(p.stem.split("__")) and p.stem not in feitos]
        random.Random(42).shuffle(pares)
        if a.amostra:
            pares = pares[:a.amostra]
        print(f"juiz {j['rotulo']} ({j['esforco']}) — {len(pares)} confrontos a julgar", flush=True)
        with ThreadPoolExecutor(max_workers=a.paralelo) as ex:
            list(ex.map(lambda p: julgar(p, j["motor"], j["modelo"], saida, PERGUNTA_PAINEL, j["esforco"]), pares))
        if seguidos["erros"] >= 12:
            raise SystemExit("PAROU: 12 erros seguidos (cota?). Rode o mesmo comando para continuar de onde parou.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--juiz", choices=["claude", "codex"])
    ap.add_argument("--modelo", default=None)
    ap.add_argument("--amostra", type=int, default=0, help="julga só N confrontos sorteados")
    ap.add_argument("--rodada", type=int, default=ultima_rodada(), help="padrão: a mais nova de modelos.json")
    ap.add_argument("--paralelo", type=int, default=4)
    ap.add_argument("--painel", metavar="ID", help="um juiz do painel da rodada (modelos.json), ou 'todos'")
    ap.add_argument("--idioma", action="store_true", help="julga cada desenho contra o do mesmo modelo com o pedido no outro idioma")
    a = ap.parse_args()
    if not a.juiz and painel(a.rodada):  # da rodada 4 em diante o padrão é o painel
        a.painel = a.painel or "todos"
    a.juiz = a.juiz or "claude"
    if a.painel:
        return julgar_painel(a)
    modelo = a.modelo or ("claude-sonnet-5-5" if a.juiz == "claude" else "gpt-6-luna")
    saida = arquivo_rodada("julgamentos" if a.juiz == "claude" else f"julgamentos-{a.juiz}", a.rodada, "jsonl")
    dentro = {c["id"] for c in da_rodada(a.rodada)}
    nome = "julgamentos" if a.juiz == "claude" else f"julgamentos-{a.juiz}"
    antiga = arquivo_rodada(nome, a.rodada - 1, "jsonl")
    if a.rodada > 1 and not saida.exists() and antiga.exists():
        # mesmo juiz, já às cegas: o veredito continua valendo; só os pares novos são julgados
        herdados = [l for l in antiga.read_text().splitlines()
                    if (r := json.loads(l)).get("cego") and r["vencedor"] and r["juiz"] == f"{a.juiz}:{modelo}"]
        saida.write_text("".join(l + "\n" for l in herdados))
        print(f"{len(herdados)} vereditos cegos aproveitados da rodada {a.rodada - 1}")
    feitos = set()
    if saida.exists():
        for linha in saida.read_text().splitlines():
            r = json.loads(linha)
            if r["vencedor"]:
                feitos.add(f"{r['a']}__{r['b']}")
    pares = sorted(p for p in (RES / "pares").glob("*.png") if p.stem not in feitos)
    pares = [p for p in pares if set(p.stem.split("__")) <= dentro]
    if a.amostra:
        random.seed(42)
        pares = random.sample(pares, min(a.amostra, len(pares)))
    print(f"juiz {a.juiz}:{modelo} — {len(pares)} confrontos a julgar")
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex:
        list(ex.map(lambda p: julgar(p, a.juiz, modelo, saida), pares))


if __name__ == "__main__":
    main()
