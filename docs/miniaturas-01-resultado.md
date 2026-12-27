# Miniaturas da Dock · Rodada 1 · resultado

26 de dezembro de 2026 · viabilidade, só na VM · nada publicado, PC intocado · base: Pure Glass 0.7.2

## Recomendação

**Seguir pelo caminho B.** O seletor inteiro do estudo funciona na Dock real, com as imagens, o modelo e as ações do próprio Plasma, sem cópia do Gerenciador de Tarefas e sem arquivo do KDE alterado.

**O que Fernando terá de aceitar:** em aplicativos com som ou tocador, o seletor recebe a nossa moldura, mas o miolo continua com o desenho do Plasma, para não perder play, pausa e volume (print 10). Redesenhar esses controles seria outra etapa. Nos demais, a diferença para o estudo é pequena: 441 × 174 px em vez de 442 × 174.

**O custo:** B usa nomes internos do Plasma, que podem mudar numa atualização. Por isso a prova confere esses nomes antes de trocar qualquer coisa; se faltar algum, deixa o seletor nativo. Essa conferência está escrita, mas a troca automática para o nativo **ainda não foi provocada em ensaio**.

## Comparação

| | A · estilo do Plasma | B · seletor do SerraOS | C · só a moldura |
|---|---|---|---|
| Fidelidade | Baixa: muda cor e raio. Cabeçalho, disposição e alinhamento continuam nativos | Alta: material, medidas, título, ícone, × e realce | Média: material, contorno, sombra e centralização; miolo nativo |
| Funções | Todas | Todas as testadas; com som, usa o miolo nativo | Todas (é o miolo do Plasma) |
| Efeito colateral | **Muda também as dicas do relógio e da bandeja** (print 13) | Nenhum visto: a dica da hora continua nativa | Nenhum visto |
| Manutenção | Baixa | Média: nomes internos do seletor e da janela de dicas | Média: quase a mesma de B, com ganho menor |
| Repouso | Não medido | Igual à base | Não medido; usa o mesmo mecanismo de B |

C depende quase das mesmas peças internas que B. Serve melhor como apoio dentro de B do que como solução final.

## Como o Plasma faz

Versões: plasma-desktop, plasma-workspace, libplasma e kpipewire 6.8.4-1 · kwin 6.8.4-3 · qt6-base 6.12.1-2.

- A Dock usa `org.kde.plasma.icontasks`. Apontar, clicar no grupo e Enter abrem **o mesmo seletor**.
- Um único carregador interno (`ToolTipDelegate`) atende todas as tarefas com janela. B troca só o desenho que ele carrega e devolve o original ao sair. Por isso não há duas prévias.
- As imagens são fluxos ao vivo do KWin (`ScreencastingRequest` + PipeWire). Não há captura periódica, arquivo em disco nem permissão nova.
- A superfície é uma janela de dicas única para todo o Plasma. É por isso que A atinge também o relógio e a bandeja.

| Tipo | O que B usa |
|---|---|
| Módulos QML do Plasma | `org.kde.taskmanager`, `org.kde.pipewire`, `KWindowEffects` |
| Detalhe interno | O carregador e suas propriedades; a janela de dicas e o item de fundo dela |
| Do SerraOS | Material e cores do Pure Glass; o lançador da Dock, que já localiza as tarefas desde a r11 |

A busca é por nomes de propriedades e de classes, não por posição na árvore.

## Por elemento, em B

