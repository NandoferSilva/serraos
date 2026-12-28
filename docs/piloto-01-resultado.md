# SerraOS · Piloto 01 · Mídia e Bluetooth na bandeja

28/12/2026 · prova reversível, só na VM · base 0.7.5-1 (`42fbcea`) · Plasma, KWin e libplasma 6.8.4, Qt 6.12.1

**Recomendação: avançar para o teste no PC, depois de responder às decisões do fim.** As três camadas funcionam juntas, nenhuma ação se perdeu e a volta devolve tudo. Nada foi publicado, instalado no PC ou levado para a versão estável.

Ensaio final: **127 conferências, 127 passaram**, em seis VMs. Algumas se repetem de propósito em cada VM (ligar a prova, procurar erros no diário).

## Como ficou

| Camada | O que a prova faz |
| --- | --- |
| Estilo | Fundo contínuo, fio de 1 px, cantos de 20 px e sombra suave, com as mesmas contas do calendário e da Central. Versões clara, escura e sólida. As faixas opacas do cabeçalho sumiram. Os blocos nos cantos da sonda eram a sombra passando por baixo do vidro; agora ela é recortada pelo contorno. |
| Moldura | Só na bandeja: 44 px do alto, 15 px da direita, altura pelo conteúdo e os quatro níveis de transparência. |
| Conteúdo | Painel próprio só na Mídia. O Bluetooth é o nativo, inteiro. |

## Medidas (escala 100%)

Largura útil **432**, de fora **448**: as margens reais do estilo são 8 px de cada lado, iguais à estimativa da prévia. A 150% de texto a largura continua 432, porque o mínimo do Plasma não cresce com a fonte; quem cresce é a altura.

| Painel | Altura de fora | Prévia |
| --- | --- | --- |
| Mídia, imagem larga | 452 (uma fonte) · 494 (duas) | 505 |
| Mídia, título longo | 473 | 525 |
| Mídia, capa quadrada | 350 (uma fonte) · 392 (duas) | 392 |
| Mídia, sem capa | 277 | 330 |
| Mídia, sem duração | 225 | 286 |
| Bluetooth, três aparelhos | 276 | 315 (dois aparelhos) |
| Bluetooth, vazio e desligado | 313 | 250 e 191 |
| Bluetooth, 40 aparelhos | 1305, com rolagem | sem cenário |
| Área de transferência · Volume · Grade | 219 · 286 · 175 | fora do piloto |

Com uma fonte só, o seletor não aparece, como pedido: vem daí a maior parte da diferença. O Bluetooth vazio e o desligado são mais altos porque o aviso é o nativo.

## Verificado na VM

**Material.** Nos quatro níveis, a força do vidro coincide com a do calendário, com diferença de até 0,02. Sem o desfoque do KWin o fundo fica sólido, e o vidro volta com ele.

**Conteúdo.** Imagem larga, capa quadrada, pequena, minúscula, ausente e quebrada; título longo com dica; sem duração, sem linha do tempo e sem "ao vivo". Cada botão e cada tecla testada deram **uma ordem, só ao tocador escolhido**. Também com duas fontes, com a fonte ativa encerrada e com Firefox e Haruna de verdade. O botão do meio e a roda no símbolo do topo continuam iguais.

**Janela comum.** Mídia → Bluetooth → Área → Volume → grade → Mídia, várias voltas, a 100% e a 150%: cada painel com a sua altura, canto parado, nada gravado. Voltar, fixar, Tab com anel de foco, Esc e clique fora funcionam.

**Vidro nas trocas.** Na conversa entre o Plasma e o KWin, **91 quadros da bandeja, nenhum com desfoque de outro tamanho**. A primeira abertura já nasce na medida certa. Isso falhava no começo e foi corrigido (folha 07).

**Recriação.** Quatro tocadores novos seguidos: sempre o nosso painel, na primeira abertura e ao trocar e voltar. O serviço de Bluetooth parado e religado traz a lista de volta.

**Bluetooth.** Vazio, 3, 14 e 40 aparelhos; aparelho que chega com o painel aberto; conectar; desligar e religar.

