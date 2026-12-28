# SerraOS · Piloto 01 · Rodada 3 — prova no PC

28/12/2026 · Prova 0.2.1 sobre a base 0.7.5-1 · **Todos os itens aprovados por Fernando, com uma ressalva de consistência** · Prova já removida · Nada publicado

## Resultado

Mídia, Bluetooth, grade e transparência funcionaram no PC como na VM, com controle e fones reais e a 165 Hz. O PC voltou à base sem nenhuma diferença. Fernando achou as telas ótimas, mas sente que elas **destoam da Central de Controle**, sobretudo pela cor.

## Revisão e ambiente

- Pacote `serraos-prova-bandeja 0.2.1-1`, SHA-256 `caaa85f9…4c82c`: o mesmo arquivo da bateria completa da rodada 2, não uma nova montagem.
- Plasma 6.8.4, Qt 6.12.1, Firefox 162.0.1, Wayland, 2560 × 1440 a 165 Hz, escala 1.
- Tema claro com troca automática ligada, vidro Médio, sem estilo pessoal.
- Ligar, desligar e a volta de emergência foram ensaiados antes na VM. Prova ligada das 12h48 às 13h14.

## Teste de Fernando

| Passo | Resultado |
|---|---|
| 1 · Reprodutor: pausar, retomar e avançar no Firefox | Aprovado |
| 1 · Firefox e Haruna: trocar a fonte e fechar a escolhida | Aprovado |
| 2 · Controle Xbox: lista atualiza e controle responde | Aprovado |
| 2 · Fones Philips: som | Aprovado |
| 3 · Grade pela seta, sem sobra vazia | Aprovado |
| 3 · Alternar painéis a 165 Hz: sem salto, piscada ou atraso | Aprovado |
| 3 · Maximizar e restaurar; miniaturas da Dock | Aprovado |
| 4 · Médio, Desativado e Alto no reprodutor, no KRunner e no volume | Aprovado |
| 4 · Cidade do Tempo preservada | Aprovado |
| Opcional · Troca claro/escuro com um aviso aberto | **Inconclusivo.** "Não sei se entendi bem o teste, mas me pareceu OK" |

O tema escuro não aparece em nenhum print do PC.

## Volta à base

| Conferência | Resultado |
|---|---|
| Versões, tema, troca automática, estilo e vidro | Iguais aos do começo |
| Arquivos de configuração comparados | Nenhuma diferença |
| Tamanho da bandeja | 432 × 432 antes e depois |
| Sobras da prova | Nenhuma |
| Quedas do Plasma, do KRunner, do KWin ou do Firefox | Nenhuma |
| Avisos da prova no diário | Nenhum |
| Mídia nativa, KRunner e cidade do Tempo, vistos por Fernando | OK |

## Ressalva de Fernando: consistência com a Central

> "apesar dessas telas terem ficado ótimas, elas parecem destoar um pouco da central de controle. [...] a central não está seguindo a cor de destaque do sistema, ela é sempre azul e acho que seria melhor que seguisse a cor. Mas não sei se é só isso"

A prancha PC/04 coloca as três janelas lado a lado. Medido nos prints dele:

| Aspecto | Central | Bluetooth, Volume e grade |
|---|---|---|
| Vidro | `#EDF0EF` | `#EDF0EF`: **igual** |
| Cor de destaque | Azul fixo `#155E99` | A do sistema, `#B1912C` no papel atual |
| Conteúdo | Cartões claros | Direto no vidro, com linhas |
| Barras e chaves | Desenho do SerraOS | Desenho do KDE |
| Título | Mais forte | Mais fino |

**O azul não é só da Central.** Ele vem de `painel/qml/Cores.qml`, usado também pelo calendário, pelos controles das miniaturas e pelo Reprodutor de mídia do piloto. Por isso, com a prova, o botão azul da Mídia fica logo abaixo do traço dourado da bandeja.

### Sugestão técnica, com a concordância de Fernando

Seguir a cor de destaque do sistema a partir desse arquivo único, sem mudar o desenho dos painéis. Fernando quer ouvir a direção antes. Três cuidados:

1. **Contraste.** O dourado puro tem 2,67∶1 sobre o vidro claro, abaixo de 3∶1. Mantendo o tom e ajustando só a luminosidade:

| Tema | Barras e botões (3∶1) | Texto e símbolos finos (4,5∶1) |
|---|---|---|
| Claro | `#A58729` | `#826B20` |
| Escuro, sobre `#26333F` | `#B1912C` já atende (4,27∶1) | `#B7962E` |

   São contas sobre a cor sólida ou lida no print, não um desenho testado. A regra precisa valer para qualquer cor, porque o destaque é tirado do papel de parede e muda com ele.

2. **Âmbar de alerta.** O aviso de saída usa `#945009` no claro e `#FFCF83` no escuro. Com destaque dourado, alerta e destaque ficam parecidos. É preciso outro sinal além da cor.
3. **Dock.** Os indicadores têm cores próprias já aprovadas: oliva `#343E16` no claro e azul `#82BAFF` no escuro.

### Perguntas para a direção

1. O destaque dos painéis do SerraOS passa a seguir a cor do sistema, com ajuste automático de contraste?
2. Os indicadores da Dock e os controles das miniaturas entram na mesma regra?
3. Cartões, barras, chaves e título: os painéis nativos se aproximam da Central na etapa de controles compartilhados?
4. A cor vem antes da integração do piloto, junto dela ou depois? Sugiro **antes ou junto**: assim a Mídia já entra coerente.

## Pendências mantidas

- Piscada do aviso na troca de tema: sem queixa no PC, mas inconclusiva.
- Para a integração: estilo externo em perfil descartável, nomes das oito variantes e troca automática de tema. Na VM, o ajudante deste teste se recusou a ligar com um estilo pessoal escolhido; o respeito a ele com a prova em uso ainda não foi ensaiado.
- Dicas do Breeze e nome completo na grade: controles compartilhados.
- Gesto de toque: diferença conhecida.

## Recomendação

Aprovar o Piloto 01 quanto a função, medidas, fluidez e transparência. Decidir a cor de destaque antes de integrar. Aguardo a avaliação para consolidar ou publicar.

## Imagens (pasta `PC`)

01: Mídia · 02: Bluetooth · 03: grade e volume · 04: comparação com a Central. Os nomes de um arquivo pessoal de vídeo foram borrados. Não houve prints novos da VM nesta rodada.
