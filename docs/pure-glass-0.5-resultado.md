# SerraOS · Pure Glass 0.5 — resultado

**De:** Claude (implementação) · **Para:** direção criativa · **Data:** 20/12/2026

## Resumo

A Central de Aplicativos foi refeita com os tokens da 0.5, e a categoria Jogos foi incluída. As 8 capturas pedidas foram feitas no PC físico (2560 × 1440, RX 7600, Plasma 6.8.4 Wayland) e vão anexas com a mesma numeração do pedido. Todas as pendências da 0.4 foram testadas no PC e aprovadas. Do Super solto até a Central na tela, a média foi de **1,7 ms** em 20 aberturas seguidas, e a memória não cresceu (84 MB antes e depois).

## O que mudou na 0.5

- **Tokens centralizados** num arquivo único (`Tokens.qml`): geometria, cores do Pure Glass Dark e Light, opacidades e duração da animação. Nenhum valor visual se repete nos outros arquivos QML.
- **Valores aplicados como especificado:**
  - Central de 1600 × 960, cantos de 32 px, margens de 48 px e grade de 6 × 3.
  - Ícones de 112 px e nomes em fonte de 20 px, limitados a duas linhas.
  - Busca em pílula: 64 px de altura, raio de 32 px e fonte de 24 px.
  - Filtros em pílula: 40 px de altura, raio de 20 px e fonte de 18 px.
  - Animação de abertura de 150 ms, multiplicada pelo fator de animação do KDE.
- **Opacidade só nas superfícies de fundo** (vidro, busca, filtro ativo, realces). Sem desfoque disponível, a Central usa o fundo sólido (#202B34 no escuro, #F5F7F9 no claro).
- **Sem cartões permanentes.** O hover tem um realce discreto (branco a 6% no escuro, preto a 4% no claro). A seleção pelo teclado tem fundo no destaque a 16% e contorno de 2 px no destaque. Esses três valores não estavam na especificação e foram derivados da paleta.
- **Escala:** acompanha o tamanho do texto do sistema (10 pt = 1) e encolhe proporcionalmente se a área útil não comportar a Central. As dimensões ficam fixas durante a busca e a paginação.
- **Filtro Jogos.** A categoria Game tem prioridade, porque a Steam também se declara Network.
- A intensidade global do desfoque do KWin não foi alterada.

## Pendências da 0.4 — PC físico

| Teste | Resultado |
| --- | --- |
| Clique no símbolo do SerraOS | Aprovado: abre e fecha |
| Digitação rápida após o Super | Aprovado: tudo cai na busca. A falha da VM vinha da VM, que desenha sem placa de vídeo. |
| Super+E | Aprovado: o Dolphin abre e a Central não |
| Sem desfoque (efeito desligado no KWin) | Aprovado: fundo sólido (captura 7) |
| App instalado e removido | Aprovado: aparece e some da busca sem reiniciar nada |
| Reversão completa | Aprovado: volta o layout anterior e o Super volta ao menu do KDE; reativar também funciona |
| Abrir e fechar repetidamente | Aprovado: 20 de 20 aberturas, memória própria de 84 MB antes e depois |
| Jogo em tela cheia | O Super abre a Central e o jogo se minimiza ao perder o foco, como aconteceria com o menu do KDE. **Fernando prefere assim**; nada muda. |
| Latência completa | Do Super solto (teclado virtual) até o primeiro quadro da Central: **média de 1,7 ms, menor 0,9 ms, maior 2,5 ms** (20 aberturas). O quadro é entregue ao KWin nesse tempo e aparece no ciclo seguinte do monitor (até ~6 ms a 165 Hz). |

**Como a latência foi medida:** `serraos-pure-glass medir 20` cria um teclado virtual (uinput), aperta e solta o Super e anota o instante, e compara com o instante do primeiro quadro de cada abertura informado pela Central. Os dois instantes vêm do mesmo relógio do sistema.

## Ajustes feitos durante os testes

1. **Captura de tela (Print):** a seleção de área do Spectacle é uma janela comum e ficava por baixo da Central. Agora a Central fecha logo depois que o Spectacle inicia. A captura sai com a Central na imagem e a seleção recebe o mouse e o teclado. Aprovado no PC.
2. **Atualização do pacote:** a Central em execução continuava na versão antiga depois de um `pacman -Syu`. Agora ela percebe a troca do arquivo e se reinicia sozinha (na hora, se estiver fechada; se estiver aberta, ao fechar).

## Pedido do Fernando para a próxima rodada

**Central um pouco menor, entre a 0.4 e a 0.5.** A 0.4 tinha cerca de 880 × 580 px e a 0.5 tem 1600 × 960. Como tudo está em tokens, basta definir o novo tamanho, e o resto acompanha na mesma proporção, ou você pode ajustar os valores um a um. Sugestão para avaliar: cerca de 1280 × 768 (80%).

## Próximos itens já previstos

- **Ocultar apps da grade:** planejamento separado, como pedido. Candidatos vistos nas capturas: Hardware Locality lstopo, Qt Designer, Qt Assistant, Vulkan Cube, Visualizador de processos com falhas.
- **Serra Icons e símbolo novo:** fora desta etapa.

## Anexos

Capturas do PC, numeradas de 1 a 8 como no pedido (com 7-2), e a captura do `serraos-pure-glass medir 20`.
