# Estado — atualizado 2026-12-29

## Funciona
- Rodadas 1 a 8 publicadas na arena (PT/EN/ES); em eventos.inema.pro/capacidades-ia, 1 a 6.
- Rodada 4: painel Fable 5.2, Astra 6.3, Opus 5.6, Sol 6.2 (low). Fable 5.1 e Opus 5.6 em empate técnico no topo.
- Rodada 5 (29/12), pedida pelo Nei: 6 modelos no low e no high, disputa fechada de 12 desenhos, 360 votos, mesmos quatro juízes. Fable 5.2 high 54/54. GPT-6.2 Luna não existe na assinatura: entrou o GPT-6 Luna.
- Rodada 6 (29/12), pedida pelo Nei: a rodada 5 com o pedido em inglês. Opus 5.6 low 1º e high 2º. Português × inglês, mesmo modelo: 42 a 38 (sem diferença clara).
- Rodada 7 (29/12), pedida pelo Nei: Codex com e sem as regras dele (Astra 6.3, Sol 6.2, Luna 6, high, 3 desenhos de cada, 300 votos). Limpo × com regras: 10×44, 39×15, 66×6. Direções diferentes, p = 0,36: sem efeito consistente. Rodadas anteriores não foram refeitas.
- Rodada 8 (29/12), pedida pelo Nei: Claude contra Codex, os dois sem regras, 6 modelos, high, 3 desenhos de cada, 840 votos. Claude 400/432; vantagem confirmada pelo critério gravado antes. Placar por modelo automático quando há `"amostra"` em rodada fechada.
- Vídeo da rodada 2 na fila do lives4; Nei: "sai como está e depois podemos fazer outros".

## Falta
- Não medido: o quanto a pergunta aos juízes (animal antes do acabamento) decide o placar; e se as regras prejudicam o Codex contra o Claude.
- Nada obrigatório. Não testados: GPT-6.1 Terra, GPT-5.6 Luna, Gemini 4.

## Modelo novo
`modelos.json` com "rodada": 9 (e painel "9" se mudarem os juízes; "esforco" por desenho e "fechadas" para disputa separada) → gerar, renderizar, julgar, ranking, galeria. Texto próprio opcional em `arena/textos-rodadas.json`.
