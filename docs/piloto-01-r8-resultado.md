# SerraOS · Piloto 01 · Rodada 8 — candidata com os três ajustes

29/12/2026 · Só na VM (2560 × 1440, Plasma 6.8.4) · **Pure Glass 0.7.7-1** sobre a 0.7.6-1 · Ramo `candidata-077`, revisão `45f0ce3` · SHA-256 `3a38fcc6…efb0` · Nada publicado, nada instalado no PC

## Resultado

**A candidata está pronta para a avaliação.** Os três ajustes estão no pacote, e todas as frentes passaram. A 0.7.7-1 entra sobre a 0.7.6-1 com a bandeja já ligada e **não pede nova ativação**.

O reinício do PC, que faltava da rodada 7, foi feito por Fernando em 28/12.

## 1. Miniaturas da Dock, opção B

A 100%, o cartão tem **302 × 249** e a área da imagem, **272 × 153**. Os controles ficam numa linha, com a porcentagem inteira em 100% (prancha 01).

| Situação | O que aparece |
|---|---|
| Sem controles disponíveis | Compacta, 225 × 174 |
| Uma janela com controles | 302 × 249, só com as ações disponíveis |
| Duas janelas, uma com controles | As duas crescem juntas, 595 × 249. Embaixo da outra não há nada desenhado |
| Duas fontes independentes | Mesma medida. Cada linha comandou só a sua janela |
| Um Firefox com duas janelas | Compacta, sem controles nem espaço reservado. A mídia segue no topo |
| 8 janelas, uma com controles | A forma nova ainda cabe em 2560 px |
| 9 janelas ou mais | As duas linhas de hoje, com todos os controles |
| 13 janelas | O mesmo, com rolagem. A última também se alcança pelo teclado |

- **Os botões não andam.** Pausei e retomei quatro vezes no mesmo ponto. Se Anterior e Próximo chegarem com o ponteiro nos controles, eles esperam o ponteiro sair.
- **Alvos.** Os botões têm o mesmo tamanho. **A trilha do volume ficou mais curta quando há Anterior e Próximo:** de cerca de 128 para 99 px. Sem os dois, ela tem cerca de 167 px.
- **Espiada.** Só começa na imagem. Nos controles, as outras janelas seguem à vista. Ao passar de uma imagem à outra, ela para por cerca de 30 a 45 ms, e o seletor não sai do lugar.
- **Tamanhos.** Conferida também a 125% de escala da tela. O texto a 150% foi visto só em captura.

## 2. Reprodutor da bandeja

O botão é o redondo de 46 px, só com o símbolo, **em todas as fontes**. Mantém a dica, o nome para leitor de tela ("Pausar" ou "Reproduzir") e o foco do teclado. Com uma ação só, o painel ficou 10 px mais alto, de 225 para 235. O texto no botão tinha sido uma extensão minha, sem aviso, do desenho de "Ao vivo".

## 3. Destaques sem fundo extra

Os fundos saíram de Conectar e Desconectar, dos símbolos de Bluetooth e Não perturbe, de hoje, de Repetir e de Aleatório. Discos, botões, barras e vidro não mudaram.

**O que ajustei na cor:** só a luminosidade. O texto clareou um pouco no escuro com vidro Médio e Alto; no Alto, o dourado foi de `#F0E5C1` para `#F4ECD2`. O símbolo dos botões marcados ganhou um passo a mais nos dois temas.

### Mínimos lidos na tela

| Peça | Uso comum | Claro, preto atrás | Escuro, branco atrás |
|---|---|---|---|
| Hoje | 4,64 | **3,98** | 4,81 |
| Não perturbe | 4,69 | 4,82 | **4,15** |
| Repetir ligado | 4,68 | **3,66** | **4,13** |
| Conectar e Desconectar | 7,14 | 4,82 | **4,28** |

