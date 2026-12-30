# Ciclo temático de 3 dias (especificação aprovada em 24/10/2026)

> **Calendário editorial (29/12/2026):** `calendario/editorial.json` define o objetivo planejado de cada ciclo (vale sobre o rodízio) e o reel do Luan de cada dia útil. O pacote liga estático, story e legendas ao reel (PIPELINE.md, CICLO pacote).

> **Foto e arte: siga `diretrizes/arte.md` (Direção de Arte v1, 28/12/2026).** Ela ganha das regras de foto deste arquivo quando houver conflito: três checagens (tema, emoção, cena), cota 60% Luan / 40% banco, `foto_brief` e `foto_motivo` em todo pedido, etiqueta com a palavra do tema.


## Decisões do Luan (25/12/2026): Linha Editorial v4 (valem sobre o resto deste arquivo)
- Desde o ciclo de 28/12/2026 o tema do ciclo é um **objetivo do público** (`diretrizes/temas.md`), escolhido por
  rodízio em `ciclo/escolher.py` (`"modo": "objetivos"` em `ciclo/config.json`). A pontuação por notícias da seção 1
  não escolhe mais o tema.
- **Famosos saíram de vez:** nada de `famosos`, `pessoa` ou foto de terceiros na capa. A capa do carrossel leva foto
  do Luan. O robô não lista mais notícias com pessoa conhecida.
- Cada ciclo leva `persona` (alterna rafael e thiago) e `estudos` (candidatos da PubMed para o objetivo).
- Carrossel no **Formato Evidência** (`diretrizes/evidencia.md`): estudo com DOI ou PMID conferido, ficha
  `pauta_evidencia`, um pedido só por post e palavra-chave na primeira linha da legenda.
- A grade de 05/12/2026 continua: 07h estático (ou Dor → Movimento), 12h carrossel, 13h story, 20h foto (meme no D3).


Vale para toda sessão que mexa em pacote, feed, stories ou revisão. Estado da implementação no fim do arquivo.

## Decisões do Luan (24/10/2026)
- Um tema por ciclo de 3 dias, escolhido por fórmula fixa (abaixo), sem IA.
- FAM sai do sorteio: a pessoa conhecida do dia vai na capa do carrossel das 12h (desde 26/11/2026 o estático não usa famoso; veja `estatico.md`). Concorrem 8 temas: FOR, EMA, EST, ESP (centrais) e GLP, LON, MEN, WEA (cruzados).
- 20h: ~~carrossel no dia 2 do ciclo~~ (fora desde 05/12/2026); foto pessoal nos dias 1, 2 e 3 (meme no D3).
- Stories: desde 25/12/2026 vale o STORY ÚNICO (um por dia às 13h, assunto do tema do ciclo, ângulo por nível de Maslow; bloco v4 de diretrizes/stories.md). Antes, desde 26/11/2026, valiam os stories v3 (abertura 7h30, virada 10h, post novo 12h05, resultado 13h, convite 21h; bloco v3 de diretrizes/stories.md). A tabela abaixo (6h, 8h, 10h, 12h30) é o modelo v2, só para voltar atrás.
- (v2) Stories automáticos novos (6h, 8h, 10h, 12h30) substituem os automáticos antigos. Stories com sticker (enquete, caixinha, quiz) viram opcionais na Tela Hoje: nada trava se o Luan não postar.
- Reels suspensos (sem editor de vídeo).
- Publicação sem aprovação prévia: o que passa na revisão entra agendado; o Luan só veta. Isso inclui temas de saúde (GLP-1, hormônio, suplemento, lesão, saúde mental), com a revisão de saúde mais rígida (abaixo).
- Foto de terceiros só com licença que permite uso comercial (Wikimedia Commons CC BY, CC BY-SA ou domínio público). Sem foto liberada, a arte sai tipográfica.
- Dados de saúde: só afirmações defensáveis, baseadas em evidência, com fonte.

## Decisões do Luan (05/12/2026, auditoria; detalhes em diretrizes/conteudo.md, "Grade e conversão")
- Feed com 3 posts por dia, sempre: 07h estático (ou Dor → Movimento no dia dele) · 12h carrossel · 20h foto pessoal ou meme.
- Carrossel das 20h do D2 saiu: o D2 também tem foto pessoal (`foto_dias` [1, 2, 3] em `ciclo/config.json`; o meme do D3 ocupa a foto do D3).
- Estático só com foto do Luan, às 07h. Capa do carrossel de notícia com o famoso. Legenda de estático e carrossel sem abrir com "Eu"; convite com motivo.
- Alarme: a faixa de saúde do painel avisa quando hoje (ou amanhã, depois das 18h) não tem 3 posts de feed.

