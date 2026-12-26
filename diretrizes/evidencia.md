# Formato Evidência: Linha Editorial v4 do @tavarescoach

Decidida pelo Luan em 25/12/2026. Vale desde o ciclo que começa em **28/12/2026** (`INICIO_V4` em
`render/evidencia.py`). Substitui o Formato Protagonista (`diretrizes/protagonista.md`, arquivado) e o uso de notícias
de famosos em toda a pipeline.

Continuam valendo: personas (`personas.md` e `personas.json`), Estático v2 (`estatico.md`), Dor → Movimento
(`dor-movimento.md`), story único (bloco v4 de `stories.md`), fade azul-marinho nas fotos do Luan, Cena → Causa →
Movimento e os vícios de IA da skill `copy-social-ttc`. Hipertrofia continua fora.

## 1. A ideia em uma frase

Cada ciclo pega um objetivo real do público, mostra por que ele trava e o que a ciência diz que funciona, e termina
com o que o leitor faz nesta semana e como o Luan aplica isso com os alunos.

## 2. Objetivos

Lista e rodízio em `diretrizes/temas.md`. Exemplos de pauta por objetivo:

| Sigla | Objetivo | Exemplos de pauta |
|---|---|---|
| BAR | Perder a barriga sem perder massa | déficit moderado × radical, proteína, força durante o corte, gordura localizada |
| PLA | Sair do platô | progressão de carga, volume, descanso, treinar sempre até a falha |
| CAR | Subir carga com técnica | agachamento, terra, supino, registro de carga |
| DOR | Treinar forte sem dor | dor lombar de quem trabalha sentado, carga × lesão, quando parar |
| AGD | Treino que cabe na agenda | dose mínima eficaz, 2 × 3 treinos, viagem, sessões curtas |
| EXA | Melhorar os exames | força e sensibilidade à insulina, caminhada depois da refeição, álcool |
| ENE | Energia e sono | sono e recuperação, horário do treino, cafeína, estresse |
| LON | Envelhecer forte | massa muscular depois dos 40, força de preensão, VO2, quedas |

## 3. A escada dos 3 dias

O objetivo é o mesmo nos 3 dias, e o nível de consciência sobe a cada dia.

| Dia | Função | Nível | 07h estático | 12h carrossel | 13h story | 20h |
|---|---|---|---|---|---|---|
| 1 | O problema | 2 | `dor` | cena + erro comum + a causa | tema do dia | foto pessoal |
| 2 | A ciência | 2–3 | `erro` ou `crenca` | o que os estudos mostram + aplicação | tema do dia | foto pessoal |
| 3 | A solução | 3–4 | `objecao` ou `valor` | plano da semana + como avaliar + o que faço com os alunos | tema do dia | meme (ou foto) |

No dia do Dor → Movimento ele ocupa as 07h, com o objetivo do ciclo.

## 4. Fontes científicas

### O que vale, em ordem de preferência
1. Meta-análises e revisões sistemáticas
2. Posicionamentos de entidades (ACSM, ISSN, NSCA, OMS, sociedades médicas brasileiras)
3. Ensaios clínicos randomizados
4. Estudos observacionais grandes, só para saúde e longevidade, e sempre ditos como associação, nunca como causa

Preferência para os últimos 10 anos. Um clássico mais antigo entra quando ainda for a referência da área.

### O que não vale
Estudo em animal ou célula, estudo pago por marca de suplemento sem revisão independente, preprint, blog, matéria de
jornal sem o estudo original, "estudos mostram" sem referência.

### De onde vêm os estudos
O robô "Ciclo temático" (`ciclo/escolher.py`) busca na PubMed, para o objetivo do ciclo, até 8 candidatos (revisões,
meta-análises, ensaios e diretrizes dos últimos 10 anos) e grava em `estudos` no ciclo (`ciclos/ciclos.json`), com
PMID, DOI, título, revista, ano e primeiro autor. A sessão do pacote começa por eles, lê o resumo (WebFetch em
`https://pubmed.ncbi.nlm.nih.gov/<pmid>/`) e pode trazer outro estudo que achar melhor, sempre com DOI ou PMID.

### Trava contra citação inventada (a revisão barra)
- Todo carrossel do ciclo leva `evidencia` com pelo menos um estudo, cada um com `doi` ou `pmid`, `primeiro_autor`,
  `ano`, `tipo`, `populacao`, `resultado` e `trecho` (frase do resumo, em inglês, de onde sai o número usado).
- `render/evidencia.py` consulta a PubMed (ou a Crossref, se só houver DOI) e confere ano e primeiro autor. Se não
  bater, o post não agenda.
- Todo número do `trecho` precisa estar no resumo do estudo. Número citado no slide ou na legenda tem que estar em
  algum `trecho`.
- Sem rede no momento da revisão, sai um aviso e o post segue (a conferência roda de novo no render).

### Como contar o estudo sem ficar chato
- A pauta abre pela dor, pelo erro ou pela cena do leitor, nunca pelo estudo. O estudo é a Causa, no meio.
- Traduz o resultado para a vida dele ("quem fez 2 treinos de força por semana manteve a massa durante a dieta").
- Diz para quem o estudo vale: se foi com idosos, mulheres ou atletas, isso aparece no texto.
- Usa "em média" e "na maioria dos participantes". Proibido: "comprovado", "a ciência garante", "cientificamente
  provado" (a revisão barra).
- Na arte: autor, ano e revista no `fonte` do slide. Na legenda: a referência completa com o DOI.

## 5. Ficha da pauta (preencher antes de escrever)

Vai no pedido JSON do carrossel, no campo `pauta_evidencia`. Substitui `protagonista` e `narrativa`.

