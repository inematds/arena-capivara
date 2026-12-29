# Capybara Arena

[![Capybara Arena](guia/assets/banner-en.jpg)](https://inematds.github.io/arena-capivara/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Which AI draws the best capybara riding a bicycle? We asked 26 models for the same SVG: 10 running on our own computer (Ollama) and 16 through Claude and ChatGPT subscriptions (`claude` and `codex` CLIs). No paid API. AI judges compared the drawings two at a time, in both orders and without seeing the model names.

Inspired by Simon Willison's pelican-riding-a-bicycle benchmark.

## 📖 Guide and results

- Guide (what it is, how to run it, how to build your own benchmark): **https://inematds.github.io/arena-capivara/guia/en/**
- Results of all eight rounds (ranking, gallery, code for each SVG): **https://inematds.github.io/arena-capivara/resultados/en/**

## Round 8 (December 29, 2026): Claude vs. Codex, both without rules

| Model, on high | Votes against the other models | Rate | Each drawing |
|---|---|---|---|
| Claude Opus 5.6 | 199/216 | 92% | 88% · 93% · 96% |
| Claude Fable 5.2 | 156/216 | 72% | 85% · 67% · 65% |
| Claude Sonnet 5.6 | 189/288 | 66% | 67% · 61% · 69% |
| GPT-6.2 Sol | 104/216 | 48% | 61% · 39% · 44% |
| GPT-6.3 Astra | 70/216 | 32% | 29% · 36% · 32% |
| GPT-6 Luna | 2/288 | 1% | 0% · 1% · 1% |

| Claude's votes against | GPT-6.2 Sol | GPT-6.3 Astra | GPT-6 Luna |
|---|---|---|---|
| Claude Opus 5.6 | 29/36 | 36/36 | 54/54 |
| Claude Fable 5.2 | 31/36 | 36/36 | 54/54 |
| Claude Sonnet 5.6 | 38/54 | 50/54 | 72/72 |

Six models, three new drawings each, without the user's rules, skills and plugins on either side. Claude got 400 of 432 votes against the GPT models and came out ahead in all nine matchups between models, according to the judges from both companies. **By the criterion recorded before generating, the lead holds up in this test:** only 8 of the 48,620 possible splits of the drawings gave a difference at least as large as the one observed. What mattered most was whether the animal looked like a capybara: in the 122 votes where Astra lost to Claude, 71 reasons mention a "bear", and 68 praise its finish even while voting against it. This applies to this prompt and these six models, and it doesn't measure how much the rules mattered before. The 840 votes, each with its reason, are in `resultados/painel-*-rodada8.jsonl`.

## Round 7 (December 29, 2026): Codex with and without the user's rules

| Model, at high | With the rules | Clean |
|---|---|---|
| GPT-6.3 Astra | 44/54 | 10/54 |
| GPT-6.2 Sol | 15/54 | 39/54 |
| GPT-6 Luna | 6/72 | 66/72 |

In rounds 1 to 6, Claude drew without personal settings, but Codex also received the rules (`AGENTS.md`), the skills and the plugins of whoever runs the arena. Here, each model made three drawings each way, and they only faced each other within the same model. **No consistent effect could be seen:** without the rules, Luna and Sol did better and Astra did worse. By the criterion recorded before generating, this does not count as a change (p = 0.36). It also does not prove that the rules don't matter: with three drawings each way, the test can only detect large effects. Three of the nine drawings with the rules read personal instruction files before drawing, and one of them saw its own drawing and fixed it. The earlier tables remain as they were published. The 300 votes, with reasons, are in `resultados/painel-*-rodada7.jsonl`.

## Round 6 (December 29, 2026): the same test, with the prompt in English

| Model | Low: place and votes | High: place and votes | Low, Portuguese × English | High, Portuguese × English |
|---|---|---|---|---|
| Claude Opus 5.6 | 1st, 49/54 | 2nd, 47/54 | 2 × 4 | 1 × 5 |
| Claude Fable 5.2 | 6th, 26/54 | 3rd, 47/54 | 6 × 0 | 4 × 2 |
| Claude Sonnet 5.6 | 5th, 45/72 | 4th, 59/72 | 5 × 3 | 4 × 4 |
| GPT-6.2 Sol | 8th, 20/54 | 7th, 26/54 | 0 × 6 | 1 × 5 |
| GPT-6.3 Astra | 10th, 12/54 | 9th, 17/54 | 1 × 5 | 5 × 1 |
| GPT-6 Luna | 12th, 0/72 | 11th, 12/72 | 5 × 3 | 8 × 0 |

The six models from Round 5, this time with the prompt in English, in a separate contest of 12 drawings. The last two columns are the head-to-head of the same model, at the same effort level, between the two languages: 42 votes for Portuguese and 38 for English, with no clear difference overall. Same four judges and same question, without seeing the model, effort level, or language; none voted on a matchup involving a drawing by its own model. It's one drawing per model, effort level, and language, so the difference could be luck. All 440 votes, with reasons, are in `resultados/painel-*-rodada6.jsonl` and `resultados/idioma-*-rodada6.jsonl`.

## Round 5 (December 29, 2026): low vs. high

| Model | Low: rank and votes | High: rank and votes | Head-to-head, low × high | Time, low and high |
|---|---|---|---|---|
| Claude Fable 5.2 | 6th, 32/54 | 1st, 54/54 | 0 × 6 | 16 s, 43 s |
| Claude Opus 5.6 | 3rd, 42/54 | 2nd, 45/54 | 3 × 3 | 21 s, 27 s |
| Claude Sonnet 5.6 | 5th, 47/72 | 4th, 55/72 | 3 × 5 | 8 s, 12 s |
| GPT-6.3 Astra | 11th, 5/54 | 7th, 26/54 | 0 × 6 | 97 s, 147 s |
| GPT-6.2 Sol | 9th, 16/54 | 8th, 18/54 | 3 × 3 | 26 s, 47 s |
| GPT-6 Luna | 12th, 4/72 | 10th, 16/72 | 0 × 8 | 20 s, 44 s |

A separate contest with only 12 new drawings: six models, once at each effort level. In total votes, high came out ahead for all six; head-to-head, Opus 5.6 and GPT-6.2 Sol tied. Same four judges as in Round 4, without seeing the model names, and none voted on a matchup involving a drawing by its own model: that's why there are 72 votes for Sonnet and Luna and 54 for the others. There's only one drawing per effort level, so the difference could be luck. The request was for GPT-6.2 Luna, which isn't available on the subscription; GPT-6 Luna took its place. All 360 votes, with reasons, are in `resultados/painel-*-rodada5.jsonl`.

## Round 4 (December 28, 2026): four judges

| # | Model | Total | Judge Fable 5.2 | Judge Astra 6.3 | Judge Opus 5.6 | Judge Sol 6.2 |
|---|---|---|---|---|---|---|
| 1 | Claude Fable 5.1 | 179/184 | 44/46 | 45/46 | 46/46 | 44/46 |
| 2 | Claude Opus 5.6 | 133/138 | 45/46 | 43/46 | – | 45/46 |
| 3 | Claude Fable 5.2 | 118/138 | – | 37/46 | 43/46 | 38/46 |
| 4 | GPT-6.1 Sol | 156/184 | 40/46 | 41/46 | 39/46 | 36/46 |
| 5 | Claude Sonnet 5.6 | 152/184 | 37/46 | 32/46 | 43/46 | 40/46 |
| 6 | Claude Opus 5.5 | 147/184 | 38/46 | 36/46 | 39/46 | 34/46 |
| 7 | GPT-6.2 Astra | 147/184 | 36/46 | 40/46 | 33/46 | 38/46 |
| 8 | Qwen 3.8 27B (Ollama) | 131/184 | 34/46 | 33/46 | 34/46 | 30/46 |
| 9 | GPT-6 Astra | 128/184 | 36/46 | 33/46 | 31/46 | 28/46 |
| 10 | Claude Sonnet 5.5 | 126/184 | 32/46 | 27/46 | 34/46 | 33/46 |

Fable 5.1 × Opus 5.6: They are effectively tied: counting only the three judges that voted on both and the same opponents, each one won 130 of 132. The order comes from the overall percentage. Votes won by the top 10 of 25 drawings; "–" marks the judge's own drawing. Each pair was shown in both orders, without the model names. Compared with round 3, both the judges and the question changed, and the question now looks first at whether it is a capybara: GPT-6.2 Sol went from 1st to 12th, and GPT-6.3 Astra finished 16th. One attempt per model. The 2,208 votes, each with its reason, are in `resultados/painel-*-rodada4.jsonl`. Not yet tested: GPT-6.1 Terra, GPT-5.6 Luna, and the Gemini models.

## Round 3 (2026-12-27): GPT-6.2 Sol, GPT-6.3 Astra and Claude Fable 5.2

| # | Model | Judge Claude Sonnet 5.5, out of 42 | Judge GPT-6 Luna, out of 42 |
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

The table shows the top 10 of 22 in Sonnet's order; the number is wins out of 42 matchups. One attempt per model; both judges judged blind. The ranking follows Claude Sonnet 5.5, as in the other rounds. Opus 5.6 and Fable 5.1 tied. The judges agreed on 400 of the 462 matchups, but disagreed on GPT-6.3 Astra: 10th place for one, 1st for the other. Not yet tested: Claude Sonnet 5.6, Claude Haiku 5.5, GPT-6.2 Astra, GPT-6.1 Terra, GPT-5.6 Luna and the Gemini models.

## Round 2 (2026-12-27): Claude Opus 5.6 joins

| # | Model | Won, out of 36 | Rate |
|---|---|---|---|
| 1 | Claude Fable 5.1 | 35 | 97% |
| **2** | **Claude Opus 5.6** | **34** | **94%** |
| 3 | GPT-6.1 Sol | 31 | 86% |
| 4 | GPT-6 Astra | 31 | 86% |
| 5 | Claude Opus 5.5 | 28 | 78% |
| 6 | Qwen 3.8 27B (Ollama) | 25 | 69% |

One attempt by Opus 5.6 against the 18 drawings from October; the latest versions of the other AIs were not tested. Fable 5.1 and Opus 5.6 split 1 to 1. Same judge as in round 1 (Claude Sonnet 5.5, from the same company as the top two), 342 matchups. The second judge (GPT-6 Luna) agreed on 91 of the 100 it redid and gave Opus 5.6 33 of 36. The table shows the top 6 of 19; both judges also have a drawing in the competition.

**Method correction:** in round 1, the name of the file handed to the judges included both models. It is now neutral. When redone blind, 294 of the 306 October verdicts came out the same. The round 1 table, below, remains as published.

## Round 1 (2026-10-05)

| # | Model | Runs on | Wins |
|---|---|---|---|
| 1 | Claude Fable 5.1 | Claude subscription | 97% |
| 2 | GPT-6.1 Sol | ChatGPT/Codex subscription | 94% |
| 3 | GPT-6 Astra | ChatGPT/Codex subscription | 91% |
| 4 | Claude Opus 5.5 | Claude subscription | 82% |
| 5 | **Qwen 3.8 27B** | **your own PC** | 74% |
| 6 | GPT-5.5 | ChatGPT/Codex subscription | 71% |
| 7 | Claude Sonnet 5.5 | Claude subscription | 65% |

Full table (18 models with a valid SVG; Command R 35B did not deliver one) on the [results page](https://inematds.github.io/arena-capivara/resultados/en/). Judge: Claude Sonnet 5.5, 306 matchups. A second judge (GPT-6 Luna) agreed on 92% of the 64 it redid. The left side won 49.7% (no position bias). One attempt per model: a snapshot, not a verdict. The prompt and the judge question are in Portuguese.

## Run it on your PC

```bash
pip install cairosvg pillow
git clone https://github.com/inematds/arena-capivara && cd arena-capivara
# edit arena/modelos.json with the models you have
python3 arena/gerar.py           # asks each model for the drawing
python3 arena/renderizar.py      # SVG -> PNG + A|B matchups
python3 arena/julgar.py          # panel of blind judges (juizes field in modelos.json)
python3 arena/ranking.py --tabela
python3 arena/galeria.py         # resultados/index.html (+ en/ es/)
```

First, install `claude` and `codex` and sign in to your account on both: the judges use both of them. The clone already comes with the published drawings and votes, and what already exists is not redone. For a test of your own, use new ids and a new round.

The matchup images (`resultados/pares/`) are not in the repository; `renderizar.py` recreates them.

New model: add it to `arena/modelos.json` with `"rodada": 9` and run the same steps. Each round has its own files; previous ones don't change.

To compare effort levels, put `"esforco": "low"` or `"high"` on each drawing and the round number in `"fechadas"`: it becomes a separate contest, like Round 5, and doesn't affect the others. For example, the same model with two IDs:

```
{"id": "meu-modelo-low",  "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · low",  "familia": "Anthropic", "rodada": 9, "esforco": "low"},
{"id": "meu-modelo-high", "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · high", "familia": "Anthropic", "rodada": 9, "esforco": "high"}

"fechadas": [5, 6, 7, 8, 9]
```

To compare languages, write the prompt in `arena/prompt-en.txt` and give each drawing `"prompt": "en"` and, in `"anterior"`, the id of the drawing made in Portuguese. After the normal judging and before the ranking, `python3 arena/julgar.py --rodada 9 --idioma` runs the matchups between languages.

For multiple attempts per model, as in round 8, register each drawing with its own id, the same `"modelo"` and `"amostra": 1`, `2`, `3`, and put the round number in `"fechadas"`. The scoreboard is shown by model, adding up that model's drawings. If there are models from both Anthropic and OpenAI, the matchup between the two companies is shown as well. The page uses a default text for a new round. To write your own, edit `arena/textos-rodadas.json`.

To run Codex without your rules, skills and plugins, add `"braco": "limpo"` to the drawing's line in `arena/modelos.json` (it uses the login saved in `auth.json`, in the Codex folder). To compare the two setups, as in round 7, register at least two drawings with `"braco": "maquina"` and two with `"braco": "limpo"` for each model, all with new ids and numbered in `"amostra"`. Then add the new round number to both lists: `"fechadas": [5, 6, 7, 8, 9]` and `"mesmo_modelo": [7, 9]`. Before judging, run `python3 arena/renderizar.py --rodada 9` and check that each model has at least two valid drawings for each setup; if any are missing, register one more and generate again.

The judges are listed in `modelos.json`, in the `juizes` field: today there are four, two from Claude and two from GPT. To use other judges, register a panel with your round number (for example, `"9"`) and leave the round 4 one as it is. No judge votes on its own drawing. The judges run through a Claude or Codex subscription: an Ollama model can draw, but it can't judge.

Sister project from the same talk: [Lethal Trifecta](https://inematds.github.io/triade-letal/guia/en/), when an AI agent can leak your data.

MIT license · [INEMA.CLUB](https://inema.club)
