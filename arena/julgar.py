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

from comum import RES, arquivo_rodada, competidores, rodar_claude, rodar_codex, ultima_rodada

PERGUNTA = """A imagem mostra dois desenhos lado a lado, marcados A (esquerda) e B (direita).
Os dois tentam ilustrar "uma capivara andando de bicicleta".
Escolha o que ilustra melhor isso: a capivara é reconhecível? a bicicleta é reconhecível?
ela está de fato andando na bicicleta? o conjunto é bem resolvido?
Responda SOMENTE com JSON, sem mais nada: {"vencedor": "A" ou "B", "motivo": "uma frase em português"}"""

trava = threading.Lock()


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


def julgar(par, juiz, modelo, saida):
    a, b = par.stem.split("__")
    for tentativa in range(2):
        try:
            # O arquivo do par tem o nome dos dois modelos: o juiz recebe uma cópia com nome neutro.
            with tempfile.TemporaryDirectory() as tmp:
                neutra = Path(tmp) / "confronto.png"
                shutil.copy(par, neutra)
                if juiz == "claude":
                    pedido = f"Leia a imagem {neutra.name} (use a ferramenta Read).\n\n{PERGUNTA}"
                    texto = rodar_claude(modelo, pedido, ferramentas="Read", imagem=neutra)
                else:
                    texto = rodar_codex(modelo, PERGUNTA, imagem=neutra, esforco="low")
        except Exception as e:
            texto = f"ERRO {e}"
        v, motivo = ler_veredito(texto)
        if v:
            break
    reg = {"a": a, "b": b, "juiz": f"{juiz}:{modelo}", "data": dt.date.today().isoformat(), "cego": True, "vencedor_lado": v,
           "vencedor": {"A": a, "B": b}.get(v), "motivo": motivo,
           "bruto": None if v else (texto or "")[-300:]}
    with trava, open(saida, "a") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    print(f"{a} x {b}: {v or 'SEM VEREDITO'}", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--juiz", default="claude", choices=["claude", "codex"])
    ap.add_argument("--modelo", default=None)
    ap.add_argument("--amostra", type=int, default=0, help="julga só N confrontos sorteados")
    ap.add_argument("--rodada", type=int, default=ultima_rodada(), help="padrão: a mais nova de modelos.json")
    ap.add_argument("--paralelo", type=int, default=4)
    a = ap.parse_args()
    modelo = a.modelo or ("claude-sonnet-5-5" if a.juiz == "claude" else "gpt-6-luna")
    saida = arquivo_rodada("julgamentos" if a.juiz == "claude" else f"julgamentos-{a.juiz}", a.rodada, "jsonl")
    dentro = {c["id"] for c in competidores() if c.get("rodada", 1) <= a.rodada}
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