| Campo | Pergunta | Regra |
|---|---|---|
| `objetivo` | Qual dos 8? | Sigla de `temas.md` |
| `dia_ciclo` | 1, 2 ou 3? | Define a função (seção 3) |
| `persona` | Para quem? | rafael, thiago ou feminina |
| `cena` | Onde ele sente isso na rotina? | Concreta, da ficha ou de frase real do direct |
| `erro` | O que ele faz hoje que não funciona? | Da lista de Erros da persona |
| `vilao` | Qual crença ou hábito trava? | Nunca uma pessoa, marca ou colega |
| `aplicacao` | O que fazer nesta semana? | Lista de 3 passos que começam com verbo |
| `criterio` | Como ele sabe que está funcionando? | Sinal simples: carga, cintura, sono, disposição |
| `guia` | O que o Luan faz com os alunos? | Aplicação real, sem aluno inventado |
| `pedido` | Qual é o único pedido do post? | `salvar`, `enviar`, `comentar` ou `metodo` (seção 8) |

E no pedido também: `palavra_chave` (a palavra que a pessoa buscaria, ex. "barriga"), `evidencia` (seção 4) e
`gatilhos` (um de credibilidade e um de emoção, de `.claude/skills/copy-social-ttc/references/gatilhos.md`; a revisão
só avisa quando falta).

```json
"palavra_chave": "barriga",
"pauta_evidencia": {"objetivo": "BAR", "dia_ciclo": 1, "persona": "rafael", "cena": "...", "erro": "...",
  "vilao": "...", "aplicacao": ["Troque ...", "Faça ...", "Meça ..."], "criterio": "...", "guia": "...",
  "pedido": "enviar"},
"evidencia": [{"doi": "10.1519/JSC.0b013e31827e8681", "pmid": "23222084", "primeiro_autor": "Ramírez-Campillo",
  "ano": 2013, "revista": "J Strength Cond Res", "tipo": "ensaio", "populacao": "adultos que treinaram só uma perna",
  "resultado": "...", "trecho": "..."}]
```

## 6. Carrossel: Formato Evidência (9 a 10 slides)

1. **Capa:** gancho na dor, no erro ou na crença. **Foto do Luan com o rosto** (acervo do ciclo, URL do bucket), com
   o fade azul-marinho. Sem foto de famoso, sem `pessoa`, sem `foto_reproducao`, sem número com prazo.
2. **Cena:** o leitor se reconhece ("você").
3. **Erro:** o que ele provavelmente já tentou.
4–6. **O que a ciência mostra:** um fato por slide, com `fonte` (autor, ano, revista).
7. **Aplicação:** os 3 passos da semana.
8. **Critério:** como avaliar em 2 a 4 semanas.
9. **O que eu faço com meus alunos:** `texto_foto` com foto do Luan do acervo.
10. **CTA:** o único pedido do post, igual ao da legenda (seção 8). No D3 é MÉTODO. Nos outros dias, escreva o `cta`
    do slide por extenso (ex.: "Salva para o próximo treino."), porque o padrão do modelo é MÉTODO.

Continuam: títulos de até ~60 caracteres, alternância de fundos, logo LT, um fato por slide, estética Decodificado.

## 7. Ganchos sem famoso

| Tipo | Forma (não é post final) |
|---|---|
| Erro comum | "Você corta carboidrato e perde força no treino. Tem motivo." |
| Crença derrubada | "Dor no joelho não é motivo para parar de agachar." |
| Pergunta-objeção | "Dá para emagrecer treinando só 2 vezes por semana?" |
| Dado que mexe com o ego | "Depois dos 40, quem não treina força perde músculo todo ano." (só com fonte) |
| Cena | "Reunião às 8h, jantar às 22h, treino nunca." |
| Autoironia ou opinião do Luan | "Já fiz dieta radical. Perdi músculo e o humor." |

Pergunta, provocação, gíria e uma palavra em caixa alta seguem liberadas no gancho. Freio: número só com fonte, nada
de aluno inventado, nada de alarmismo de saúde.

## 8. Regras do Instagram para legenda e pedido

Detalhes em `.claude/skills/copy-social-ttc/references/instagram.md`. A revisão barra, desde 28/12/2026:

1. **Um pedido principal + uma pergunta de conversa** (Princípios do conteúdo, 25/12/2026; `diretrizes/principios.md`).
   Pedido principal: salvar, enviar ou palavra no direct, escolha um. A pergunta para comentar ("E você, já tentou
   isso?") pode vir junto e não conta como segundo pedido. Comentar também pode ser o pedido único. Isca vazia
   ("comenta SIM", "marca um amigo") é barrada.
   - Carrossel D1: `enviar` ("manda para quem…") ou `salvar`. Carrossel D2: `salvar`. Carrossel D3: `metodo`.
   - Estático: `salvar` ou `enviar` (ou a palavra do tema no direct, com motivo). Nunca dois pedidos principais.
   - Foto pessoal e meme: MÉTODO no direct, com motivo.
2. **Palavra-chave na primeira linha.** A `palavra_chave` aparece nos primeiros 125 caracteres da legenda (antes do
   "mais").
3. **No máximo 5 hashtags** (limite do Instagram desde dezembro de 2025), de nicho, nada de #fitness genérico.

## 9. Medir (4 semanas a partir de 28/12/2026)

Comparar com as 4 semanas anteriores: salvamentos + envios por mil de alcance, seguidores ganhos, palavra-chave no
direct e qual objetivo gera mais conversa. Depois disso, o rodízio passa a dar peso aos objetivos que mais convertem.
