# Arena da Capivara

[![Arena da Capivara](guia/assets/banner.jpg)](https://inematds.github.io/arena-capivara/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

Qual IA desenha a melhor capivara de bicicleta? Pedimos o mesmo SVG a 26 modelos: 10 rodando no próprio computador (Ollama) e 16 pela assinatura do Claude e do ChatGPT (CLIs `claude` e `codex`). Nenhuma API paga. Juízes de IA compararam os desenhos dois a dois, nas duas ordens e sem ver o nome dos modelos.

Inspirado no benchmark do pelicano de bicicleta de Simon Willison.

## 📖 Guia e resultado

- Guia (o que é, como rodar, como montar o seu benchmark): **https://inematds.github.io/arena-capivara/guia/**
- Resultado das oito rodadas (ranking, galeria, código de cada SVG): **https://inematds.github.io/arena-capivara/resultados/**

## Rodada 8 (29/12/2026): Claude contra Codex, os dois sem regras

| Modelo, no high | Votos contra os outros modelos | Taxa | Cada desenho |
|---|---|---|---|
| Claude Opus 5.6 | 199/216 | 92% | 88% · 93% · 96% |
| Claude Fable 5.2 | 156/216 | 72% | 85% · 67% · 65% |
| Claude Sonnet 5.6 | 189/288 | 66% | 67% · 61% · 69% |
| GPT-6.2 Sol | 104/216 | 48% | 61% · 39% · 44% |
| GPT-6.3 Astra | 70/216 | 32% | 29% · 36% · 32% |
| GPT-6 Luna | 2/288 | 1% | 0% · 1% · 1% |

| Votos do Claude contra | GPT-6.2 Sol | GPT-6.3 Astra | GPT-6 Luna |
|---|---|---|---|
| Claude Opus 5.6 | 29/36 | 36/36 | 54/54 |
| Claude Fable 5.2 | 31/36 | 36/36 | 54/54 |
| Claude Sonnet 5.6 | 38/54 | 50/54 | 72/72 |

Seis modelos, três desenhos novos cada, sem as regras, skills e plugins do usuário em nenhum dos lados. O Claude levou 400 de 432 votos contra os GPT e ficou à frente nos nove confrontos entre modelos, para os juízes das duas empresas. **Pelo critério gravado antes de gerar, a vantagem se confirma neste teste:** só 8 das 48.620 divisões possíveis dos desenhos deram diferença igual ou maior. O que mais pesou foi o animal parecer uma capivara: nos 122 votos em que o Astra perdeu para o Claude, 71 motivos falam em "urso", e 68 elogiam o acabamento dele mesmo votando contra. Vale para este pedido e estes seis modelos, e não mede quanto as regras pesaram antes. Os 840 votos, com motivo, estão em `resultados/painel-*-rodada8.jsonl`.

## Rodada 7 (29/12/2026): o Codex com e sem as regras do usuário

| Modelo, no high | Com as regras | Limpo |
|---|---|---|
| GPT-6.3 Astra | 44/54 | 10/54 |
| GPT-6.2 Sol | 15/54 | 39/54 |
| GPT-6 Luna | 6/72 | 66/72 |

Nas rodadas 1 a 6, o Claude desenhou sem configuração pessoal, mas o Codex recebia junto as regras (`AGENTS.md`), as skills e os plugins de quem roda a arena. Aqui, cada modelo fez três desenhos de cada jeito, e eles só se enfrentaram dentro do mesmo modelo. **Não deu para ver um efeito consistente:** sem as regras, o Luna e o Sol foram melhor e o Astra foi pior. Pelo critério gravado antes de gerar, isso não conta como mudança (p = 0,36). Também não prova que as regras não pesam: com três desenhos de cada jeito, o teste só enxerga efeitos grandes. Três dos nove desenhos com as regras leram arquivos pessoais de instruções antes de desenhar, e um deles viu o próprio desenho e corrigiu. As tabelas anteriores ficam como foram publicadas. Os 300 votos, com motivo, estão em `resultados/painel-*-rodada7.jsonl`.

## Rodada 6 (29/12/2026): o mesmo teste, com o pedido em inglês

| Modelo | Low: posição e votos | High: posição e votos | Low, português × inglês | High, português × inglês |
|---|---|---|---|---|
| Claude Opus 5.6 | 1º, 49/54 | 2º, 47/54 | 2 × 4 | 1 × 5 |
| Claude Fable 5.2 | 6º, 26/54 | 3º, 47/54 | 6 × 0 | 4 × 2 |
| Claude Sonnet 5.6 | 5º, 45/72 | 4º, 59/72 | 5 × 3 | 4 × 4 |
| GPT-6.2 Sol | 8º, 20/54 | 7º, 26/54 | 0 × 6 | 1 × 5 |
| GPT-6.3 Astra | 10º, 12/54 | 9º, 17/54 | 1 × 5 | 5 × 1 |
| GPT-6 Luna | 12º, 0/72 | 11º, 12/72 | 5 × 3 | 8 × 0 |

Os seis modelos da rodada 5, agora com o pedido em inglês, numa disputa separada de 12 desenhos. As duas últimas colunas são o confronto do mesmo modelo, no mesmo esforço, entre os dois idiomas: 42 votos para o português e 38 para o inglês, sem diferença clara no conjunto. Mesmos quatro juízes e mesma pergunta, sem ver modelo, esforço nem idioma; nenhum votou em confronto com desenho do próprio modelo. É um desenho por modelo, esforço e idioma, então a diferença pode ser sorte. Os 440 votos, com motivo, estão em `resultados/painel-*-rodada6.jsonl` e `resultados/idioma-*-rodada6.jsonl`.

## Rodada 5 (29/12/2026): low contra high

| Modelo | Low: posição e votos | High: posição e votos | Direto, low × high | Tempo, low e high |
|---|---|---|---|---|
| Claude Fable 5.2 | 6º, 32/54 | 1º, 54/54 | 0 × 6 | 16 s, 43 s |
| Claude Opus 5.6 | 3º, 42/54 | 2º, 45/54 | 3 × 3 | 21 s, 27 s |
| Claude Sonnet 5.6 | 5º, 47/72 | 4º, 55/72 | 3 × 5 | 8 s, 12 s |
| GPT-6.3 Astra | 11º, 5/54 | 7º, 26/54 | 0 × 6 | 97 s, 147 s |
| GPT-6.2 Sol | 9º, 16/54 | 8º, 18/54 | 3 × 3 | 26 s, 47 s |
| GPT-6 Luna | 12º, 4/72 | 10º, 16/72 | 0 × 8 | 20 s, 44 s |

Disputa separada, só com 12 desenhos novos: seis modelos, uma vez em cada esforço. No total de votos, o high ficou à frente nos seis; no confronto direto, o Opus 5.6 e o GPT-6.2 Sol empataram. Mesmos quatro juízes da rodada 4, sem ver o nome dos modelos, e nenhum votou em confronto com desenho do próprio modelo: por isso são 72 votos para o Sonnet e o Luna e 54 para os outros. É um desenho por esforço, então a diferença pode ser sorte. O pedido era o GPT-6.2 Luna, que não está disponível na assinatura; entrou o GPT-6 Luna. Os 360 votos, com motivo, estão em `resultados/painel-*-rodada5.jsonl`.

## Rodada 4 (28/12/2026): quatro juízes

| # | Modelo | Total | Juiz Fable 5.2 | Juiz Astra 6.3 | Juiz Opus 5.6 | Juiz Sol 6.2 |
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

Fable 5.1 × Opus 5.6: É empate técnico: contando só os três juízes que votaram nos dois e os mesmos adversários, cada um venceu 130 de 132. A ordem vem da porcentagem total. Votos vencidos pelos 10 primeiros de 25 desenhos; "–" é o próprio desenho do juiz. Cada par foi visto nas duas ordens, sem o nome dos modelos. Em relação à rodada 3 mudaram os juízes e a pergunta, que agora olha primeiro se é uma capivara: o GPT-6.2 Sol foi de 1º para 12º e o GPT-6.3 Astra ficou em 16º. Uma tentativa por modelo. Os 2.208 votos, com motivo, estão em `resultados/painel-*-rodada4.jsonl`. Ainda não testados: GPT-6.1 Terra, GPT-5.6 Luna e os modelos Gemini.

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
python3 arena/julgar.py          # painel de juízes às cegas (campo juizes de modelos.json)
python3 arena/ranking.py --tabela
python3 arena/galeria.py         # resultados/index.html (+ en/ es/)
```

Antes, instale o `claude` e o `codex` e entre na sua conta nos dois: os juízes usam ambos. O clone já traz os desenhos e os votos publicados, e o que já existe não é refeito. Para um teste seu, use ids novos e uma rodada nova.

Os confrontos (`resultados/pares/`) não vão para o repositório; o `renderizar.py` recria.

Modelo novo: acrescente em `arena/modelos.json` com `"rodada": 9` e rode os mesmos passos. Cada rodada tem os seus arquivos; as anteriores não mudam.

Para comparar esforços, ponha `"esforco": "low"` ou `"high"` em cada desenho e o número da rodada em `"fechadas"`: ela vira uma disputa separada, como a rodada 5, e não mexe nas outras. Por exemplo, o mesmo modelo com dois ids:

```
{"id": "meu-modelo-low",  "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · low",  "familia": "Anthropic", "rodada": 9, "esforco": "low"},
{"id": "meu-modelo-high", "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · high", "familia": "Anthropic", "rodada": 9, "esforco": "high"}

"fechadas": [5, 6, 7, 8, 9]
```

Para comparar idiomas, escreva o pedido em `arena/prompt-en.txt` e ponha em cada desenho `"prompt": "en"` e, em `"anterior"`, o id do desenho feito em português. Depois do julgamento normal e antes do ranking, `python3 arena/julgar.py --rodada 9 --idioma` faz os confrontos entre os idiomas.

Para várias tentativas por modelo, como na rodada 8, cadastre cada desenho com um id próprio, o mesmo `"modelo"` e `"amostra": 1`, `2`, `3`, e ponha o número da rodada em `"fechadas"`. O placar sai por modelo, somando os desenhos dele. Se houver modelos da Anthropic e da OpenAI, sai também o confronto entre as duas. A página usa um texto padrão para a rodada nova. Para escrever o seu, edite `arena/textos-rodadas.json`.

Para rodar o Codex sem as suas regras, skills e plugins, ponha `"braco": "limpo"` na linha do desenho em `arena/modelos.json` (ele usa o login gravado em `auth.json`, na pasta do Codex). Para comparar os dois jeitos, como na rodada 7, cadastre para cada modelo pelo menos dois desenhos com `"braco": "maquina"` e dois com `"braco": "limpo"`, todos com ids novos e numerados em `"amostra"`. Depois, acrescente o número da rodada nova às duas listas: `"fechadas": [5, 6, 7, 8, 9]` e `"mesmo_modelo": [7, 9]`. Antes de julgar, rode `python3 arena/renderizar.py --rodada 9` e confira se cada modelo ficou com pelo menos dois desenhos válidos de cada jeito; se faltar, cadastre mais um e gere de novo.

Os juízes estão em `modelos.json`, no campo `juizes`: hoje são quatro, dois do Claude e dois do GPT. Para usar outros juízes, cadastre um painel com o número da sua rodada (por exemplo, `"9"`) e deixe o da rodada 4 como está. Nenhum juiz vota no próprio desenho. Os juízes rodam pela assinatura do Claude ou do Codex: um modelo do Ollama pode desenhar, mas não julgar.

Projeto irmão, da mesma palestra: [Tríade Letal](https://inematds.github.io/triade-letal/guia/), quando um agente de IA pode vazar seus dados.

Licença MIT · [INEMA.CLUB](https://inema.club)
