# Arena del Capibara

[![Arena del Capibara](guia/assets/banner-es.jpg)](https://inematds.github.io/arena-capivara/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

¿Qué IA dibuja el mejor capibara en bicicleta? Pedimos el mismo SVG a 26 modelos: 10 ejecutándose en la propia computadora (Ollama) y 16 mediante la suscripción de Claude y de ChatGPT (CLIs `claude` y `codex`). Ninguna API paga. Jueces de IA compararon los dibujos de dos en dos, en ambos órdenes y sin ver el nombre de los modelos.

Inspirado en el benchmark del pelícano en bicicleta de Simon Willison.

## 📖 Guía y resultados

- Guía (qué es, cómo correrlo, cómo armar tu propio benchmark): **https://inematds.github.io/arena-capivara/guia/es/**
- Resultado de las ocho rondas (clasificación, galería, código de cada SVG): **https://inematds.github.io/arena-capivara/resultados/es/**

## Ronda 8 (29/12/2026): Claude contra Codex, los dos sin reglas

| Modelo, en high | Votos contra los otros modelos | Porcentaje | Cada dibujo |
|---|---|---|---|
| Claude Opus 5.6 | 199/216 | 92% | 88% · 93% · 96% |
| Claude Fable 5.2 | 156/216 | 72% | 85% · 67% · 65% |
| Claude Sonnet 5.6 | 189/288 | 66% | 67% · 61% · 69% |
| GPT-6.2 Sol | 104/216 | 48% | 61% · 39% · 44% |
| GPT-6.3 Astra | 70/216 | 32% | 29% · 36% · 32% |
| GPT-6 Luna | 2/288 | 1% | 0% · 1% · 1% |

| Votos de Claude contra | GPT-6.2 Sol | GPT-6.3 Astra | GPT-6 Luna |
|---|---|---|---|
| Claude Opus 5.6 | 29/36 | 36/36 | 54/54 |
| Claude Fable 5.2 | 31/36 | 36/36 | 54/54 |
| Claude Sonnet 5.6 | 38/54 | 50/54 | 72/72 |

Seis modelos, tres dibujos nuevos cada uno, sin las reglas, skills y plugins del usuario en ninguno de los dos lados. Claude se llevó 400 de 432 votos contra los GPT y quedó por delante en los nueve enfrentamientos entre modelos, para los jueces de las dos empresas. **Según el criterio que quedó registrado antes de generar, la ventaja se confirma en esta prueba:** solo 8 de las 48.620 divisiones posibles de los dibujos dieron una diferencia igual o mayor. Lo que más pesó fue que el animal pareciera un capibara: en los 122 votos en los que Astra perdió contra Claude, 71 motivos hablan de "oso", y 68 elogian su acabado aun votando en contra. Esto vale para este pedido y estos seis modelos, y no mide cuánto pesaron las reglas antes. Los 840 votos, con su motivo, están en `resultados/painel-*-rodada8.jsonl`.

## Ronda 7 (29/12/2026): Codex con y sin las reglas del usuario

| Modelo, en high | Con las reglas | Limpio |
|---|---|---|
| GPT-6.3 Astra | 44/54 | 10/54 |
| GPT-6.2 Sol | 15/54 | 39/54 |
| GPT-6 Luna | 6/72 | 66/72 |

En las rondas 1 a 6, Claude dibujó sin configuración personal, pero Codex recibía además las reglas (`AGENTS.md`), las skills y los plugins de quien ejecuta la arena. Aquí, cada modelo hizo tres dibujos de cada forma, y estos solo se enfrentaron dentro del mismo modelo. **No se pudo ver un efecto consistente:** sin las reglas, a Luna y a Sol les fue mejor y a Astra le fue peor. Según el criterio registrado antes de generar, esto no cuenta como cambio (p = 0,36). Tampoco prueba que las reglas no influyan: con tres dibujos de cada forma, la prueba solo detecta efectos grandes. Tres de los nueve dibujos con las reglas leyeron archivos personales de instrucciones antes de dibujar, y uno de ellos vio su propio dibujo y lo corrigió. Las tablas anteriores quedan como se publicaron. Los 300 votos, con su motivo, están en `resultados/painel-*-rodada7.jsonl`.

## Ronda 6 (29/12/2026): la misma prueba, con el pedido en inglés

| Modelo | Low: posición y votos | High: posición y votos | Low, portugués × inglés | High, portugués × inglés |
|---|---|---|---|---|
| Claude Opus 5.6 | 1.º, 49/54 | 2.º, 47/54 | 2 × 4 | 1 × 5 |
| Claude Fable 5.2 | 6.º, 26/54 | 3.º, 47/54 | 6 × 0 | 4 × 2 |
| Claude Sonnet 5.6 | 5.º, 45/72 | 4.º, 59/72 | 5 × 3 | 4 × 4 |
| GPT-6.2 Sol | 8.º, 20/54 | 7.º, 26/54 | 0 × 6 | 1 × 5 |
| GPT-6.3 Astra | 10.º, 12/54 | 9.º, 17/54 | 1 × 5 | 5 × 1 |
| GPT-6 Luna | 12.º, 0/72 | 11.º, 12/72 | 5 × 3 | 8 × 0 |

Los seis modelos de la ronda 5, ahora con el pedido en inglés, en una competencia aparte de 12 dibujos. Las dos últimas columnas son el enfrentamiento del mismo modelo, con el mismo esfuerzo, entre los dos idiomas: 42 votos para el portugués y 38 para el inglés, sin una diferencia clara en conjunto. Los mismos cuatro jueces y la misma pregunta, sin ver el modelo, el esfuerzo ni el idioma; ninguno votó en un enfrentamiento con un dibujo de su propio modelo. Es un dibujo por modelo, esfuerzo e idioma, así que la diferencia puede ser suerte. Los 440 votos, con su motivo, están en `resultados/painel-*-rodada6.jsonl` y `resultados/idioma-*-rodada6.jsonl`.

## Ronda 5 (29/12/2026): low contra high

| Modelo | Low: posición y votos | High: posición y votos | Directo, low × high | Tiempo, low y high |
|---|---|---|---|---|
| Claude Fable 5.2 | 6.º, 32/54 | 1.º, 54/54 | 0 × 6 | 16 s, 43 s |
| Claude Opus 5.6 | 3.º, 42/54 | 2.º, 45/54 | 3 × 3 | 21 s, 27 s |
| Claude Sonnet 5.6 | 5.º, 47/72 | 4.º, 55/72 | 3 × 5 | 8 s, 12 s |
| GPT-6.3 Astra | 11.º, 5/54 | 7.º, 26/54 | 0 × 6 | 97 s, 147 s |
| GPT-6.2 Sol | 9.º, 16/54 | 8.º, 18/54 | 3 × 3 | 26 s, 47 s |
| GPT-6 Luna | 12.º, 4/72 | 10.º, 16/72 | 0 × 8 | 20 s, 44 s |

Competencia aparte, solo con 12 dibujos nuevos: seis modelos, una vez con cada esfuerzo. En el total de votos, high quedó adelante en los seis; en el enfrentamiento directo, Opus 5.6 y GPT-6.2 Sol empataron. Los mismos cuatro jueces de la ronda 4, sin ver el nombre de los modelos, y ninguno votó en un enfrentamiento con un dibujo de su propio modelo: por eso son 72 votos para Sonnet y Luna y 54 para los demás. Es un solo dibujo por esfuerzo, así que la diferencia puede ser suerte. El pedido era GPT-6.2 Luna, que no está disponible en la suscripción; entró GPT-6 Luna. Los 360 votos, con su motivo, están en `resultados/painel-*-rodada5.jsonl`.

## Ronda 4 (28/12/2026): cuatro jueces

| # | Modelo | Total | Juez Fable 5.2 | Juez Astra 6.3 | Juez Opus 5.6 | Juez Sol 6.2 |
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

Fable 5.1 × Opus 5.6: Es un empate técnico: contando solo los tres jueces que votaron sobre ambos y los mismos adversarios, cada uno ganó 130 de 132. El orden surge del porcentaje total. Votos ganados por los 10 primeros de 25 dibujos; "–" es el dibujo del propio juez. Cada par se vio en los dos órdenes, sin el nombre de los modelos. Con respecto a la ronda 3 cambiaron los jueces y la pregunta, que ahora se fija primero en si es un capibara: GPT-6.2 Sol pasó del 1.º al 12.º lugar y GPT-6.3 Astra quedó en el 16.º. Un intento por modelo. Los 2.208 votos, con su motivo, están en `resultados/painel-*-rodada4.jsonl`. Aún sin probar: GPT-6.1 Terra, GPT-5.6 Luna y los modelos Gemini.

## Ronda 3 (27/12/2026): GPT-6.2 Sol, GPT-6.3 Astra y Claude Fable 5.2

| # | Modelo | Juez Claude Sonnet 5.5, de 42 | Juez GPT-6 Luna, de 42 |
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

La tabla muestra los 10 primeros de 22 según el orden de Sonnet; el número corresponde a victorias en 42 enfrentamientos. Un intento por modelo; los dos jueces juzgaron a ciegas. La posición sigue a Claude Sonnet 5.5, como en las otras rondas. Opus 5.6 y Fable 5.1 empataron. Los jueces coincidieron en 400 de los 462 enfrentamientos, pero discreparon sobre GPT-6.3 Astra: 10.º lugar para uno, 1.º para el otro. Aún sin probar: Claude Sonnet 5.6, Claude Haiku 5.5, GPT-6.2 Astra, GPT-6.1 Terra, GPT-5.6 Luna y los modelos Gemini.

## Ronda 2 (27/12/2026): entra Claude Opus 5.6

| # | Modelo | Ganó, de 36 | Tasa |
|---|---|---|---|
| 1 | Claude Fable 5.1 | 35 | 97% |
| **2** | **Claude Opus 5.6** | **34** | **94%** |
| 3 | GPT-6.1 Sol | 31 | 86% |
| 4 | GPT-6 Astra | 31 | 86% |
| 5 | Claude Opus 5.5 | 28 | 78% |
| 6 | Qwen 3.8 27B (Ollama) | 25 | 69% |

Un intento de Opus 5.6 contra los 18 dibujos de octubre; las versiones más recientes de las otras IA no se probaron. Entre Fable 5.1 y Opus 5.6 quedaron 1 a 1. El mismo juez de la ronda 1 (Claude Sonnet 5.5, de la misma empresa que los dos primeros), 342 enfrentamientos. El segundo juez (GPT-6 Luna) coincidió en 91 de los 100 que volvió a juzgar y le dio 33 de 36 a Opus 5.6. La tabla muestra los 6 primeros de 19; los dos jueces también tienen un dibujo en la competencia.

**Corrección en el método:** en la ronda 1, el nombre del archivo entregado a los jueces incluía los dos modelos. Ahora es neutro. Al repetirlos a ciegas, 294 de los 306 veredictos de octubre se repitieron. La tabla de la ronda 1, abajo, se mantiene tal como se publicó.

## Ronda 1 (05/10/2026)

| # | Modelo | Dónde corre | Victorias |
|---|---|---|---|
| 1 | Claude Fable 5.1 | suscripción Claude | 97% |
| 2 | GPT-6.1 Sol | suscripción ChatGPT/Codex | 94% |
| 3 | GPT-6 Astra | suscripción ChatGPT/Codex | 91% |
| 4 | Claude Opus 5.5 | suscripción Claude | 82% |
| 5 | **Qwen 3.8 27B** | **en tu PC** | 74% |
| 6 | GPT-5.5 | suscripción ChatGPT/Codex | 71% |
| 7 | Claude Sonnet 5.5 | suscripción Claude | 65% |

Tabla completa (18 modelos con SVG válido; Command R 35B no entregó) en la [página de resultados](https://inematds.github.io/arena-capivara/resultados/es/). Juez: Claude Sonnet 5.5, 306 enfrentamientos. Un segundo juez (GPT-6 Luna) coincidió en el 92% de los 64 que rehízo. El lado izquierdo ganó el 49,7% (sin sesgo de posición). Un intento por modelo: es una foto, no una sentencia. El pedido y la pregunta del juez están en portugués.

## Correrlo en tu PC

```bash
pip install cairosvg pillow
git clone https://github.com/inematds/arena-capivara && cd arena-capivara
# edita arena/modelos.json con los modelos que tienes
python3 arena/gerar.py           # pide el dibujo a cada modelo
python3 arena/renderizar.py      # SVG -> PNG + enfrentamientos A|B
python3 arena/julgar.py          # panel de jueces a ciegas (campo juizes de modelos.json)
python3 arena/ranking.py --tabela
python3 arena/galeria.py         # resultados/index.html (+ en/ es/)
```

Antes, instala `claude` y `codex` e inicia sesión en tu cuenta en los dos: los jueces usan ambos. El clon ya trae los dibujos y los votos publicados, y lo que ya existe no se vuelve a hacer. Para una prueba propia, usa ids nuevos y una ronda nueva.

Las imágenes de los enfrentamientos (`resultados/pares/`) no están en el repositorio; `renderizar.py` las recrea.

Modelo nuevo: agrégalo en `arena/modelos.json` con `"rodada": 9` y ejecuta los mismos pasos. Cada ronda tiene sus archivos; las anteriores no cambian.

Para comparar esfuerzos, pon `"esforco": "low"` o `"high"` en cada dibujo y el número de la ronda en `"fechadas"`: así se convierte en una competencia aparte, como la ronda 5, y no afecta a las demás. Por ejemplo, el mismo modelo con dos ids:

```
{"id": "meu-modelo-low",  "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · low",  "familia": "Anthropic", "rodada": 9, "esforco": "low"},
{"id": "meu-modelo-high", "motor": "claude", "modelo": "claude-sonnet-5-6", "rotulo": "Sonnet 5.6 · high", "familia": "Anthropic", "rodada": 9, "esforco": "high"}

"fechadas": [5, 6, 7, 8, 9]
```

Para comparar idiomas, escribe el pedido en `arena/prompt-en.txt` y pon en cada dibujo `"prompt": "en"` y, en `"anterior"`, el id del dibujo hecho en portugués. Después del juicio normal y antes del ranking, `python3 arena/julgar.py --rodada 9 --idioma` hace los enfrentamientos entre los idiomas.

Para hacer varios intentos por modelo, como en la ronda 8, registra cada dibujo con un id propio, el mismo `"modelo"` y `"amostra": 1`, `2`, `3`, y pon el número de la ronda en `"fechadas"`. El marcador sale por modelo, sumando sus dibujos. Si hay modelos de Anthropic y de OpenAI, también sale el enfrentamiento entre las dos. La página usa un texto predeterminado para la ronda nueva. Para escribir el tuyo, edita `arena/textos-rodadas.json`.

Para ejecutar Codex sin tus reglas, skills y plugins, pon `"braco": "limpo"` en la línea del dibujo en `arena/modelos.json` (usa el inicio de sesión guardado en `auth.json`, en la carpeta de Codex). Para comparar las dos formas, como en la ronda 7, registra para cada modelo al menos dos dibujos con `"braco": "maquina"` y dos con `"braco": "limpo"`, todos con ids nuevos y numerados en `"amostra"`. Después, agrega el número de la nueva ronda a las dos listas: `"fechadas": [5, 6, 7, 8, 9]` y `"mesmo_modelo": [7, 9]`. Antes de juzgar, ejecuta `python3 arena/renderizar.py --rodada 9` y comprueba que cada modelo tenga al menos dos dibujos válidos de cada forma; si falta alguno, registra uno más y vuelve a generarlos.

Los jueces están en `modelos.json`, en el campo `juizes`: hoy son cuatro, dos de Claude y dos de GPT. Para usar otros jueces, registra un panel con el número de tu ronda (por ejemplo, `"9"`) y deja el de la ronda 4 como está. Ningún juez vota por su propio dibujo. Los jueces funcionan con la suscripción de Claude o de Codex: un modelo de Ollama puede dibujar, pero no juzgar.

Proyecto hermano, de la misma charla: [Tríada Letal](https://inematds.github.io/triade-letal/guia/es/), cuando un agente de IA puede filtrar tus datos.

Licencia MIT · [INEMA.CLUB](https://inema.club)
