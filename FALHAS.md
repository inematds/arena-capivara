# Falhas

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-29 | Simulação da rodada 9 rodou dentro do projeto de verdade: faltou exportar a variável da pasta de teste, o `cd` falhou e o script seguiu | `set -eu` e parar se a pasta atual for a do projeto; limpo antes de qualquer commit | infra |
| 2026-12-29 | `galeria.py` travava se um juiz do painel ainda não tinha votado (arquivo ausente) | arquivo ausente conta como sem votos (`linhas_de`) | infra |
| 2026-12-29 | A nota da rodada 7 dizia que, na parte dos votos do preferido, "50% seria empate"; com 6 ou 8 votos por par, o acaso sozinho já dá uns 65%, e a sorte entre desenhos parecia maior do que é | a página calcula o valor do acaso (`no_acaso` em `galeria.py`) e o mostra ao lado | prompt |
| 2026-12-29 | A arena rodava o Claude limpo e o Codex com o AGENTS.md, as skills e os plugins do usuário; em 5 de 29 desenhos o modelo leu arquivos pessoais e em 1 viu e corrigiu o próprio desenho | `rodar_codex(limpo=True)`: CODEX_HOME próprio, só com link para o login; na arena, `"braco": "limpo"` | infra |
| 2026-12-29 | `renderizar.py` travava em clone novo (sem `resultados/pares/`) e a galeria travava em rodada fechada sem texto próprio | criar a pasta no início; o que faltar no texto da rodada vem do "padrao" | infra |
| 2026-12-27 | O juiz não era cego: o arquivo entregue a ele se chamava `<modelo-a>__<modelo-b>.png` (o Sonnet lia o nome no pedido e o Luna recebia o caminho). Com o nome, o Opus 5.6 fez 36 de 36; às cegas, 34 de 36 | `julgar.py` copia o par para uma pasta temporária como `confronto.png`; rodada 2 julgada às cegas e nota datada na rodada 1 (294 de 306 vereditos se repetiram) | infra |
