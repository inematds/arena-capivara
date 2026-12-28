# Arena da Capivara

[![Arena da Capivara](guia/assets/banner.jpg)](https://inematds.github.io/arena-capivara/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Qual IA desenha a melhor capivara de bicicleta? Pedimos o mesmo SVG a 23 modelos: 10 rodando no próprio computador (Ollama) e 13 pela assinatura do Claude e do ChatGPT (CLIs `claude` e `codex`). Nenhuma API paga. Um juiz cego comparou os desenhos dois a dois, nas duas ordens.

Inspirado no benchmark do pelicano de bicicleta de Simon Willison.

## 📖 Guia e resultado

- Guia (o que é, como rodar, como montar o seu benchmark): **https://inematds.github.io/arena-capivara/guia/**
- Resultado das três rodadas (ranking, galeria, código de cada SVG): **https://inematds.github.io/arena-capivara/resultados/**

## Rodada 3 (27/12/2026): GPT-6.2 Sol, GPT-6.3 Astra e Claude Fable 5.2

| # | Modelo | Juiz Claude Sonnet 5.5, de 42 | Juiz GPT-6 Luna, de 42 |
|---|---|---|---|
| **1** | **GPT-6.2 Sol** | **40** | **38** |
| 2 | Claude Opus 5.6 | 39 | 35 |
| 3 | Claude Fable 5.1 | 39 | 33 |
| **4** | **Claude Fable 5.2** | **33** | **25** |
| 5 | GPT-6.1 Sol | 32 | 37 |
| 6 | GPT-6 Astra | 32 | 34 |
| 7 | Claude Opus 5.5 | 30 | 29 |
| 8 | Qwen 3.8 27B (Ollama) | 27 | 25 |
| 9 | Claude Sonnet 5.5 | 26 | 25 |
| **10** | **GPT-6.3 Astra** | **26** | **42** |

A tabela mostra os 10 primeiros de 22 pela ordem do Sonnet; o número é de vitórias em 42 confrontos. Uma tentativa por modelo; os dois juízes julgaram às cegas. A posição segue o Claude Sonnet 5.5, como nas outras rodadas. Opus 5.6 e Fable 5.1 empataram. Os juízes concordaram em 400 dos 462 confrontos, mas discordaram do GPT-6.3 Astra: 10º lugar para um, 1º para o outro. Ainda não testados: Claude Sonnet 5.6, Claude Haiku 5.5, GPT-6.2 Astra, GPT-6.1 Terra, GPT-5.6 Luna e os modelos Gemini.

## Rodada 2 (27/12/2026): entra o Claude Opus 5.6

| # | Modelo | Venceu, de 36 | Taxa |
|---|---|---|---|
| 1 | Claude Fable 5.1 | 35 | 97% |
| **2** | **Claude Opus 5.6** | **34** | **94%** |
| 3 | GPT-6.1 Sol | 31 | 86% |
| 4 | GPT-6 Astra | 31 | 86% |
| 5 | Claude Opus 5.5 | 28 | 78% |
| 6 | Qwen 3.8 27B (Ollama) | 25 | 69% |

Uma tentativa do Opus 5.6 contra os 18 desenhos de outubro; as versões mais recentes das outras IAs não foram testadas. Entre o Fable 5.1 e o Opus 5.6 deu 1 a 1. Mesmo juiz da rodada 1 (Claude Sonnet 5.5, da mesma empresa dos dois primeiros), 342 confrontos. O segundo juiz (GPT-6 Luna) concordou em 91 dos 100 que refez e deu 33 de 36 ao Opus 5.6. A tabela mostra os 6 primeiros de 19; os dois juízes também têm desenho na disputa.

**Correção no método:** na rodada 1, o nome do arquivo entregue aos juízes trazia os dois modelos. Agora é neutro. Refeitos às cegas, 294 dos 306 vereditos de outubro se repetiram. A tabela da rodada 1, abaixo, fica como foi publicada.

## Rodada 1 (05/10/2026)

| # | Modelo | Onde roda | Vitórias |
|---|---|---|---|
| 1 | Claude Fable 5.1 | assinatura Claude | 97% |
| 2 | GPT-6.1 Sol | assinatura ChatGPT/Codex | 94% |
| 3 | GPT-6 Astra | assinatura ChatGPT/Codex | 91% |
| 4 | Claude Opus 5.5 | assinatura Claude | 82% |
| 5 | **Qwen 3.8 27B** | **no seu PC** | 74% |
| 6 | GPT-5.5 | assinatura ChatGPT/Codex | 71% |
| 7 | Claude Sonnet 5.5 | assinatura Claude | 65% |

Tabela completa (18 modelos com SVG válido; o Command R 35B não entregou) na [página de resultados](https://inematds.github.io/arena-capivara/resultados/). Juiz: Claude Sonnet 5.5, 306 confrontos. Segundo juiz (GPT-6 Luna) concordou em 92% dos 64 que refez. Lado esquerdo venceu 49,7% (sem viés de posição). Uma tentativa por modelo: é uma foto, não uma sentença.

## Rodar no seu PC

```bash
pip install cairosvg pillow
git clone https://github.com/inematds/arena-capivara && cd arena-capivara
# edite arena/modelos.json com os modelos que você tem
python3 arena/gerar.py           # pede o desenho a cada modelo
python3 arena/renderizar.py      # SVG -> PNG + confrontos A|B
python3 arena/julgar.py          # juiz cego (Claude Sonnet 5.5 pela assinatura)
python3 arena/julgar.py --juiz codex --modelo gpt-6-luna --amostra 60   # 2º juiz
python3 arena/ranking.py --tabela
python3 arena/galeria.py         # resultados/index.html (+ en/ es/)
```

Os confrontos (`resultados/pares/`) não vão para o repositório; o `renderizar.py` recria.

Modelo novo: acrescente em `arena/modelos.json` com `"rodada": 4` e rode os mesmos passos. Cada rodada tem os seus arquivos; as anteriores não mudam.

Projeto irmão, da mesma palestra: [Tríade Letal](https://inematds.github.io/triade-letal/guia/), quando um agente de IA pode vazar seus dados.

Licença MIT · [INEMA.CLUB](https://inema.club)