"Uso comum" é o papel Mantiqueira e, exceto em Conectar, também um cinza médio liso. Os valores são ∶1.

- **O desvio ficou só nos extremos.** Abaixo de 4,5∶1 há apenas casos com preto ou branco puros atrás do vidro (prancha 04). **Para passar de 4,5∶1 ali, o destaque no escuro ficaria quase branco,** então fiquei com a cor.
- **Um ponto para decidir.** Na conta, Repetir e Aleatório ligados chegam a **4,2∶1** no limite da faixa comum, com um cinza claro ou escuro atrás. Nas cenas de uso comum medidas, o mínimo foi 4,68. Chegar a 4,5 na conta também desbota a cor.
- **Preenchimentos e barras:** nas 74 cenas, todos os pares contra o vidro e o trilho ficaram em 3,03∶1 ou mais. O símbolo sobre o preenchimento ficou em 4,64∶1 ou mais.

## 4. Ensaios

| Frente | Resultado |
|---|---|
| 0.7.6-1 com a bandeja ligada → 0.7.7-1 → 0.7.6-1 | Bandeja ligada em todas as etapas, escolhas intactas |
| Baterias de publicação da Dock | Clique 24/24, candidata 52/52, mídia 43/43 |
| Área de transferência, com a medição corrigida | Passou em todas as cenas |
| Cor, níveis, estilo externo, grade, calendário, Central e volta | Sem falha |

**Bateria completa: 402 conferências em 17 VMs, 399 aprovadas.** Olhei as capturas das três falhas antes de repetir:

- **Duas eram do Plasma.** Em algumas aberturas do Firefox, ele não fica sabendo de Anterior e Próximo. É a intermitência já conhecida, igual na versão nativa, e o estudo dela continua na fila.
- **Uma era do meu ensaio,** que calculava errado a altura do seletor com 13 janelas.

Repeti só esses trechos, com o mesmo pacote: **18 de 18**.

## 5. Tempo

| | Rodada 6 | Agora |
|---|---|---|
| Bateria inteira, com fila | 32 min, 14 VMs | **28 min, 17 VMs** |
| Mídia da Dock | 31 min, uma VM | 18,7 e 21,6 min, duas VMs |

- **Cobertura da divisão:** as duas VMs juntas têm exatamente as mesmas 43 conferências, e as sequências dependentes ficaram na mesma VM.
- **Preparação:** 30 min na etapa curta, dos quais 7 montando o pacote. As falhas dela eram do ensaio ou a intermitência acima, e o pacote não precisou mudar.
- **Repetição:** 15 min, só dos trechos citados.
- **Quem define a espera agora** é a bateria da candidata da Dock, com 26,6 min.

## Limites

- **Só na VM.** Falta ver no PC a forma nova, o botão e os destaques sem fundo.
- **Janela única pelo teclado.** O Enter na Dock traz a janela, como desde a 0.7.4. Os controles dela seguem só pelo ponteiro.
- **Piscada conhecida** (aviso aberto, troca de tema, Desativado): 0,15 e 0,17 s, sem piora.
- Segundo monitor, leitor de tela em uso real e gesto de toque seguem sem ensaio.

## Recomendação

Publicar a 0.7.7-1, com a autorização de Fernando, e conferir três coisas no PC: a miniatura com um vídeo e com duas janelas, o botão da Mídia e a página Bluetooth no escuro com vidro Alto sobre uma janela branca. Os avisos de volume, brilho e microfone e os controles compartilhados (opção C) seguem na fila.

## Imagens (pasta `VM`)

01: miniaturas antes e depois, em tamanho real, com o grupo misto · 02: grupos grandes · 03: botão da Mídia, com ação única · 04: destaques nos extremos, com Conectar no escuro sobre branco · 05: destaques em uso comum.

Nas duas miniaturas "Antes" da prancha 01, Anterior e Próximo faltam pela intermitência do Firefox, e não por diferença entre as versões.