**Alcance.** KRunner, área pelo atalho, aviso, volume na tela e Tempo ganham o material e continuam legíveis (folha 08). Calendário, Central, clique e miniaturas da Dock sem mudança; espera das miniaturas em 369 ms, medida do ponteiro à janela; Dock com vidro ao desmaximizar em 3 de 3.

**Custo.** Com o painel fechado, a prova não registra atividade.

## Volta

| Situação antes de ligar | Depois de `voltar` |
| --- | --- |
| Tamanho escolhido arrastando a borda | A janela nativa abre no mesmo tamanho e a configuração comparada é igual |
| Nenhum tamanho gravado | A prova retira o valor. Ao iniciar, o próprio Plasma grava 432 × 432, com ou sem a prova |

Enquanto está ligada, a moldura não grava tamanho na configuração. A cópia do original é feita uma vez e não é trocada ao ativar de novo.

    serraos-prova-bandeja ativar
    serraos-prova-bandeja voltar
    serraos-prova-bandeja estado

## Diferenças em relação à prévia

- **"Ao vivo" e "Vídeo"** não aparecem: os tocadores não informam nenhum dos dois ao Plasma.
- **Escolha de fonte** abre dentro do painel, e não em outra página: o botão Voltar do cabeçalho é do Plasma e levaria à grade.
- **Ações e velocidade** usam os menus do Plasma, com todas as velocidades nativas.
- **Título do cabeçalho** é o nativo, um pouco maior que o da prévia.

## Limitações

**Da prova**
- Os níveis de transparência valem na bandeja. KRunner, avisos, volume na tela e Tempo ficam sempre no Médio, porque um estilo do Plasma só tem uma versão com vidro. Com "Desativado", eles continuam com vidro.
- Encostados numa borda (KRunner, Tempo), os painéis ficam retos desse lado, como o Plasma faz.
- Só Bluetooth, Área, Volume, grade e a nossa Mídia têm altura medida. Os outros usam os 432 px nativos.
- Nos avisos, conferi a aparência e a leitura; o botão de ação não foi clicado nesta prova.
- O gesto de toque para volume e posição, do painel nativo de mídia, não existe no nosso.

**Da simulação**
- O núcleo da VM não tem adaptador virtual. O rádio foi simulado de forma coerente, e "Nenhum adaptador" não cobre mais a lista.
- A VM desenha por software: a fluidez só pode ser julgada no PC.

**Já existia sem a prova:** com o calendário aberto, clicar num símbolo da bandeja às vezes só fecha o calendário e pede outro clique. Aconteceu também com a prova desligada. Não foi mexido.

## Pendente no hardware real

Fluidez a 165 Hz, controle do Xbox e fones de verdade. Não foram exercitados: parear, transferir, copiar endereço e esquecer (o código é o nativo, sem alteração), segundo monitor e escala fracionada.

## Dependências internas

Cada uma é conferida antes do uso; se faltar, a parte correspondente fica nativa e o motivo vai para o diário.

- Bandeja: `systemTrayState`, `hiddenLayout`, `plasmoidContainer`, `systemTrayModel`.
- Janela: `mainItem`, `appletInterface`, `visualParent`, `margin`, `removeBorderStrategy` e o fundo `DialogBackground`.
- Mídia: `fullRepresentation`, trocada antes de o Plasma criar o painel, e a lista de tocadores do próprio miniaplicativo.
- SerraOS 0.7.5: `org.serraos.topo`, `painel` e `controle`.

Nenhum arquivo do KDE foi editado e nenhum serviço foi repetido. A falta de cada peça foi tratada no código, mas não simulada uma a uma.

## Decisões para a direção

1. **Transparência fora da bandeja:** aceitar o Médio fixo por enquanto, ou fazer o estilo acompanhar o nível antes de ir ao PC? Sugiro acompanhar pelo menos o "Desativado", que hoje não é respeitado ali.
2. **Seletor de fonte, "Ao vivo" e "Vídeo":** as três diferenças estão boas assim?
3. **Bluetooth vazio e desligado:** aceitar o aviso nativo, mais alto, nesta etapa?

Código da prova e dos ensaios: ramo `piloto-01`, pasta `tests/piloto-01`. Imagens: `SerraOS-Piloto-01-Prints.zip`.
