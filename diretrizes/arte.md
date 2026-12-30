# Direção de Arte v1 (28/12/2026, atualizada em 29/12/2026)

Vale para todo post de feed do @tavarescoach (estático, carrossel, Dor → Movimento, capa de reels) e para o story das 13h.
Ganha das regras de foto antigas quando houver conflito (inclusive a regra 1 da auditoria de 05/12: "estático só com foto do Luan").

## Por que existe
- Em 28/12 o estático "A balança desceu" saiu com uma selfie sorrindo na Torre Eiffel, e o carrossel sobre abdominal saiu com foto no deserto, de casaco. O estático não teve nenhuma curtida.
- A escolha da foto só conferia se o rosto do Luan aparecia, sem checar se a foto contava a mesma história que a frase.
- O acervo não sustenta posts de dor. Das 286 fotos etiquetadas: praia 38, viagem 35, natureza 14, TTC 9, treino 7. Expressões: rindo 79, sério 6.
- Evidência: num estudo com 24 mil posts do Instagram, a divergência de sentimento entre imagem e texto reduziu o engajamento (JAIS, 2025, vol. 26, n. 4). Texto de dor com foto sorrindo é exatamente esse caso.
- Instagram (30/04/2026): contas que repostam conteúdo alheio sem edição relevante saem das recomendações. Uma foto de banco dentro de uma arte nossa (texto, layout e marca) conta como design próprio, mas o perfil precisa ser majoritariamente feito por nós. Por isso a cota abaixo.

## 1. As três checagens (toda foto)
1. **Tema:** do que o post fala (barriga, carga, joelho, sono…).
2. **Emoção:** o que o leitor sente na frase (tabela 2). **Obrigatória.**
3. **Cena:** onde isso acontece (espelho, balança, academia, escritório, mesa).

A foto precisa acertar a emoção e mais uma das outras duas. Se não acertar, troque a foto. A regra nunca cede para "ter o Luan".

## 2. Função → emoção
| Função | Emoção na foto | Proibido |
|---|---|---|
| dor | sério, cansado, incomodado, olhando para baixo ou para o corpo | sorriso, pose de viagem |
| erro | esforço inútil, dúvida, fazendo o hábito errado | expressão de vitória |
| crença | pensativo, olhando número, balança ou espelho | festa, sorriso aberto |
| objeção | pressa: relógio, agenda, terno, notebook, carro | férias, praia |
| valor | treino forte, concentração, sorriso de conquista | cara de sofrimento |

## 3. Objetivo → cena e objeto
| Sigla | Cenas que funcionam |
|---|---|
| BAR | mão na barriga, fita métrica na cintura, balança, camisa marcando, abdominal no chão |
| PLA | barra parada, anilhas, caderno de carga, olhar frustrado no espelho |
| CAR | agachamento, terra, supino, mão no giz, barra carregada |
| DOR | mão no joelho, na lombar ou no ombro, mobilidade, aquecimento |
| AGD | relógio, agenda, terno, mochila de academia no escritório, treino curto |
| EXA | cardio, esteira, bicicleta, prato com comida de verdade (nada de hospital ou seringa) |
| ENE | cansaço no escritório, café, cama, despertador, caminhada de manhã |
| LON | homem de 45+ treinando força, escada, carregar peso, brincar com os filhos |

## 4. Cota: foto própria × banco
- **Meta da semana no feed: 60% foto do Luan, 40% banco** (até 8 das 21 peças).
- Sempre foto do Luan: foto pessoal das 20h, meme e Dor → Movimento. No slide "o que eu faço com meus alunos", foto do Luan de treino ou TTC; sem ela, banco só de objeto (6.1).
- Estático e capa de carrossel: vence a foto que cumpre as três checagens. Primeiro o acervo; se nenhuma foto dele passar, use banco.
- Nunca as duas peças da manhã e do meio-dia com banco no mesmo dia, a menos que o acervo não tenha nada coerente para o tema.

## 5. O que fica proibido
- Foto de viagem, neve, deserto, monumento, casaco ou pôr do sol fora das 20h (a não ser que o tema seja viagem).
- Sorriso em dor, erro, crença ou objeção.
- Banco que finge ser o Luan, o TTC ou um aluno.
- Banco com marca ou logo visível, corpo irreal de "fitspo", pose sensual, ou mulher como enfeite (o público principal é Rafael e Thiago).
- Banco de Unsplash+ (`plus.unsplash.com`): é pago. Só fotos gratuitas de `images.unsplash.com` ou `images.pexels.com`.
- Luz quente e saturada brigando com o marinho: prefira academia escura, luz neutra e roupa escura.
- A mesma foto de banco duas vezes em 30 dias.

## 6. Como escolher a foto de banco
- Homem de 30 a 50 anos, corpo comum ou atlético real, em cena do dia a dia.
- O rosto pode aparecer ou não; quando aparece, com a emoção da tabela 2.
- Prefira formato vertical ou quadrado, com o assunto no centro ou no terço superior (o texto fica no terço inferior).
- Não é preciso crédito na arte. Guarde `pagina_origem`.

