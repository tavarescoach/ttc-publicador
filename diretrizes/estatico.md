# Estático v2: publicação de valor individual (26/11/2026)

> **Foto e arte: siga `diretrizes/arte.md` (Direção de Arte v1, 28/12/2026).** Ela ganha das regras de foto deste arquivo quando houver conflito: três checagens (tema, emoção, cena), cota 60% Luan / 40% banco, `foto_brief` e `foto_motivo` em todo pedido, etiqueta com a palavra do tema.


Decisão do Luan em 26/11/2026. Substitui o "estático das 7h com foto do famoso como gancho do carrossel".
Doc completo (com o banco de frases) no Project: `claude/estatico-v2.md`.

## A ideia

O estático entrega uma ideia completa num só olhar, tirada da ficha da persona (`personas.md`). Ele não anuncia o
carrossel, não usa famoso e não tem MÉTODO. A pessoa da notícia vai para a capa do carrossel das 12h.

## Dois testes (obrigatórios)

1. **Vale sozinho:** se a pessoa só vir esta imagem, ela leva alguma coisa?
2. **Reconhecimento ou envio:** ela se vê na frase ou mandaria para alguém?

## Função (uma por estático) e escada do ciclo

| Função | Campo da ficha | Dia do ciclo |
|---|---|---|
| `dor` | Dores / problema interno | D1 |
| `erro` | Erros | D2 |
| `crenca` | Vilão (crença ou hábito) | D2 |
| `objecao` | Objeções | D3 |
| `valor` | Manifesto ("Corpo forte, evolução sem acaso.") | D3 |

A persona alterna por ciclo (Rafael, Thiago; variação feminina em ~30% dos ciclos).

## Texto

- Frase de até 12 palavras: até 3 linhas brancas (`frase_branca`, quebras com `\n`) + 1 linha vermelha com o desfecho (`frase_vermelha`).
- Uma ideia só. O vilão é crença ou hábito, nunca pessoa, marca ou colega.
- Nada de número com prazo, aluno inventado, alarme de saúde ou escassez falsa. Sem travessão.
- Voz informal liberada (é o gancho do post).

## Foto e horário (auditoria de 05/12/2026)
- **Só foto do Luan, com o rosto visível**, do acervo (`midia/<dia>/acervo-N.jpg`, `foto-pessoal.jpg` do ciclo ou `drive:<id>`). Foto de banco, de costas, sem rosto ou de aluno sem autorização barra. Os 7 estáticos v2 sem rosto fizeram mediana 87; o único com o Luan, 530.
- **Sempre às 07:00.** O teste de 07h/09h/11h terminou: 09h e 11h fizeram mediana 82.
- No dia do Dor → Movimento, ele ocupa as 07h e não há estático.

## Arte (padrão aprovado: post "ERRO")
- Fade da foto para o marinho #07112A (27/11/2026), igual às capas do carrossel; nunca para preto puro.

Modelo `render/estatico-v2.html`, 1080×1350: foto de fundo inteira (do Luan, com o rosto; o fade escurece a parte
de baixo), logo LT no alto à esquerda, bloco no terço inferior com traço vermelho, etiqueta da função,
linhas brancas em Roboto Condensed e a última linha em vermelho; @tavarescoach no rodapé. A fonte se ajusta sozinha
para caber. Referência no Canva: "Estáticos v2 — 6 exemplos (padrão ERRO)" (DAHcD3ZeCV0).

## Legenda

1ª linha: voz do Luan, sem abrir com "Eu" (05/12/2026). Depois Cena, Causa (com fonte se for afirmação científica), Movimento. Fecha com CTA de
transição ("salva…", "manda para…") + "me manda <PALAVRA> no direct que…" com o motivo (palavra ligada ao tema, nunca MÉTODO) + 3 a 5 hashtags.

## Horário

07:00 fixo desde 05/12/2026 (fim do teste de horário: 07h mediana 267, 09h e 11h mediana 82).

## Pedido

```json
{"formato": "estatico_v2", "id": "v2-<dia>-estatico", "data", "quando", "tema", "funil": "topo",
 "pauta": "<a frase inteira>", "funcao": "dor|erro|crenca|objecao|valor", "persona": "rafael|thiago|feminina",
 "campo_ficha": "<item da ficha>", "angulo_complementar": "<o que ele diz que o carrossel do dia não diz>",
 "frase_branca": "linha 1\nlinha 2\nlinha 3", "frase_vermelha": "desfecho.", "foto": "<URL do bucket>",
 "foco": "center 30%", "legenda": "..."}
```

## Revisão (`render/revisar.py`, `revisar_estatico_v2`)

Barra: campo obrigatório vazio, função fora da lista, sem foto, frase com mais de 12 palavras, referência a outro post
("veja", "às 12h", "no próximo post", "arrasta", "no carrossel"), MÉTODO na arte ou na legenda, número com prazo na
frase, famoso no pedido. Desde 05/12/2026 (`revisar_auditoria_1205`): foto que não é do Luan, foto sem rosto ou de
aluno sem autorização, horário diferente de 07:00, legenda abrindo com "Eu", convite sem motivo. Avisa: frase com duas ideias.

## Medição

Salvamentos + compartilhamentos por mil de alcance, comparados com os últimos 10 estáticos de prévia. Reavaliar
depois de 10 estáticos v2, por função e por persona.
