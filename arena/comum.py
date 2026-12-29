"""Funções compartilhadas da Arena da Capivara."""
import json
import os
import re
import subprocess
import tempfile
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARENA = RAIZ / "arena"
RES = RAIZ / "resultados"
OLLAMA = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")


def competidores(filtro=None):
    dados = json.loads((ARENA / "modelos.json").read_text())["competidores"]
    if filtro:
        dados = [c for c in dados if c["id"] in filtro]
    return dados


def da_rodada(rodada):
    """Quem disputa a rodada. Rodada fechada ("fechadas" em modelos.json): só os desenhos dela, e eles não entram nas outras."""
    fechadas = json.loads((ARENA / "modelos.json").read_text()).get("fechadas", [])
    if rodada in fechadas:
        return [c for c in competidores() if c.get("rodada", 1) == rodada]
    return [c for c in competidores() if c.get("rodada", 1) <= rodada and c.get("rodada", 1) not in fechadas]


def so_mesmo_modelo(rodada):
    """Rodada em "mesmo_modelo" (modelos.json): só há confronto entre desenhos do mesmo modelo."""
    return rodada in json.loads((ARENA / "modelos.json").read_text()).get("mesmo_modelo", [])


def varias_tentativas(rodada):
    """Rodada com mais de um desenho por modelo ("amostra") e todos contra todos: o placar é do modelo, não do desenho."""
    return not so_mesmo_modelo(rodada) and any(c.get("amostra") for c in da_rodada(rodada))


def do_juiz(juiz):
    """Os desenhos feitos pelo modelo do próprio juiz, em qualquer esforço: neles ele não vota."""
    return {c["id"] for c in competidores() if c["modelo"] == juiz["modelo"]}


def texto_pedido(idioma=None):
    """O pedido do desenho: arena/prompt.txt, ou arena/prompt-<idioma>.txt para quem tem "prompt" em modelos.json."""
    return (ARENA / (f"prompt-{idioma}.txt" if idioma else "prompt.txt")).read_text().strip()


def pares_de_idioma(rodada):
    """(desenho anterior, desenho novo): mesmo modelo e esforço, pedido em outro idioma."""
    return [(c["anterior"], c["id"]) for c in da_rodada(rodada) if c.get("prompt") and c.get("anterior")]


def painel(rodada):
    """Os juízes do painel desta rodada. Sem painel próprio, vale o último cadastrado; as rodadas 1 a 3 não têm."""
    todos = json.loads((ARENA / "modelos.json").read_text()).get("juizes", {})
    antes = [int(n) for n in todos if n.isdigit() and int(n) <= rodada]
    return todos[str(max(antes))] if antes else []


def ultima_rodada():
    return max(c.get("rodada", 1) for c in competidores())


def arquivo_rodada(nome, rodada, ext):
    """Um arquivo por rodada: a 1 fica sem sufixo; as outras, <nome>-rodada<N>."""
    return RES / (f"{nome}.{ext}" if rodada == 1 else f"{nome}-rodada{rodada}.{ext}")


def extrair_svg(texto):
    """Tira <think>, cercas de código e devolve só o primeiro <svg>...</svg> (ou None)."""
    if not texto:
        return None
    texto = re.sub(r"<think>[\s\S]*?</think>", "", texto)
    m = re.search(r"<svg[\s\S]*?</svg>", texto, re.IGNORECASE)
    return m.group(0) if m else None


def rodar_ollama(modelo, prompt, timeout=900):
    corpo = json.dumps({
        "model": modelo, "prompt": prompt, "stream": False,
        "keep_alive": 0,  # descarrega ao terminar: um modelo grande por vez
        "options": {"num_predict": 8192, "temperature": 0.7},
    }).encode()
    req = urllib.request.Request(f"{OLLAMA}/api/generate", data=corpo,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read())["response"]


def rodar_claude(modelo, prompt, timeout=600, ferramentas="", imagem=None, esforco=None,
                 sistema="Você é um assistente."):
    """claude -p limpo: sem hooks, plugins, MCP nem skills do usuário. Usa a assinatura logada."""
    cmd = ["claude", "-p", prompt, "--model", modelo,
           "--setting-sources", "", "--strict-mcp-config", "--disable-slash-commands",
           "--no-session-persistence", "--system-prompt", sistema,
           "--tools", ferramentas]
    if esforco:
        cmd += ["--effort", esforco]
    if ferramentas:
        cmd += ["--allowedTools", ferramentas]
    with tempfile.TemporaryDirectory() as tmp:
        cwd = Path(imagem).parent if imagem else tmp
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout,
                           cwd=cwd, stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        raise RuntimeError(f"claude saiu {r.returncode}: {r.stderr[-400:]}")
    return r.stdout


def casa_codex_limpa():
    """Uma pasta do Codex sem as regras (AGENTS.md), skills, plugins, hooks e config.toml do usuário. O login é um link para o de sempre."""
    origem = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
    casa = Path.home() / ".cache" / "arena-capivara" / "codex-limpo"  # o Codex recusa pasta dentro de /tmp
    casa.mkdir(parents=True, exist_ok=True)
    login = casa / "auth.json"
    if not login.is_symlink() or login.resolve() != (origem / "auth.json").resolve():
        login.unlink(missing_ok=True)
        login.symlink_to((origem / "auth.json").resolve())
    return casa


def rodar_codex(modelo, prompt, timeout=900, imagem=None, esforco="medium", limpo=False):
    """codex exec pela assinatura, só leitura, última mensagem em arquivo.

    limpo=False: o Codex como está na máquina, com o AGENTS.md e as skills do usuário (rodadas 1 a 6 e os juízes).
    limpo=True: sem nada do usuário, como o rodar_claude."""
    with tempfile.TemporaryDirectory() as tmp:
        saida = Path(tmp) / "ultima.txt"
        cmd = ["codex", "exec", "-m", modelo, "-s", "read-only", "--skip-git-repo-check",
               "-c", f"model_reasoning_effort={esforco}", "-o", str(saida)]
        env = None
        if limpo:
            cmd += ["-c", "skills.include_instructions=false", "--disable", "apps", "--disable", "plugins"]
            env = {**os.environ, "CODEX_HOME": str(casa_codex_limpa())}
        if imagem:
            cmd += ["-i", str(imagem)]
        cmd.append("-")
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                           timeout=timeout, cwd=tmp, env=env)
        if r.returncode != 0 or not saida.exists():
            raise RuntimeError(f"codex saiu {r.returncode}: {r.stderr[-400:]}")
        return saida.read_text()


def rodar(comp, prompt, **kw):
    motor = comp["motor"]
    if motor == "ollama":
        return rodar_ollama(comp["modelo"], prompt)
    if motor == "claude":
        return rodar_claude(comp["modelo"], prompt, **kw)
    if motor == "codex":
        return rodar_codex(comp["modelo"], prompt, **kw)
    raise ValueError(f"motor desconhecido: {motor}")
