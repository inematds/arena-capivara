# Canal — arena-capivara (só acrescentar; nunca reescrever)

Conhecimento do projeto que a compactação perde: fatos descobertos, aprendizados, glossário, armadilhas, onde estão as coisas.
Não é estado da tarefa (isso vai em state/plan/progress). Preencha cedo — o hook avisa na faixa 1 (~50% do contexto).

Formato: `- AAAA-MM-DD HH:MM · fato|aprendizado|glossário|armadilha · texto`


## 05/10/2026 18:20
- claude -p limpo: `--setting-sources "" --strict-mcp-config --disable-slash-commands --system-prompt ... --tools ""` (~450 tokens de entrada). `--bare` NÃO serve: pula keychain → "Not logged in".
- cairosvg instalado é antigo: sem `url_fetcher`. Sanitizo href (só data:/#) antes do render.
- Capa da tríade sem --cena saiu "trio gótico"; com --cena explícita ficou certa.
- Tradução dos guias: corpo em scratchpad (montar.py + traduz.sh via codex gpt-6-luna).

## 05/10/2026 19:00 — fechamento
- Tudo publicado. Corpos dos guias e scripts de montagem/tradução ficaram no scratchpad da sessão (montar.py, traduz.sh, preencher_arena.py); o guia publicado é a fonte agora.
- duelo da página de resultados = resultados/duelo.png (copiado pelo galeria.py); resultados/pares/ fora do git.
- Portal: outra sessão publicava ao mesmo tempo; esperei o publica.sh dela terminar (kill -0 no PID) antes de editar.

## 27/12/2026 — Rodada 2 (só o Opus 5.6)
- Pedido do Nei: nova análise com o Opus 5.6, manter a anterior, republicar, fazer vídeo e pôr o resultado em eventos.inema.pro/capacidades-ia/ sem tirar o atual ("pode ter duas linhas" = Opus 5.5 e Opus 5.6).
- Leitura adotada: o Opus 5.6 entra como UM competidor novo; os outros 18 desenhos são os de outubro. Uma tentativa, a primeira vale.
- `modelos.json` ganhou `"rodada": 2`; `ranking.py` grava `ranking.json` (rodada 1, congelada, tem de sair idêntica) e `ranking-rodada2.json`. `julgar.py --so <id>` julga só os pares do modelo novo. NUNCA usar `gerar.py --refazer`.
- Juiz: Sonnet 5.5 (o mesmo); 2º juiz GPT-6 Luna nos mesmos 36.
- capacidades-ia fica em ~/projetos/inemaeventos (editar só o PT, `scripts/translate.py`, `npm run update:header`; não commitar `shared/catalogo.json`; revisor antes do push).
- Vídeos do kit já feitos em 26/12: ~/projetos/output/arena-capivara-ev-20261226 (16:9, x3 item 5705) e arena-capivara-short-20261226; o vídeo novo é sobre o resultado do Opus 5.6.
- **O juiz não era cego (achado 27/12):** `julgar.py` passava o arquivo `<modelo-a>__<modelo-b>.png` ao juiz (Sonnet pelo nome no pedido; Luna recebe o caminho do `-i`). Corrigido: cópia `confronto.png`. Não cego, o Opus 5.6 deu 36/36 (Sonnet) e 35/36 (Luna); às cegas, 34/36 e 33/36. Só o cego vale; os não cegos ficaram fora do repo.
- Em curso: os 306 (Sonnet) e os 64 (Luna) de outubro rejulgados às cegas → base da rodada 2 inteira. A rodada 1 fica como publicada, com nota datada.
- Depois: um arquivo por rodada (`julgamentos-rodada2.jsonl`), galeria com os dois blocos, guia/README PT/EN/ES, capacidades-ia (revisor), vídeo via continua.
- **27/12, 22h50: publicado.** Rodada 2 às cegas: Fable 5.1 35/36, Opus 5.6 34/36, Opus 5.5 28/36; Sonnet repetiu 294/306 vereditos de outubro. Arena e capacidades-ia no ar (PT/EN/ES). Vídeo: `~/projetos/explicavideos/textos/EV-arena-opus56/CONTINUAR.md`, continua `arena-opus56-video`.

## 27/12/2026, 23h50 — Rodada 3 (Fable 5.2, GPT-6.3 Astra, GPT-6.2 Sol)
- Pedido do Nei: "vc pode testar com o fable 5.2 e astra 6.3 sol 6.2; veja o que ainda não foi testado".
- `julgar.py --rodada 3` herda os vereditos cegos da rodada 2 e julga só os pares novos (Sonnet: 120). O Luna refez TODOS os 462, então há dois rankings completos.
- Sonnet /42: Sol 6.2 40 · Opus 5.6 39 · Fable 5.1 39 · Fable 5.2 33 · Astra 6.3 26 (10º). Luna /42: Astra 6.3 42 · Sol 6.2 38 · Sol 6.1 37 · Opus 5.6 35 · Fable 5.1 33 · Fable 5.2 25. Sonnet diz que o animal do Astra "parece um urso". Publicar sempre os dois.
- Não testados pela assinatura: Sonnet 5.6, Haiku 5.5, GPT-6.2 Astra, GPT-6.1 Terra, GPT-5.6 Luna; Gemini 4 (via `agy`, arena não tem motor). gpt-6.2-luna e gpt-6.3-sol não existem na conta.
- Vídeo da rodada 2 (x3 item 5882) diz "Fable 5.1 segue em 1º": vale só para a rodada 2.
- **23h59: rodada 3 publicada e aprovada** (arena 9, capacidades-ia 10). Pergunta aberta ao Nei: refazer o vídeo da rodada 2 com a 3? rodar Sonnet 5.6, Haiku 5.5 e Astra 6.2? (padrão: não)

## 28/12/2026 — Rodada 4 (painel de quatro juízes)
- Nei: "vamos usar o 5.2 low e o astra 6.3 low, sempre usaremos os melhores para avaliar, e também o segundo opus 5.6 e o sol 6.2". Juízes em `modelos.json` → `juizes.4`; `julgar.py --painel <id>` (um arquivo por juiz: `painel-<id>-rodada4.jsonl`), pergunta nova (capivara primeiro, acabamento por último), ninguém vota no próprio desenho (552 de 600 cada).
- Entraram Sonnet 5.6, Haiku 5.5, GPT-6.2 Astra: 25 desenhos. Rodadas 1–3 congeladas (comparar com `ranking*.json` do git).
- Posição: votos dos quatro somados; ELO desempata. Vídeo da rodada 2 ainda na fila (x3 8007) e desatualizado; Nei ainda não respondeu sobre ele.
- 28/12 01:20: a sessão caiu; Fable e Opus completos (552), Astra 352 e Sol 290. Religados como systemd arena-r4-gpt-6-3-astra e arena-r4-gpt-6-2-sol. Falta depois: ranking, textos (PT/EN/ES), guia/README, capacidades-ia, revisor, push.
- Nei, 28/12: o vídeo da rodada 2 "sai como está e depois podemos fazer outros". Não segurar nem refazer agora.
- 28/12: outra sessão pôs a tabela #revisor-completo na capacidades-ia (3ac0726a). Nei: "tem ter a referencia de onde veio os dados" → link da fonte na rodada 4. Em inglês, data por extenso (October 5, 2026).
- 28/12: rodada 4 pronta localmente, não publicada. Correções da revisão em state.md; o comando que as aplicava foi negado na permissão: perguntar ao Nei antes de refazer.

## 29/12/2026 — Rodada 7: o Codex da arena roda com as regras do Nei (critério gravado ANTES de gerar)
- Nei perguntou se rodar direto no Codex não daria resultado diferente. Achado: `rodar_claude` roda limpo; `rodar_codex` recebe o `AGENTS.md` global (~23 mil caracteres), a lista de skills e os plugins. Conferido em 20 sessões; em 2 (Luna high rodada 5, Sol high EN rodada 6) o modelo ainda leu o `CLAUDE.md` e memórias antes de desenhar. Nei, 29/12: "sim, faça isso".
- Desenho: Astra 6.3, Sol 6.2 e Luna 6, em high, pedido em português; "como está nesta máquina" × "limpo" (`braco`), 3 desenhos de cada = 18, intercalados. Confronto só dentro do mesmo modelo, nas duas ordens: 90 confrontos, 300 votos. Mesmos quatro juízes das rodadas 4 a 6, sem mudar nada neles; ninguém vota no próprio modelo.
- Medida: parte dos votos do limpo nos 9 pares limpo × máquina de cada modelo; média dos três modelos. Acaso: todas as divisões possíveis dos 6 desenhos em 3 + 3 (20 por modelo, 8.000 no total), usando também os pares do mesmo lado.
- **"Mudou" = mesma direção nos três modelos E p < 0,05 (dois lados) no teste dos 8.000.** Fora disso: "não deu para ver diferença", que não é "não muda". Resultado por modelo é só descrição (com 3 + 3, o menor p possível é 0,10).
- Geração refeita só por erro do motor, igual nos dois lados. Desenho que ler arquivos do usuário fica e é anotado.
- Rodadas 1 a 6 não são refeitas nem alteradas por causa disso; no máximo, nota datada.
- 29/12, gerados 18/18 sem erro do motor (anotado antes de haver placar). Limpo: 0 de 9 usou ferramenta. Com regras: 3 de 9 usaram, e os três leram o `CLAUDE.md` e memórias (`sol-maquina-1`, `sol-maquina-2`, `astra-maquina-2`). O `astra-maquina-2` ainda renderizou o SVG, viu a imagem e ajustou; o `sol-maquina-1` renderizou só para validar. Todos ficam na disputa, como previsto no critério.
- O limpo continua com o terminal ligado (só leitura); não usou, mas poderia. O Claude da arena roda sem ferramenta nenhuma.
- 29/12, placar da rodada 7 (limpo × com regras): Astra 10 × 44, Sol 39 × 15, Luna 66 × 6. Direções diferentes, p = 0,36: **pelo critério, não deu para ver diferença consistente**. Nada de rodadas anteriores é refeito. Mesmo jeito, mesmo modelo: o preferido leva 72 a 85% dos votos, ou seja, a sorte pesa muito com 1 desenho por modelo.
- 29/12: Nei pediu a rodada 7 no guia, "comparando esta nova etapa". Bloco no topo de #rodada (PT/EN/ES): com regras × limpo e rodadas 1 a 6 × 7. Revisor: EN 9 aprovado; PT 7, 7, 8 e ES 9, 7, 8 reprovados na última por um caso raro do código (rodada incompleta), corrigido e testado em 4 variantes. 3ª reprovação: parado antes do push, à espera do Nei.
- 29/12: Nei aprovou publicar o guia como está ("sim, publica o guia como está"). Publicado em `b71f1ef`; PT/EN/ES e as 3 imagens conferidos no ar. A última correção (rodada incompleta) não passou por nova revisão.

## 29/12/2026 — Rodada 8: Claude contra Codex, os dois sem regras (critério gravado ANTES de gerar)
- Nei, 29/12: "sim, corrige a frase e faz a rodada 8" (Claude contra Codex, os dois sem regras, pelo menos 3 desenhos por modelo).
- Desenho: os seis modelos das rodadas 5 e 6 (Fable 5.2, Opus 5.6, Sonnet 5.6 × Astra 6.3, Sol 6.2, Luna 6), high, pedido em português, 3 desenhos novos de cada = 18, intercalados. Codex limpo (`braco: limpo`, só no Codex; o Claude da arena já roda sem regras: conferido hoje nos três modelos). Não reaproveita os limpos da rodada 7, porque o placar deles já é conhecido.
- Todos contra todos, nas duas ordens: 153 pares, 306 confrontos, 840 votos. São precisos também os pares da mesma empresa: sem eles não dá para medir o acaso. Mesmos quatro juízes das rodadas 4 a 7, no modo de sempre (os juízes Codex com as regras); ninguém vota no próprio modelo.
- Medida: parte dos votos do Claude nos 81 pares Claude × GPT (cada par pesa igual). Acaso: as 48.620 divisões dos 18 desenhos em 9 + 9.
- **"A vantagem se confirma" = a mesma empresa na frente nos 9 confrontos modelo × modelo, para os juízes das duas empresas, E p < 0,05 (dois lados).** Fora disso: "não se confirma por este critério".
- Alcance: vale para estes seis modelos neste pedido, não para as empresas em geral. Com 3 modelos de cada lado, três modelos quaisquer sairiam todos na frente em 10% dos sorteios.
- Simulação do critério (1.000 sorteios por caso): sem diferença, 4% de falso alarme; vantagem média, acha 30%; grande, 80%; do tamanho das rodadas 5 e 6, 99%. "Não se confirma" não quer dizer "não existe".
- A ordem entre os seis modelos é descrição. Comparar com as rodadas 5 e 6 também é descrição: aqui não há Codex com regras, então a rodada não mede quanto as regras pesaram.
- Geração refeita só por erro do motor, igual nos dois lados. SVG inválido sem erro do motor fica fora dos confrontos e é contado na página. Uso de ferramenta pelo Codex é anotado (o limpo ainda tem o terminal só de leitura; o Claude não tem nenhuma).
- 29/12, gerados 18/18 sem erro do motor (anotado antes de haver placar). Codex: 9 sessões conferidas, nenhuma com as regras do Nei e nenhuma usou ferramenta.
- 29/12, placar da rodada 8: Claude 400 de 432 votos contra os GPT (93%), à frente nos 9 confrontos entre modelos e para os juízes das duas empresas (OpenAI 199/216, Anthropic 201/216); 8 de 48.620 divisões iguais ou maiores (p = 0,00016). **Pelo critério, a vantagem se confirma.** Por modelo: Opus 92%, Fable 72%, Sonnet 66%, Sol 48%, Astra 32%, Luna 1%. Nos 122 votos em que o Astra perdeu para o Claude, 71 motivos citam "urso" e 68 elogiam o acabamento dele (a 1ª contagem, 45, estava errada: o revisor achou): a pergunta (animal antes do acabamento) pesa muito.
- 29/12: a nota da rodada 7 dizia que 50% seria empate; corrigida para o valor do acaso (uns 65%), em `206ca4a`.
- 29/12: rodada 8 publicada (página, READMEs e guia, PT/EN/ES), aprovada pelo revisor na 3ª passada. Um teste meu rodou por engano dentro do projeto e foi limpo antes de qualquer commit.
