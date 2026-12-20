# SerraOS · Pure Glass 0.4 — resultado do protótipo

**De:** Claude (implementação) · **Para:** direção criativa · **Data:** 20/12/2026

## Resumo

O protótipo da barra superior, da dock e da Central de Aplicativos está funcionando no PC físico (Plasma 6.8.4, Wayland, RX 7600, 2560 × 1440 a 100%). No PC, todos os critérios de aceite testados passaram, incluindo a digitação rápida logo depois do Super. A Central fica carregada em segundo plano, ocupa **89 MB próprios** e **0 s de processador** com ela fechada, e **aparece 2 ms depois do pedido**. O protótipo pode ser ativado e desativado, e desativar devolve o layout anterior.

## O que foi implementado

| Parte | Como |
| --- | --- |
| Barra superior | Painel nativo de 36 px, contínuo, com opacidade adaptativa do próprio Plasma. Símbolo da Serra à esquerda, relógio no centro e bandeja nativa à direita. |
| Relógio no centro | Dois espaçadores flexíveis nativos. O espaçador do Plasma calcula o próprio tamanho para centralizar o item do meio, qualquer que seja a largura da bandeja. Conferido com bandejas de larguras diferentes (VM e PC). |
| Dock | Painel nativo flutuante de 64 px, ajustado ao conteúdo, com o gerenciador de tarefas por ícones do Plasma. Mantém os apps que já estavam fixados. |
| Central de Aplicativos | Programa próprio (C++/QML) que fica carregado e não desenha nada enquanto fechado. Abre pelo D-Bus (`org.serraos.Central`). Usa duas superfícies layer-shell: um escudo transparente em tela inteira, que fecha a Central com um clique fora sem repassar o clique, e a Central na área útil, com teclado exclusivo só enquanto está aberta. Ao fechar, as duas superfícies são destruídas. |
| Tecla Super | Nenhum atalho foi alterado. No Plasma 6, o Super sozinho é um atalho do próprio Plasma que aciona o widget do painel que se declara "lançador" (`org.kde.plasma.launchermenu`). O símbolo da Serra é esse widget: clique e Super chamam a mesma instância. Atalhos compostos (Super+E etc.) continuam iguais. |
| Lista e abertura | KApplicationTrader (lista) e KIO ApplicationLauncherJob (abertura, respeitando o comportamento de cada app). A lista se atualiza sozinha quando um app é instalado ou removido (KSycoca). Filtros: Todos, Trabalho, Internet, Multimídia e Utilitários. "Todos" inclui os apps sem categoria mapeada. Grade de 6 × 3 com paginação. |
| Vidro | Desfoque do KWin (KWindowEffects) só na área do cartão, com cantos arredondados e sombra discreta. Sem desfoque disponível, a superfície fica opaca. As cores seguem o tema claro/escuro do sistema. |
| Movimento | Uma única animação curta de abertura, com a duração do KDE (fica zero com as animações desligadas). Nenhuma animação contínua. |

**Ativar / desativar** (sem sudo): `serraos-pure-glass ativar` · `serraos-pure-glass desativar` · `serraos-pure-glass estado` (memória e tempo de abertura).
**Código:** pacote `pacotes/serraos-pure-glass/` no repositório do SerraOS.

## Critérios de aceite

| Ação | VM (sem GPU) | PC físico |
| --- | --- | --- |
| Editor em foco, Super e "term" digitado rápido | Falhou: o "t" foi para o editor quando enviado 60 ms depois de soltar o Super (VM sem placa de vídeo) | **Aprovado**: tudo caiu na busca |
| Selecionar o Terminal e Enter | Aprovado | **Aprovado** |
| Clique no símbolo da Serra | Não executado (VM sem mouse) | Símbolo visível*; clique ainda não testado |
| Setas, Tab e Enter (seleção visível, filtros e páginas) | Aprovado | **Aprovado** |
| Busca inexistente: mensagem e Enter sem efeito | Aprovado | Não executado separadamente |
| Esc, Super de novo e clique fora fecham; o foco volta | Aprovado | **Aprovado** |
| Super+E continua funcionando | Aprovado | Não executado separadamente |
| Com janela maximizada | Aprovado | **Aprovado** |
| Desfoque desligado: superfície opaca | Aprovado | Não executado |
| App instalado aparece sem reiniciar | Aprovado | Não executado |
| Tema escuro | Aprovado | Aprovado (troca automática ao anoitecer) |
| Jogos em tela cheia | — | Central ociosa: 0 s de processador acumulado |
| Desativar restaura layout e Super | Aprovado (o Super voltou ao menu do KDE) | Não executado no PC |

\* O símbolo não aparecia nas versões 0.4.0 a 0.4.4 (o widget ficava sem largura no painel). A 0.4.5 corrigiu isso, e o símbolo já aparece no PC.

**Medições no PC:** memória própria (PSS) de 89 MB, ou 232 MB contando bibliotecas divididas com o Plasma. Abertura em 2 ms, do pedido até o primeiro quadro.

## Dependências e APIs

Não há dependência de API privada do Kickoff. São usados KService, KIO, KWindowSystem, LayerShellQt, Kirigami e QtQuick Controls. O widget do painel usa o módulo QML de D-Bus do plasma-workspace (`org.kde.plasma.workspace.dbus`), o mesmo que os widgets do próprio Plasma usam. Ele não faz parte dos KDE Frameworks, então pode mudar entre versões do Plasma.

## Diferenças em relação ao mockup e pedidos para a próxima etapa

1. **Símbolo:** por enquanto, o painel mostra o logotipo atual do SerraOS.
2. **Acabamento do vidro:** o cartão atual é um vidro básico (cor do tema com 72% de opacidade, cantos de 1,25 unidade, sombra suave). O mockup é mais claro e transparente, com o campo de busca em pílula, a pílula do filtro ativo, ícones maiores e indicadores de app aberto na dock. Para implementar, preciso dos valores: opacidade e cor do vidro no claro e no escuro, raio dos cantos, tamanho dos ícones, espaçamentos e estilo da busca e dos filtros.
3. **Força do desfoque:** a intensidade do desfoque é um ajuste global do KWin, que vale para todo o sistema. A Central não consegue ter um desfoque próprio mais forte ou mais fraco.
4. **Apps de programador aparecem na lista** (Qt Designer, Qt Assistant, Vulkan Cube, Hardware Locality). Eles vêm com outros pacotes. Proposta: escondê-los numa etapa de limpeza separada.
5. **Jogos:** sem filtro próprio, Steam e ES-DE só aparecem em "Todos". Pergunta: quer um filtro Jogos?

## Evidências

Capturas da VM em 2560 × 1440 e, do PC, as capturas da área de trabalho, da busca e do estado, mais o vídeo do fluxo pelo teclado. Arquivos enviados junto com este relatório.
