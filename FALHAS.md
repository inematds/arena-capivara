# Falhas

| data | o que quebrou | menor correção | tipo |
|---|---|---|---|
| 2026-12-29 | `renderizar.py` travava em clone novo (sem `resultados/pares/`) e a galeria travava em rodada fechada sem texto próprio | criar a pasta no início; o que faltar no texto da rodada vem do "padrao" | infra |
| 2026-12-27 | O juiz não era cego: o arquivo entregue a ele se chamava `<modelo-a>__<modelo-b>.png` (o Sonnet lia o nome no pedido e o Luna recebia o caminho). Com o nome, o Opus 5.6 fez 36 de 36; às cegas, 34 de 36 | `julgar.py` copia o par para uma pasta temporária como `confronto.png`; rodada 2 julgada às cegas e nota datada na rodada 1 (294 de 306 vereditos se repetiram) | infra |