| Elemento | Situação |
|---|---|
| Material claro, escuro e sólido | Demonstrado na Dock. O desfoque real depende da placa de vídeo: conferir no PC |
| Alinhamento | Demonstrado: centro no ícone, 10 px até a Dock, 12 px das laterais da tela |
| Título e ícone | Demonstrado: uma linha, 12,5 px. O corte é no meio, para títulos parecidos mostrarem o fim |
| Nome completo acessível | Escrito; **não testado com leitor de tela** |
| Fechamento individual | Demonstrado: o × fecha só aquela janela, e o grupo passa a janela única sem fechar o seletor |
| Foco e teclado | Demonstrado: Enter, setas, Enter ativa; 1º Esc fecha e mantém o foco; 2º Esc volta ao aplicativo |
| Imagem de minimizada | Demonstrado: último quadro disponível, sem restaurar a janela |
| Imagem ao vivo | Demonstrado (ver a ressalva em "Ensaio") |
| Sem imagem | Demonstrado com o PipeWire parado: ficam ícone, título, escolha e × (print 07) |
| Conteúdo protegido contra captura | **Não demonstrado**: a marcação que tentei não teve efeito visível na miniatura |
| Cantos da miniatura | Diferença: a área tem raio 7; a imagem dentro dela mantém os cantos retos |

## Ensaio

Ensaio final: 38 de 39 verificações passaram. Duas delas são conferência por imagem: a Dock em repouso e a dica da hora.

- **A que falhou** é a da imagem ao vivo com o seletor aberto. A janela de teste alterna de cor a cada segundo, e as cinco fotos dessa vez caíram na mesma cor. Nos dois ensaios anteriores, com o mesmo código de imagem, a mudança foi registrada. Trato como limite do teste, não como defeito confirmado.
- **Ponteiro:** passagem rápida não abre; o trajeto até a segunda miniatura não fecha; apontar não tira o foco do aplicativo; um clique abre, outro fecha; com uma janela, o clique vai direto a ela.
- **Espaço e escala:** 10 janelas encostam a 12 px da borda; 14 janelas rolam pela roda até a última; a 125% abre centralizado; com texto a 150%, abre e cresce junto.
- **Tela cheia:** nada aparece por cima, e o clique é do aplicativo.

| Em 20 s, duas janelas | Base | B |
|---|---|---|
| Fluxos antes / aberto / depois | 0 / 2 / 0 | 0 / 2 / 0 |
| KWin aberto | 120 ms | 120 ms |
| Plasma aberto | 0 ms | 0 ms |
| Memória do Plasma, aberto | 476 MB | 482 MB |

São números da VM, sem placa de vídeo. Não dizem nada sobre jogos.

## Achado fora do pedido: ícone novo na Dock

Na **0.7.2**, sem a prova, quando um aplicativo não fixado entra na Dock, parte do ícone dele não responde ao ponteiro: sem realce, sem miniatura e sem clique. Na VM, cerca de 60 dos 72 px. O teclado funciona, e reiniciar o Plasma corrige.

A causa: com o fundo nativo desligado, que é como o Pure Glass deixa a Dock, o Plasma calcula a área do ponteiro antes de a janela crescer e não refaz a conta. Sem o Pure Glass, não acontece. A prova já traz a correção, e ela funcionou nas quatro vezes em que um ícone entrou. **Falta saber se acontece no PC.** Proponho levá-la na próxima atualização, junto do realce da hora branca.

## Volta ao nativo

A prova é um pacote próprio mais uma cópia do **nosso** lançador na pasta do usuário. `desativar` apaga essa cópia e reinicia o Plasma. Depois de desativar e remover: seletor nativo igual ao do começo, configuração, fixados, ordem e topo iguais, Dock idêntica no recorte. A VM foi descartada na 0.7.2, sem a prova.

## Menor próximo passo

Se Fernando e a direção aprovarem B: provocar na VM a falta de um nome interno, para ver o nativo assumir sozinho, e só então um teste curto e reversível no PC, para ver o desfoque real. Decisões de design em aberto: o miolo dos aplicativos com som e os cantos da imagem.

**Parado aqui para revisão.**

## Imagens (pasta VM, 100%, capturas reais da Dock, dados de teste)

01 nativo · 02 e 03 B no escuro, sem e com realce · 04 B no claro · 05 B sólido · 06 foco do teclado · 07 sem imagem (PipeWire parado de propósito) · 08 dez janelas perto da borda · 09 catorze janelas, fim da lista · 10 tocador, miolo do Plasma · 11 e 12 C · 13 A com cor de diagnóstico: Dock, relógio e bandeja (montagem de três recortes)
