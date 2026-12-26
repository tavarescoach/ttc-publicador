# Regras do Instagram para copy (legenda, gancho, pedido e reels)

Versão 1 · 25/12/2026. Adaptado para o @tavarescoach a partir de duas coleções abertas de skills (licença MIT):
`vyralcontent/content-skills` (viral-instagram-reels, viral-captions-and-ctas, viral-hooks) e
`social-media-skills/skills` (hook-writer, caption-writer, reels-script). Só entrou o que bate com o que o Instagram
diz publicamente e com a marca. Números que essas skills citam sem fonte ficaram de fora.

Vale para carrossel, estático, foto pessoal, meme, reels e story. Em conflito com a marca (tom, palavras, público),
vale a marca. Em conflito com regra antiga desta skill sobre pedido e legenda, vale este arquivo.

## 1. O que o Instagram mede

Adam Mosseri, chefe do Instagram, aponta três sinais como os que mais pesam: **tempo assistido**, **curtidas por
alcance** e **envios por alcance** (quantas pessoas, de quem viu, mandaram o post para alguém no direct). Ele diz que
a taxa importa mais que o número absoluto. Salvamento também conta.

O que isso muda no texto:
- Envio leva o post a quem não segue o perfil. Escreva coisas que a pessoa queira mandar para alguém: a cena que ela
  reconhece num amigo, o erro que o colega comete, a informação que ela quer repassar.
- Salvamento pede utilidade que se usa depois: plano da semana, lista, critério para avaliar.
- Tempo assistido (reels) e deslize até o fim (carrossel) pedem um gancho que cumpre a promessa logo.

## 2. Um pedido principal + uma pergunta

Cada post tem um pedido principal (salvar, enviar ou palavra no direct). Dois pedidos principais dividem a atenção e
nenhum acontece. Uma pergunta de conversa pode vir junto, porque comentário é sinal de conversa e porta para o direct
(Princípios do conteúdo, 25/12/2026). Ex.: "Salva para o próximo treino. E você, já tentou isso?"

A pergunta é de verdade: curta, sobre a vida do leitor, com resposta que você quer ler.

| Pedido | Quando usar | Forma (não é texto final) |
|---|---|---|
| Enviar | Post de identificação, cena que o leitor vê em alguém | "Manda para aquele amigo que corta tudo na segunda." |
| Salvar | Plano, lista, critério, dado para consultar depois | "Salva para conferir no próximo treino." |
| Comentar | Opinião, pergunta com resposta curta | "Você já tentou isso? Me conta aqui." |
| Palavra no direct | Fundo de funil (MÉTODO) ou palavra do tema | "Me manda MÉTODO no direct que eu te mostro por onde começar." |

Na Linha Editorial v4 (`diretrizes/evidencia.md`, seção 8):
- Carrossel D1: enviar ou salvar · D2: salvar · D3: MÉTODO.
- Estático: salvar, enviar ou a palavra do tema no direct (com motivo).
- Foto pessoal e meme: MÉTODO no direct, com motivo.
- Story: a palavra do tema do dia (bloco v4 de `diretrizes/stories.md`).

O pedido do slide final do carrossel é o mesmo da legenda.

Pedidos de isca que não entram: "comenta SIM", "marca um amigo", "curte para a parte 2", "segue para mais",
"compartilhe se concorda". Troque "segue para mais" por um pedido de envio para uma pessoa específica.

## 3. Legenda

1. **Primeira linha** é o segundo gancho: aparece antes do "mais" (cerca de 125 caracteres). Ela leva a
   `palavra_chave` do post, a palavra que alguém digitaria na busca do Instagram ("barriga", "platô", "joelho").
   A legenda também funciona como texto de busca.
2. Corpo curto: a cena, a causa (com o estudo, se houver) e o movimento.
3. O pedido único, com o motivo quando for palavra no direct.
4. Referências com DOI, quando houver estudo.
5. **No máximo 5 hashtags** (limite do Instagram desde dezembro de 2025), de nicho e ligadas ao assunto. Nada de
   #fitness, #fyp, #viral ou parede de hashtags.

Tamanho: legenda de reels curta (até ~200 caracteres antes das referências); legenda de carrossel pode ser mais longa,
porque o carrossel vive de salvamento.

## 4. Gancho (capa, 1º slide, 3 primeiros segundos)

- Abre com uma afirmação concreta. Nada de "Oi, gente", "Hoje vou falar sobre", "Você sabia".
- Promete algo que o post entrega. Gancho que não cumpre derruba o tempo assistido e o deslize.
- Específico vence genérico: cena, número com fonte, erro nomeado.
- Antecipe o que vale mandar para alguém ou salvar.
- Os tipos de gancho da marca estão na seção 6 da SKILL.md e na seção 7 de `diretrizes/evidencia.md`.

## 5. Reels (quando voltarem)

- O gancho vai **falado e escrito na tela** nos 3 primeiros segundos: muita gente assiste sem som.
- A palavra-chave aparece na tela no começo (ajuda retenção e busca).
- Legenda queimada no vídeo, dentro da área segura; não depender da legenda automática.
- Duração padrão de 15 a 30 s, a não ser que o roteiro peça mais (duração por funil em `references/narracao-broll.md`).
- Um pedido principal (mais uma pergunta, se couber), por volta de 70% do vídeo ou 5 s antes de onde as pessoas costumam sair.
- Vídeo original: sem marca d'água de TikTok ou CapCut, sem repostar conteúdo de outros.
- Reels de teste (Trial Reels) para testar gancho com quem não segue, antes de publicar para todos.
- Diagnóstico: muita visualização e pouco seguidor = o assunto não ficou claro; saída antes de 3 s = gancho fraco.

## 6. Conferência (antes de entregar)

- [ ] Um pedido principal, o mesmo no slide final e na legenda; no máximo uma pergunta de conversa junto.
- [ ] `palavra_chave` nos primeiros 125 caracteres da legenda.
- [ ] Até 5 hashtags, de nicho.
- [ ] O gancho promete o que o post entrega.
- [ ] Dá vontade de mandar para alguém ou de salvar?
- [ ] Nenhuma isca da lista da seção 2.

A revisão automática (`render/revisar.py`) barra, desde 28/12/2026: mais de um pedido principal na legenda, isca de engajamento, palavra-chave fora
dos primeiros 125 caracteres, mais de 5 hashtags.
