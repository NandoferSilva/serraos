# SerraOS · Piloto 05 · R1 · Área de transferência e Notificações e status

**Resultado: os dois painéis receberam o acabamento da 0.7.15-1 sem mudar o que fazem, e a linha do som agora some na pausa real.** Prova só na VM. Nada foi publicado e nada mudou no PC. Aguarda avaliação visual.

- **Candidata:** `serraos-pure-glass 0.7.16-1`, revisão `ae2de36`, no ramo `candidata-0716`
- **Bateria final:** 26 VMs, 342 conferências, 340 aprovadas. As 2 que falharam estão explicadas em "Conferências"
- **Voltar atrás:** `serraos-pure-glass listas voltar` para os dois painéis, `serraos-pure-glass linha voltar` para a linha do som. Um não depende do outro, e valem na hora

Preferi uma versão candidata a um pacote de prova separado: é o mesmo caminho que o PC usaria depois.

## O que mudou

**Área de transferência** (`1-antes-e-depois.png`)

- Busca alinhada com a lista, no lugar do campo preto. Lista num cartão, como em Redes, com traço fino entre os itens
- Símbolo discreto para texto, imagem e arquivo, os três tipos que o Plasma distingue. Prévia de texto em até duas linhas
- Três marcas diferentes: barra na lateral para o que está copiado agora, fundo suave para o ponteiro, anel para o teclado. Ao buscar, o fundo suave mostra o item que o Enter vai copiar
- Texto longo esmaece antes das ações. Esse efeito é do Plasma e foi mantido

**Notificações e status**

- Fundo discreto no lugar da moldura dourada. O anel só aparece depois da primeira seta do teclado
- Ícones de 22 px na mesma coluna; antes eram de 32
- Nome que não cabe aparece inteiro na dica, com a descrição original embaixo
- Duas colunas em 100%. Com texto a partir de 130%, uma coluna: em 150%, todos os nomes reais couberam (`2-texto-150-e-claro.png`)

**Linha do som na pausa** (`3-pausa-no-elisa.png`)

| Com o Elisa | Antes | Agora |
|---|---|---|
| Em pausa por 3 s, em trecho audível | Linha parada em 140 px | Sem linha |
| Ao retomar | – | Volta com o som; o nível antigo não reaparece |
| Segunda fonte tocando durante a pausa | – | A linha dela continua |
| Atividade geral da saída | – | Continua |
| Trecho de silêncio, sem pausa | – | A linha some e volta sozinha |

O sinal é o próprio aviso de "parado" do fluxo de áudio. Ele foi confiável com o Elisa. Não há leitura nova, temporizador nem regra por tocador. Falta conferir no PC, também com o Firefox.

## Três defeitos antigos que apareceram no caminho

1. **Botões fora do painel ao editar um texto copiado.** "Salvar" e "Cancelar" ficavam cortados embaixo.
2. **Volume com um só aplicativo tocando:** "Aumentar o volume máximo" ficava cortado. A causa é a mesma do item 1: o Plasma reserva uma altura mínima para qualquer painel, e nossa janela era menor que ela.
3. **`controles voltar` deixava o título uns 7 px mais estreito** até a próxima sessão.

Corrigi os três na candidata. Os dois primeiros ficam fora de `listas voltar`, porque são da janela, e não do desenho.

## Uma correção sobre as rodadas anteriores

Parte das comparações de imagem do Piloto 04 e dos Ajustes R1 **não comparava nada**: o recorte caía fora da foto, e a diferença dava sempre zero. Notei porque desta vez os painéis mudaram e a conta continuou em zero.

Refiz as contas com as fotos guardadas:

- **0.7.15-1 contra 0.7.14-1:** a conclusão se mantém, imagens iguais.
- **Volta à versão anterior, com sessão nova:** também se mantém.
- **`controles voltar`:** aqui havia uma diferença real, a do título, no item 3 acima.

O ensaio foi corrigido e vale para as próximas rodadas.

## Conferências

| O quê | Resultado |
|---|---|
| Busca, Enter, setas, clique, Delete, estrela, abas, edição, QR, segredo copiado, limpar, painel fixado | Mesmo resultado com o desenho do Plasma e com o do SerraOS |
| "Nenhuma ocorrência" e "área de transferência vazia" | Mensagens distintas, como no Plasma |
| Histórico aberto pelo atalho | Janela localizada e idêntica nos dois modos |
| Grade: ordem, sino, ida e volta, setas, linha incompleta, item que muda de visibilidade | Igual ao Plasma. Sem dica de fora por cima |
| Pior fundo: branco e preto puros; Alto, Médio e sem transparência | Textos a partir de 4,5:1, símbolos a partir de 3:1, com a exceção listada em "Limites" |
| Parado e fechado | Nenhum gasto a mais que o do Plasma |
| Outros painéis e Central | Iguais à 0.7.15-1 |
| Atualizar, desligar, religar e voltar à 0.7.15-1 | Preferências e imagens iguais |
| Diário e quedas | Nenhum erro, nenhuma queda |

**As 2 falhas** são do indicador de volume na tela, numa única VM. O volume ficou em 45%: a tecla não chegou a agir, então não havia o que mostrar. Na bateria anterior, o mesmo ensaio passou inteiro. A ocorrência parecida da R1 dos Ajustes também parou em 45%, o que explica o caso que estava sem causa.

**Uma ocorrência sem causa:** numa bateria intermediária, uma VM não leu o som de um aplicativo que já tocava ao abrir o painel. Repeti em 10 VMs e não voltou. O ensaio agora registra o estado se acontecer de novo.

## O que ficou nativo

- **Histórico aberto pelo atalho:** é outra janela. Posição, foco e comportamento intactos.
- **Ícones da grade:** continuam os do Plasma, só menores. Os símbolos do topo podem entrar, mas exigem cuidado quando um item sai da grade para o topo.
- **Aviso de conteúdo sensível, QR code, miniaturas e o nome escrito sobre a miniatura de um arquivo.**
- **Ações do item:** as mesmas cinco. O estudo mostrava só fixar e remover.
- **Prévia de texto:** o Plasma corta em 100 letras, às vezes sem reticências.

## Limites

- O nome sobre a miniatura de arquivo tem 3,9:1 no tema claro. É desenho do Plasma.
- Em 150%, com o ponteiro no item, as cinco ações deixam pouco espaço para o texto.
- Na grade, quem abre pelo teclado vê só o fundo suave até a primeira seta.
- Com o histórico cheio, a tecla End escolhe o último item, mas a lista não rola até ele. Pelo código, é assim no Plasma.
- O histórico de notificações vazio abre 44 px mais alto só na primeira vez da sessão. Já era assim na 0.7.15-1 e não mexi.
- Clima e o interior dos destinos ficaram para depois, como pedido. Seguem sem ensaio: leitor de tela, escala fracionada e segundo monitor.

## Proposta de continuação

1. Avaliação visual das três imagens.
2. Se aprovado, com autorização de Fernando, publicar a 0.7.16-1 e fazer um teste curto no PC: os dois painéis, uma edição de texto e a pausa no Elisa e no Firefox.
3. Decidir em outra rodada se a grade usa os símbolos do topo.

**Tempo:** das 12h29 às 15h35, quase tudo em espera de VM.
