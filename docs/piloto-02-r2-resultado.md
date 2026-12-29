# SerraOS · Pure Glass · Piloto 02 · Rodada 2 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · prova no PC, das 13:18 às 14:26, e correção na VM · nada publicado · PC de volta à 0.7.8-1**

## Em resumo

**Brilho e jogo aprovados no PC. Mudo, microfone e sessão nova ficam pendentes.** A leitura do estado do som não carregou no PC, por uma falha minha. A causa foi achada, reproduzida e corrigida na VM (prova 0.1.1).

## Os quatro momentos

| Momento | Resultado no PC | Situação |
|---|---|---|
| 1 · Sessão nova e som | O indicador apareceu, numa janela só, sem saltos. O reinício não aconteceu: o PC está ligado desde as 10:26. Mudo e zero usaram o texto do Plasma | **Parcial** |
| 2 · Brilho do Dell | 75, 70, 65, 70 e 75%, com o monitor acompanhando. O valor inicial voltou | **Aprovado** |
| 3 · Microfone | O estado real esteve certo em todas as alternâncias. Ao reativar, Fernando acha que viu só o percentual, o que a falha explica | **Não validado** |
| 4 · Jogo em tela cheia | Leitura boa, jogo fluido, comandos recebidos, sem perder o foco | **Aprovado** |

- **Nome do monitor:** o Plasma não mandou o nome, como previsto para um monitor só.
- **Microfone por Fernando:** ele não tem tecla dedicada, ajusta pelas Configurações e quase nunca mexe. Sugeriu não dar tanto peso a este item.

## A falha

**O que houve.** O reprodutor de mídia do Plasma tem uma classe interna chamada `GlobalConfig`. O módulo de som do KDE tem outra, com o mesmo nome. Quando o reprodutor carrega antes, o Qt recusa a segunda na forma como eu a declarei. A leitura do som não entra, e zero e mudo voltam ao texto do Plasma.

**Por que a R1 não pegou.** Nenhum ensaio ligou a prova com um tocador aberto.

**O que continuou certo.** O aviso ficou no diário e o indicador seguiu funcionando, sem estado errado na tela.

**Correção.** Uma linha, a mesma solução que o KDE usa na barra de tarefas dele.

| Na VM, com tocador aberto | 0.1.0 | 0.1.1 |
|---|---|---|
| Silenciar o som | "Sem áudio" | "Mudo", com o nível guardado |
| Silenciar o microfone | "Microfone sem som" | "Microfone silenciado" |
| Reativar o microfone | "80%" | "Microfone ativado" |

A 0.1.1 também passou com o Plasma iniciando com o tocador aberto, com o tocador aberto depois e em sessão nova.

## Ensaio da 0.1.1

| | |
|---|---|
| Revisão | ramo `indicadores-01`, código em `9b1b913` |
| SHA-256 | `04be04ea3f80301691be913e9161167595f8cecd6a858b1d4e8697cc97f90d42` |
| Local | 69 de 69 |
| VM | 65 de 65 em cinco máquinas: tocador (duas), estados, volta e falta de peças |

**Uma queda do Plasma, no primeiro ensaio da correção.** Para alternar as versões, o ensaio gravou por cima da biblioteca em uso, o que o `pacman` não faz. Trocando do jeito certo, nenhuma queda em três máquinas. A pilha da primeira não foi guardada, então a causa é provável, não provada. No PC não houve quedas.

**Pedidos da direção atendidos.** O ensaio agora localiza a janela antes de ler pixels e separa os avisos provocados dos inesperados.

## Situação do PC após a volta

- Indicador nativo conferido por Fernando. Pacote retirado, sem sobras.
- 0.7.8-1 com 232 arquivos, nenhum alterado. Bandeja, miniaturas e preferências iguais.
- Microfone em 100% e brilho em 75%, como antes. O volume passou de 40 para 60%.

## Recomendação

**Integrar a 0.1.1 numa candidata 0.7.9 e ensaiá-la na VM.** O desenho, o brilho e o jogo já foram vistos no PC. O que falta cabe em dois itens curtos na conferência da candidata:

1. **Reinício** e tecla de volume logo após entrar.
2. **Silenciar com o Firefox tocando:** deve aparecer "Mudo".

O microfone pode ficar com a evidência da VM, pelo pouco uso. Se a direção preferir validar antes de integrar, a alternativa é repetir só esses dois itens com a 0.1.1 separada.

## Guardado para o Serra Icons

Os dois símbolos do microfone, em grafite e branco: `docs/referencias/serra-icons/` e `SerraOS-Microfone-Vetores.zip`.

Sem prints nesta rodada: a única divergência está descrita pelo diário.
