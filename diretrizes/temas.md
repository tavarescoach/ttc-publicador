# Temas editoriais (lista fechada)

> **Linha Editorial v4 (decidida pelo Luan em 25/12/2026):** desde o ciclo de **28/12/2026** o tema de cada ciclo é
> um **objetivo do público**, resolvido com base em estudos científicos. Notícias de famosos saíram de vez. Regras
> completas em `diretrizes/evidencia.md`. Os temas antigos (mais abaixo) continuam só para os posts já publicados.

Todo post (pauta, carrossel, reels, estático e story) leva exatamente um tema desta lista no campo `tema`. Não invente
temas novos: se nenhum servir, pare e pergunte ao Luan.

## Objetivos (temas do ciclo desde 28/12/2026)

| Objetivo | Sigla | Persona principal |
|---|---|---|
| Perder a barriga sem perder massa | BAR | rafael e thiago |
| Sair do platô | PLA | thiago |
| Subir carga com técnica | CAR | thiago |
| Treinar forte sem dor | DOR | rafael e thiago |
| Treino que cabe na agenda | AGD | rafael |
| Melhorar os exames | EXA | rafael |
| Energia e sono | ENE | rafael e thiago |
| Envelhecer forte | LON | rafael |

No campo `tema` vai o nome do objetivo, exatamente como na tabela (ex.: `"tema": "Perder a barriga sem perder massa"`).

### Rodízio (ciclo/escolher.py, sem IA)
- Um objetivo por ciclo de 3 dias.
- O mesmo objetivo não volta antes de 4 ciclos (12 dias).
- A persona do ciclo alterna entre rafael e thiago. O robô prefere um objetivo que sirva à persona da vez.
- Entre os que sobram, sai o objetivo usado há mais tempo; empate segue a `ordem` de `ciclo/config.json`.
- A variação feminina entra em cerca de 30% dos ciclos, quando o objetivo pedir (BAR, DOR, LON, ENE). Quem decide é
  a sessão do pacote, e ela registra `persona: "feminina"` nas peças.

## Regras
- Hipertrofia fica fora: a marca não vende hipertrofia nem emagrecimento como promessa.
- Tema de saúde (EXA, GLP-1, hormônio, suplemento, lesão, saúde mental) publica sem aprovação prévia desde 24/10/2026,
  mas passa pela revisão de saúde mais rígida (diretrizes/ciclo.md, seção 5).

## Temas antigos (até o ciclo de 25/12/2026)

Não usar em posts novos. Ficam aqui para o painel reconhecer os posts já publicados.

| Tema | Sigla | Tipo |
|---|---|---|
| Treino de força | FOR | central |
| Emagrecimento | EMA | central |
| Estilo de vida | EST | central |
| Esportes | ESP | central |
| Famosos | FAM | cruzado |
| GLP-1 | GLP | cruzado |
| Longevidade | LON | cruzado |
| Saúde mental | MEN | cruzado |
| Tecnologia e dados | WEA | cruzado |

Temas de apoio antigos: Ganho de força (GFO), Técnica (TEC), Progressão de carga (PRG), Dose semanal (DOS), Perder
gordura sem perder massa (MAS), Platô (PLA), Gordura abdominal (ABD), Dieta sem extremismo (DIE), Sono (SON), Rotina e
consistência (ROT), Postura e dor (POS), Trabalho sentado (SED), Performance (PER), Recuperação esportiva (REC), Treino
híbrido (HIB).
