# SerraOS · Pure Glass · Piloto 03 · Rodada 2 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · prova no PC, das 21:50 às 22:00, e passagem dirigida na VM · nada publicado · PC de volta à 0.7.9-1**

## Em resumo

**Fernando aprovou os quatro momentos no PC, e a volta foi completa.** Sem quedas, sem ação no lugar errado e sem mudança de preferências. Antes de integrar, há três ajustes a fazer: um veio do uso no PC e dois da VM.

## Prova no PC

Pacote `serraos-prova-avisos` 0.1.0, revisão `6322e86`, SHA-256 `f6467e44…4e7628`, igual ao da R1. Plasma 6.8.4, 2560 × 1440 a 165 Hz, tema escuro com troca automática, vidro Médio. Avisos embaixo, à direita, na tela DP-1. Não perturbe desligado.

| Momento | Resultado |
|---|---|
| 1 · Dois avisos | **Aprovado.** Um expirou com o ponteiro sobre o outro. O que ficou respondeu uma vez, no destino certo. Distância até a Dock e a borda: 15 px |
| 2 · Spectacle | **Aprovado.** Imagem inteira, botões fora dela e Anotar abriu uma vez |
| 3 · Dolphin | **Aprovado na segunda tentativa.** A pausa parou a porcentagem, foi uma tarefa só até o fim e os detalhes abriram. Na primeira, a seta errada recolheu o aviso (ajuste 1) |
| 4 · Histórico aberto | **Aprovado na segunda tentativa.** O painel ficou inteiro, o aviso flutuou longe dele e respondeu uma vez. O desfoque acompanhou a altura, sem salto. Na primeira, Fernando havia fechado o painel antes de o aviso chegar |

- **Nenhum teste precisa ser refeito.** As segundas tentativas cobrem o que faltou nas primeiras.
- **Volta:** Fernando conferiu o aviso e o histórico nativos. Os 245 arquivos da 0.7.9-1 estão íntegros, e bandeja, indicadores e configurações, iguais aos do começo.

## Ajustes antes de integrar

| # | O que aconteceu | Proposta | Custo |
|---|---|---|---|
| 1 | **Duas setas parecidas no aviso da cópia.** A do alto recolhe o aviso e a de baixo abre os detalhes. Fernando clicou na do alto e o aviso sumiu. O Plasma usa ali o símbolo de minimizar, e a troca pela seta foi escolha minha | Trocar a do alto por um traço de minimizar, com a dica "Minimizar" | Baixo |
| 2 | **O arquivo concluído não pode mais ser arrastado.** No Plasma, soltar o ícone numa pasta do Dolphin abre o menu de mover ou copiar, e o arquivo chegou ao destino. Na prova, não há o que arrastar, no aviso nem no histórico | Devolver o ícone à direita do texto, com o componente de arrastar do próprio Plasma. O clique abre o arquivo, como no nativo | Baixo a médio, com um ensaio de arraste na VM |
| 3 | **Tab percorre as ações do histórico da direita para a esquerda.** No Plasma é da esquerda para a direita | Corrigir a ordem, sem mudar o desenho | Baixo |

## Passagem dirigida na VM

- **Teclado no histórico:** Tab e Shift+Tab alcançam Detalhes, Pausar, Cancelar, fechar e as ações, com foco visível e o nome na dica. Espaço em Pausar para a cópia, e o foco fica no mesmo botão, agora Continuar.
- **Teclado no aviso flutuante:** o Tab não chegou aos botões, nem com a prova nem no Plasma. O ensaio tinha outro aviso na tela, então considero inconclusivo.
- **Cancelar e pausar:** são distintos na forma, no nome e na dica. Continuam vizinhos, e cancelar não pede confirmação, como no Plasma.
- **Grupos com cinco avisos:** **o ponteiro consegue mostrar todos.** Na primeira abertura, o Plasma mostra três, sem botão. Ao reabrir o painel aparece "Mostrar mais 3", e o clique mostra os cinco. É igual com e sem a prova, então não contornei.
- **Aviso crítico:** a prancha traz os dois temas e uma versão sem cor. O símbolo ao lado da origem continua legível sem cor.
- **Gráfico de velocidade:** pelo código, é uma peça separada do Plasma, que recebe só os dados da tarefa. Dá para tentar colocá-lo em Detalhes, a custo baixo. Ainda não ensaiei.

## Uma regra que precisa de decisão

**O Plasma não informa quando uma ação é destrutiva.** A prova recebe só o nome e o texto do botão, então não há como garantir a regra em todos os casos.

**Recomendo destacar só o que é reconhecidamente seguro:** Responder, abrir o arquivo ou a pasta e ações do Spectacle. Qualquer outra ação única ficaria neutra. A alternativa é uma lista de palavras como "Excluir" e "Remover", que falha com textos novos ou em outro idioma.

## Ainda não verificado

- **Jogo em tela cheia no PC:** sem retorno nesta rodada. Fica para a candidata.
- **No PC:** tema claro, Não perturbe ligado durante a cópia e o indicador do topo depois dela.
- **Leitor de tela.**

## Tempo

| Etapa | Duração |
|---|---|
| Preparar o ajudante e as verificações, com duas passadas na VM | 30 min |
| Prova no PC | 10 min |

A primeira passada na VM pegou um erro no ajudante: o programa que mandava os avisos fechava os dois sozinho no fim do tempo, e isso mascararia o teste do ponteiro.

## Sugestão para a próxima rodada

Na VM, fazer os três ajustes, a regra do destaque e o gráfico, se a direção quiser. Depois, integrar numa candidata, com jogo e tema claro na conferência do PC.

**Evidências** em `SerraOS-Piloto-03-R2-Evidencias.zip`: na pasta VM, o aviso crítico, o foco do teclado e o arquivo concluído. Na pasta PC, o print das duas setas.