## Decisões do Luan (02/11/2026, diretrizes/conteudo.md)
- Pilares: 07h conexão (famoso brasileiro), 12h autoridade (carrossel com "o que eu faço" e foto do Luan), 20h desejo (foto pessoal ou meme).
- Famosos: brasileiro primeiro (`pessoa_br` na curadoria). Foto: Commons primeiro; senão a foto da notícia como reprodução, com crédito (substitui "só licença comercial" de 24/10).
- Capa sem rosto não agenda sozinha.
- Meme (`formato` "meme") uma vez por ciclo, no lugar da foto pessoal do D3. Até 8 palavras na frase.
- Foto sem camisa: só em contexto de vida (praia, viagem, natureza), no máximo uma por ciclo.
- O robô do ciclo prepara também 4 fotos extras do acervo (`acervo` no ciclo) para o slide "o que eu faço" e o meme.

## 1. Escolha do tema
- Quando: no último dia de cada ciclo, às 14h50 (depois da curadoria das 14h17). O post das 7h seguinte fica pronto com mais de 3 h de folga.
- Onde: `ciclo/escolher.py`, num robô do GitHub. Conta fixa, sem IA.
- A curadoria do Radar grava em cada item também `tema_editorial` (uma das 9 siglas) e `pessoa` (nome da pessoa conhecida no centro do fato, ou null).

Pontuação de cada tema:
1. Entram as notícias das últimas 72 h com nota >= 50 e `tema_editorial` igual ao tema.
2. Agrupar por `cluster`. Cada assunto vale a sua melhor notícia: nota/100 × peso da fonte (`radar/fontes.json`, 0,5 a 1,1; sem peso = 1,0) × recência (até 24 h = 1,0; 24–48 h = 0,6; 48–72 h = 0,3).
3. × (1 + 0,25 por canal extra no mesmo assunto), teto 2×. Assunto em alta (3+ canais): × 1,5.
4. Pontuação do tema = soma dos assuntos. Data de `radar/calendario.json` dentro do ciclo ligada ao tema: +30%.

Escolha, nesta ordem:
1. Temas dos 2 ciclos anteriores ficam de fora.
2. Se os 2 ciclos anteriores foram cruzados, só os centrais concorrem.
3. Maior pontuação vence. Empate: o tema usado há mais tempo. Tudo zero: o central usado há mais tempo.

## 2. Dados
`ciclos/ciclos.json` (fonte da verdade; o robô Sincronizar painel leva ao painel). Lista, mais novo por último:
```json
{"id": "c-2026-10-26", "inicio": "2026-10-26", "fim": "2026-10-28", "tema": "Longevidade", "sigla": "LON",
 "pontuacao": {"LON": 4.82, "FOR": 3.10}, "excluidos": ["EST", "FOR"], "motivo": "3 assuntos em alta",
 "noticias_base": ["id1"], "famosos": [{"nome": "...", "noticia_id": "...", "data": "..."}],
 "status": "escolhido | pacote_pronto | erro"}
```
`ciclos/rotacao.json`: trechos de time-lapse e fotos já usados, com data.

## 3. Grade diária
| Hora | Formato | Aponta para | Saída |
|---|---|---|---|
| 06:00 | Story: time-lapse de trabalho + frase de bom dia | respostas | auto |
| 07:00 | Estático v2 (`estatico.md`): ideia completa da ficha da persona, foto do Luan, sem famoso e sem chamar o carrossel. No dia do Dor → Movimento, ele ocupa este horário | — | auto |
| 08:00 | Story: arte do post das 7h + "post novo no perfil" | post das 7h | auto (compartilhar pelo app é opcional) |
| 10:00 | Story: time-lapse de treino + CTA MÉTODO | direct | auto |
| 12:00 | Carrossel Decodificado (diretrizes/carrossel.md) | — | auto |
| 12:30 | Story: capa do carrossel + "deslize no perfil" | carrossel | auto |
| 20:00 | Dias 1 e 2: foto pessoal · dia 3: meme (ou foto pessoal). Carrossel à noite saiu em 05/12/2026 | — | auto |

Robô de publicação roda aos :07 e :37: o story das 6h sai às 6h07.

Estático das 7h (substituído pelo Estático v2 em 26/11/2026; vale `estatico.md`):
- Notícia: radar das últimas 24 h; senão 72 h; senão 7 dias. A sessão confirma o fato numa segunda fonte.
- Foto: Wikimedia Commons primeiro; senão a foto da notícia como reprodução, com crédito "Foto: Reprodução/..." (02/11/2026). Sem foto, não agenda sozinho.
- Na arte: "Foto: autor / Wikimedia Commons (licença)" e "Fonte: veículo, data". Só o que a notícia afirma sobre a pessoa; nunca sugerir que ela usa ou recomenda o método.

Foto pessoal: nenhuma repete até as 300 terem saído. Publicada sem edição (só redimensionada). A sessão do pacote abre a foto e escreve legenda curta ligada ao tema, MÉTODO só no fim.

## 4. Acervo (Google Drive)
- Pasta "TTC Acervo": https://drive.google.com/drive/folders/1rIv77LwguHTyfA4CX_KrAqgbx2iT7I8U (pública para leitura por link, decisão do Luan).
- Subpastas: `fotos`, `timelapse-trabalho` (manhã no computador), `timelapse-treino`.
- O Luan sobe os originais quando quiser. O robô "Preparar acervo" baixa na véspera do ciclo só o que vai usar, trata e envia ao bucket `midia` (pasta do dia). O Supabase guarda só o que é publicado.