## 6.1 Onde achar a foto de banco (atualizado em 29/12/2026)
1. **Primeiro `acervo/banco.json`:** fotos já conferidas, com objetivo, função e datas de uso. Não repita uma foto usada nos últimos 30 dias. Ao usar, acrescente a data em `usada_em`.
2. **Se nada servir, Pexels:** busque em `https://www.pexels.com/search/<termo em inglês>/?orientation=portrait`. O endereço da foto é `https://images.pexels.com/photos/<ID>/pexels-photo-<ID>.jpeg?auto=compress&cs=tinysrgb&w=2160`, com o ID do fim do link `/photo/...-<ID>/`. Ignore os "Sponsored Photos" (iStock, pago). Confira a foto antes de usar e acrescente-a ao `banco.json`.
3. O site unsplash.com recusa robôs; fotos do Unsplash só pelo endereço `images.unsplash.com` de uma foto já conhecida.
4. Slide 9 ("o que eu faço com meus alunos"): se não houver foto do Luan de treino ou TTC, use banco **só de objeto** (prancheta, anilha, caderno de carga), nunca outra pessoa no lugar do Luan.

## 6.2 Checagem automática (render/revisar.py, desde 29/12/2026)
A revisão barra, no estático, na capa e no slide 9:
- foto do acervo etiquetada como praia, viagem, natureza, evento ou restaurante;
- Luan rindo ou sorrindo em post de dor, erro, crença ou objeção;
- foto de banco sem `foto_motivo`.
Foto do acervo sem etiqueta de contexto gera aviso. Hoje são 160 fotos sem contexto: o robô "Listar acervo" deve etiquetar essas fotos primeiro.

## 7. Campos do pedido (obrigatórios em toda foto de estático e capa)
```json
"foto": "URL",
"foto_brief": "o que a foto precisa mostrar (emoção + cena), escrito ANTES de escolher",
"foto_motivo": "por que esta foto cumpre o brief",
"banco": "unsplash | pexels (só se for banco)",
"pagina_origem": "página da foto no banco",
"etiqueta": "palavra do tema em caixa alta (BARRIGA, DIETA, JOELHO)"
```
A revisão barra estático com foto de banco sem `foto_brief` e `foto_motivo`.

## 8. Copy da arte
- O assunto aparece nas três primeiras palavras. Em 1 segundo, quem não conhece o perfil sabe do que se trata.
- A etiqueta acima da frase é a palavra do tema (BARRIGA, DIETA), não a função (DOR, ERRO). Leitor não entende jargão de bastidor.
- Ao encurtar uma frase, o robô nunca tira o "você" nem a palavra do tema. Exemplo: "Você emagreceu na balança e a barriga continua igual" não pode virar "A balança desceu".

## 9. Referências de perfis
- **@brandsdecoded__:** foto escolhida pela cena da história, com design próprio por cima. A foto não precisa ser do autor; precisa ser a cena certa.
- **@sarriamatheus:** a dor aparece no corpo da pessoa na foto, não só no texto (base do Dor → Movimento).
- **@tavarescoachtrainingcenter:** carrosséis com foto em fade para o marinho (padrão de 27/11).
- **Jeff Nippard:** o rosto do autor aparece onde há experiência pessoal; a ciência é explicada com imagem do próprio assunto.

## 12. Onde estávamos errando (29/12/2026)
- Os posts de 30/12 foram escritos em 27/12, antes destas regras, e ninguém revisou as fotos da fila já pronta.
- As regras pediam coerência, mas a revisão automática não conferia: foto de viagem passava sem alerta.
- Não havia lista de fotos de banco nem caminho para buscá-las, então o robô voltava ao acervo de viagem.

## 10. Fotos que faltam no acervo (sessão no TTC, 4K, luz clara)
Sério ou cansado: no espelho de lado com camisa justa, mão na barriga, subindo na balança, medindo a cintura, deitado no chão depois do abdominal, mão na lombar, mão no joelho, sentado no banco olhando o celular.
Esforço: agachamento, terra, supino, remada, passada, carregando anilha.
Rotina: de camisa social com a mochila de treino, olhando o relógio, anotando carga, preparando a marmita, caminhando na orla de manhã.
Cada foto nova entra no `acervo/tags.json` com `expressao` e `contexto`. Quando esse banco existir, a cota de banco pode cair.

## 11. Como medir
- Todo post guarda se a foto é do Luan ou de banco (`banco` vazio = Luan).
- Depois de 20 posts, compare salvamentos + compartilhamentos por mil de alcance entre as duas origens e entre foto coerente e foto genérica.
- Se o banco ficar mais de 30% abaixo da foto do Luan coerente, a cota de banco cai para 25%.
