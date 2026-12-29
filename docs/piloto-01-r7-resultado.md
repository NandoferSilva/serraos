# SerraOS · Piloto 01 · Rodada 7 — 0.7.6-1 publicada e conferida no PC

28/12/2026 · **Publicada e instalada, com tudo funcionando.** Fernando pediu três ajustes de acabamento. Por isso, ainda não registrar como consolidada.

## Publicação

- Autorizada por Fernando às 20h46. Revisão `3e37220`, **o mesmo pacote da rodada 6**, só assinado pela fábrica.
- SHA-256 completo, igual no registro do ensaio, no índice do canal e no arquivo baixado: `1f56705e302cc2b407df3066b44f3edcf8090676999589b2a8f4d82c9f9caa1f`.
- Assinatura do pacote e do índice conferidas com a chave da distro. O teste automático de instalação passou.

## No PC

| Conferência | Resultado |
|---|---|
| Versão | 0.7.6-1, 231 arquivos, nenhum alterado |
| Ativação da bandeja | Feita com um comando, sem erro |
| Avisos da bandeja no diário, quedas do Plasma, KWin ou KRunner | Nenhum |
| Também atualizado | KWin 6.8.4-3; Plasma segue 6.8.4 |

| Item | Resposta de Fernando |
|---|---|
| 1a · Destaque na primeira abertura | OK |
| 1b · Pausar, retomar e avançar | OK |
| 2a · Não perturbe, hoje, repetir em Médio | OK |
| 2b · Conectar no escuro | **Ressalva:** "Deu pra perceber o fundo, será que ele é mesmo necessário?" |
| 2c · Conectar em Alto, com janela branca atrás | **Mesma ressalva** |
| 3a · Grade e Área de transferência | OK |
| 3b · Mídia e miniaturas | OK |

Nada pede reversão. O PC fica na 0.7.6-1.

## Os três ajustes

### 1. O fundo atrás das letras coloridas

Fernando está certo: **no uso dele o fundo não é necessário.** Medi no print dele com vidro Alto e janela branca atrás, o caso difícil do teste (PC/01):

| Conectar | Com o fundo | Sem o fundo |
|---|---|---|
| Philips | 6,2∶1 | 5,1∶1 |
| Xbox | 5,6∶1 | 4,4∶1 |
| Uso comum, escuro e claro | 7,5 e 8,1 | 7,2 e 8,1 |

O valor sem o fundo é a mesma letra contra o cartão ao lado. Ele só faz falta com branco ou preto puros atrás do painel inteiro, onde a conta dá 3,6∶1 no escuro e 3,9∶1 no claro, em Alto.

**Recomendo tirar o fundo de todos os lugares** (Conectar, Não perturbe, Bluetooth, hoje, repetir) e voltar ao desenho que ele aprovou na rodada 5, aceitando essa exceção. O ajuste do trilho das barras fica. A alternativa é deixar Conectar na cor neutra do texto, que lê melhor, mas perde a cara de ação.

### 2. "Pausar" e "Reproduzir" por escrito na Mídia

A lembrança dele procede. Na prévia aprovada, o botão com texto só aparecia no exemplo **"Ao vivo"**. Eu o estendi a toda fonte que só oferece pausar, como um vídeo avulso, e isso não ficou claro nos relatórios (VM/01).

**Recomendo o botão redondo só com o símbolo em todos os casos**, como na miniatura. O nome continua na dica e para o leitor de tela.

### 3. Miniatura mais larga quando há reprodutor

Pedido novo: manter a proporção de tela larga também com os controles. Hoje o cartão passa de 225 × 174 para 225 × 249 e fica quase quadrado. Duas propostas, em simulação (Simulacao/01):

| | Cartão | Largura ÷ altura | O que muda |
|---|---|---|---|
| Hoje | 225 × 249 | 0,90 | — |
| A | 225 × 211 | 1,07 | Botões e volume em uma linha; sai o número do volume |
| **B** | **302 × 249** | **1,21** | Uma linha, imagem de 272 × 153 e a mesma altura de hoje |
| Sem reprodutor | 225 × 174 | 1,29 | — |

**Recomendo a B.** É a que mais se aproxima da miniatura comum, mantém o número do volume e a imagem do vídeo cresce.

## Perguntas para a direção

1. Tirar o fundo em todos os lugares e aceitar a exceção em branco e preto puros?
2. Botão só com o símbolo também em "Ao vivo"?
3. Miniatura: A, B ou outro desenho? E num grupo com duas janelas, só a que tem reprodutor fica mais larga, ou as duas crescem juntas para alinhar?

Com as respostas, eu junto os três ajustes em uma candidata **0.7.7**, ensaiada na VM antes de publicar.

## Não exercitado no PC

Virada automática de tema com painel aberto, aviso de saída, estilo externo e a volta à 0.7.5-1. Todos passaram na VM.

## Observação para os ensaios

O ensaio da Área de transferência já localiza a janela antes de medir, como a direção pediu. A mudança ainda não rodou.
