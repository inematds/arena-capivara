# Estado — atualizado 2026-12-29

## Funciona
- Rodadas 1 a 7 publicadas na arena (PT/EN/ES); em eventos.inema.pro/capacidades-ia, 1 a 6.
- Rodada 4: painel Fable 5.2, Astra 6.3, Opus 5.6, Sol 6.2 (low). Fable 5.1 e Opus 5.6 em empate técnico no topo.
- Rodada 5 (29/12), pedida pelo Nei: 6 modelos no low e no high, disputa fechada de 12 desenhos, 360 votos, mesmos quatro juízes. Fable 5.2 high 54/54. GPT-6.2 Luna não existe na assinatura: entrou o GPT-6 Luna.
- Rodada 6 (29/12), pedida pelo Nei: a rodada 5 com o pedido em inglês. Opus 5.6 low 1º e high 2º. Português × inglês, mesmo modelo: 42 a 38 (sem diferença clara).
- Rodada 7 (29/12), pedida pelo Nei: Codex com e sem as regras dele (Astra 6.3, Sol 6.2, Luna 6, high, 3 desenhos de cada, 300 votos). Limpo × com regras: 10×44, 39×15, 66×6. Direções diferentes, p = 0,36: sem efeito consistente. Rodadas anteriores não foram refeitas.
- Vídeo da rodada 2 na fila do lives4; Nei: "sai como está e depois podemos fazer outros".

## Falta
- Decidir com o Nei: rodadas novas com o Codex limpo (`"braco": "limpo"`) e 3 desenhos por modelo.
- Nada obrigatório. Não testados: GPT-6.1 Terra, GPT-5.6 Luna, Gemini 4.

## Modelo novo
`modelos.json` com "rodada": 8 (e painel "8" se mudarem os juízes; "esforco" por desenho e "fechadas" para disputa separada) → gerar, renderizar, julgar, ranking, galeria. Texto próprio opcional em `arena/textos-rodadas.json`.