Rotação dos time-lapses:
- Trechos de 12 s (início avança de 12 em 12 s). Escolha: o trecho usado há mais tempo.
- Nunca o mesmo vídeo em dias seguidos no mesmo horário; nunca o mesmo trecho em 30 dias nem dentro do ciclo.
- O robô corta, grava a frase na tela (identidade LT, área segura), comprime abaixo de 50 MB e envia.
- Posição do texto nos vídeos: caixa escura no terço de baixo por padrão; o robô procura rostos em 8 quadros (OpenCV 4) e sobe a caixa quando há mais rosto embaixo do que em cima.

## 5. Revisão automática
- Stories passam por `render/revisar.py` com as mesmas barras dos carrosséis, mais: tela com mais de 15 palavras; story sem post ou CTA de destino.
- Estático do famoso barra sem fonte, sem crédito ou com licença fora de cc-by | cc-by-sa | dominio-publico.
- Saúde publica sozinha, mas barra: número sem fonte; verbo de prescrição ("tome", "use", dose, "substitua", "pare o remédio"); promessa de cura ou de prazo; nome de remédio sem fonte.
- Barrou: card em "Precisa de você" com o motivo.

## 6. Pacote do ciclo
Tarefa agendada única (substitui o pacote de sábado), todo dia às 15h07. Se não é véspera de ciclo em `ciclos/ciclos.json`, encerra. Na véspera, escreve os 3 dias de uma vez: 3 estáticos (menos os dias de Dor → Movimento), 3 carrosséis, 2 legendas de foto + meme, textos dos stories, `render/fontes/` de cada peça. Tudo com `tema`.

## Implementação
- [x] Etapa 1: especificação (este arquivo).
- [x] Etapa 2: stories (24/10/2026), desligado até o ciclo entrar no ar (`acervo/config.json` "ativo": false = só ensaio).
  - `acervo/listar.py` + robô "Listar acervo" (14h40): índice do Drive em `acervo/indice.json`.
  - `acervo/stories.py` + robô "Preparar stories" (15h30, dia seguinte): escolhe trechos (`ciclos/rotacao.json`), corta com ffmpeg, grava a camada de texto (`render/story.html`, modo `transparente`), monta as pontes (modo `imagem`), revisa (`revisar_story`) e grava o card no painel: passou = agendado; não passou = Precisa de você. Prévias em `render/previas/stories/<data>/`.
  - Frases, CTAs, horários e regra de aceleração em `acervo/config.json` (vídeo com 3 min ou mais é acelerado 8x; cada story de 12 s usa 96 s de gravação).
  - Revisão de saúde (`revisar_saude`) vale para carrosséis e stories: saúde não vai mais para "Precisa de você" só pelo tema.
- [x] Etapa 3 (24/10/2026), desligada até a data de início:
  - `ciclo/escolher.py` + robô "Ciclo temático" (14h50): fórmula da seção 1, notícias com pessoa, fotos pessoais (baixa do Drive, enquadra no limite do feed sem filtro, sobe para o bucket, prévia em `ciclos/fotos/`). Config e palavras de reserva em `ciclo/config.json`. Sem `ativo`, grava só `ciclos/simulacao.json`.
  - Curadoria do Radar grava `tema_editorial` e `pessoa` (radar/CURADORIA.md).
  - Formatos novos no render: `estatico` (capa única 1080x1350 com fonte e crédito, card IMAGEM) e `foto` (foto pessoal, só revisa a legenda). Revisão: `revisar_estatico`; licença de foto de terceiros só cc-by, cc-by-sa, domínio público ou cc0 (vale também para capas de carrossel).
  - Sessão "Pacote do ciclo": PIPELINE.md, seção "CICLO pacote".

## Ligado em 24/10/2026
- Primeiro ciclo: 28/10 a 30/10 (tema escolhido em 27/10 às 14h50). Stories automáticos a partir de 26/10 (`inicio_stories` em acervo/config.json); antes do ciclo, as pontes apontam para os carrosséis do Estúdio.
- Robô "Preparar stories" passou para 18h (depois do pacote do ciclo, que roda às 15h07).
- Carrosséis do Estúdio que caíam às 12h em dia de ciclo foram para 17h (`ajustes/horarios.json`, robô "Ajustar horários"). Para mudar horário de post já agendado, acrescente nesse arquivo; o painel e a fila mudam juntos.
- Tarefa "Pacote semanal de conteúdo" pausada; tarefa "Pacote do ciclo" criada (15h07).

## Para ligar o ciclo (referência)
1. `ciclo/config.json`: "ativo": true e "inicio": primeiro dia do primeiro ciclo.
2. `acervo/config.json`: "ativo": true.
3. Criar a tarefa agendada "Pacote do ciclo" (todo dia 15h07, mensagem "CICLO pacote", seguir PIPELINE.md).
4. Pausar a tarefa "Pacote semanal de conteúdo" (sábado 19h51); os pacotes antigos já na fila seguem normalmente.
- [ ] Atualizar PIPELINE.md, temas.md e stories.md ao fim de cada etapa.
