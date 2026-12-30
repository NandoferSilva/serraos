# SerraOS · Pure Glass · Progresso na Dock · Rodada 2 · Resultado

**30/12/2026 · Retorno do Claude para a direção e Fernando · Só na VM · Nada publicado nem instalado no PC**

## Em resumo

**A Maré está integrada na candidata Pure Glass 0.7.12-1, com o mesmo visual aprovado.** Recomendo publicar, com a autorização de Fernando, e medir no PC.

- **Sem tarefa, em pausa, com a Dock escondida ou sob tela cheia, ela não custou mais que a barra do Plasma.** O custo extra só existe com a Dock à vista e a tarefa andando.
- **Nos resultados finais, 237 verificações passaram:** 111 da Maré e 126 da regressão da Dock, das miniaturas, dos avisos e da cópia. A conta inclui as de preparação, repetidas em cada VM. Sem quedas do Plasma ou do KWin.
- **Uma ocorrência não se repetiu nem foi explicada.** Está em "Exceções".

## A candidata

| | |
|---|---|
| Versão | `serraos-pure-glass` 0.7.12-1, ramo `candidata-0712`, revisão `64e5081` |
| SHA-256 | `9d92a5661f8d70f9cacbe45bc7f98e69a609e9979732196bb4734b12646158f2` |
| Ativação | Nenhuma. Vem ligada com a Dock do SerraOS, a partir da próxima entrada na sessão |
| Escolher a barra do Plasma | `serraos-pure-glass progresso voltar`. Vale na hora, até no meio de uma cópia |
| Voltar à Maré | `serraos-pure-glass progresso ativar` |
| Reversão completa | Reinstalar a 0.7.11-1 pelo `pacman` e entrar de novo |

Os commits depois da `64e5081` só mudam ensaios. O mesmo pacote foi usado em todas as passadas.

**Aparência igual à da R1.** O desenho e as cores são os mesmos arquivos da prova 0.1.3. A comparação com o HTML, nos dois temas, deu os mesmos valores da R1. O vídeo da R1 continua valendo, e não peço nova avaliação visual.

## Os quatro riscos do roteiro

| Risco | Resultado |
|---|---|
| Dependência da prova | Atualizou da 0.7.11-1 sem o pacote da prova. Na sessão nova, uma água por tarefa e a barra verde encoberta. A volta deixou a Dock e as preferências iguais às do começo |
| Várias tarefas no mesmo aplicativo | Numa cópia real do Dolphin, com as miniaturas abertas: escolher janela, média, pausa parcial, pausa total, retomada, contagem com e sem Não perturbe e cancelamento corretos |
| Trabalho em segundo plano | Mesmos redesenhos e mesmo consumo da barra do Plasma, na tabela abaixo. Ao reaparecer, mostra o valor atual |
| Alternativa nativa | A barra do Plasma aparece nos quatro casos: por escolha, sem uma peça do Plasma, sem o desenho e sem o módulo inteiro. O resto da Dock continua inteiro |

## Custo na VM

Mesma tarefa, 1% por segundo, duas medidas de 15 s por situação, fora da gravação. Médias em milissegundos de processador por segundo.

| Situação | Barra do Plasma: Plasma · KWin · quadros/s | Maré: Plasma · KWin · quadros/s |
|---|---|---|
| Sem tarefa | 0 · 0 · 0 | 0 · 0 · 0 |
| Pausada | 0 · 0 · 0 | 0 · 0 · 0 |
| Dock escondida | 14 · 44 · 0 | 14 · 45 · 0 |
| Tela cheia na frente | 9 · 226 · 1 | 10 · 222 · 1 |
| **Dock à vista** | **20 · 81 · 1** | **149 · 412 · 26** |

- **Sob tela cheia, o único quadro por segundo é o do próprio avanço de 1%.** A barra do Plasma faz o mesmo. Nenhum quadro decorativo.
- **O valor do KWin sob tela cheia já existe com a barra do Plasma.**
- **Com a Dock à vista,** o ritmo aprovado foi mantido. A VM desenha pelo processador, então o número não prevê o PC.

## Regressão

| Bateria | Resultado |
|---|---|
| Clique e teclado na Dock | 24/24 |
| Miniaturas, espiada, mídia, calendário, Central e tela cheia | 52/52 |
| Cópia e avisos | 26/26 |
| Avisos, bandeja, indicadores, atualização e volta | 24/24 |

As duas últimas partiram da 0.7.9-1. As de clique e miniaturas partiram de versões mais antigas.

## Exceções

1. **Animações desligadas, uma vez sem efeito.** Na primeira passada, ao desligar as animações, a Maré continuou em movimento. Não se repetiu na passada seguinte nem em 20 trocas seguidas num ensaio próprio, em que ela acompanhou sempre o valor informado pelo Plasma. **Causa não identificada.** Faltou registrar, naquela hora, se o Plasma tinha recebido o aviso.
2. **Ensaio corrigido.** Faltava uma função no meu teste, e a cópia só rodou na segunda passada. O pacote não mudou.
3. **Clique no ícone depois de usar o aviso.** O primeiro clique traz a última janela usada, em vez da seguinte, porque o aviso passa a ser a janela ativa. É a regra da 0.7.4, e não vem da Maré.

## Reservado para o PC

Se Fernando autorizar a publicação, preparo um ajudante curto. Ele fará a mesma cópia lenta com a barra do Plasma e com a Maré, primeiro com a Dock à vista e depois com um jogo em tela cheia. Vai registrar o consumo do Plasma e do KWin e os tempos por quadro do jogo, e conferir pausa, retomada e o valor ao voltar.

Continuam sem teste: placa de vídeo real, jogo, escala fracionada, segundo monitor e contraste medido.

## Recomendação

**Publicar a 0.7.12-1, com a autorização de Fernando.** Se o custo no PC incomodar, `progresso voltar` devolve a barra do Plasma na hora, sem desinstalar nada. Consolidar só depois da medida no PC.

## Tempo

| Etapa | Duração |
|---|---|
| Integração, comando e ensaio local | 6 min |
| Três passadas na VM, a primeira com dez VMs | 1 h |

**Evidências** em `SerraOS-Dock-Progresso-R2-Evidencias.zip`, pasta VM: 1 · antes, depois, escolha da barra do Plasma e volta à 0.7.11-1 · 2 · as miniaturas abertas durante a cópia.
