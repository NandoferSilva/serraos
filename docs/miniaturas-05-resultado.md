# SerraOS · Miniaturas da Dock · rodada 5 · integração na VM

27/12/2026 · candidata **Pure Glass 0.7.3** sobre a 0.7.2 · só na VM · nada publicado, PC intacto

## Resultado

O seletor B está integrado e **a espiada entrou habilitada**: a recuperação passou nas cinco formas de reinício testadas. O alto-falante saiu da Dock. A volta à 0.7.2 devolve tudo, inclusive a chave que não existia.

Na revisão final passaram 52 de 52 verificações da candidata, 43 de 43 da bateria completa (a da rodada 3, agora sobre o pacote integrado) e 8 de 8 do ensaio de aberturas do Firefox.

Revisão `3aa4327`, ramo `miniaturas-05`. Pacote `serraos-pure-glass-0.7.3-1`, SHA-256 `38e401c1454790f93a8772d638c3ed162137bd984f1b3b1e3dcc7f5e052e9737`.

**O que passou no PC:** só a prova 0.3.0 da rodada 4 (seletor, vidro, mídia por janela). **O que é só da VM:** a integração, a espiada, a Dock sem o alto-falante e a volta da 0.7.3 para a 0.7.2.

## Recuperação da espiada

| Situação | Janelas de volta | Foco, ordem e minimização |
|---|---|---|
| Reinício, janela normal, mouse em área neutra | em até 1,0 s | preservados |
| Reinício, janela minimizada, mouse em área neutra | em até 1,0 s | preservados |
| Reinício, mouse parado | em até 1,4 s | preservados |
| Plasma encerrado à força, janela normal | em até 2,4 s | preservados |
| Plasma encerrado à força, minimizada, mouse parado | em até 2,4 s | preservados |
| Início sem realce pendente | nada é pedido | preservados |
| Voltar as preferências com a espiada ativa | sozinhas | preservados |

O tempo é o da primeira foto com as janelas de volta; as fotos saem a cada segundo, mais ou menos. Nenhum caso precisou de outro gesto.

**Como funciona.** Ao sair normalmente, o seletor desfaz o próprio realce. Para o caso de queda, ele deixa uma marca temporária enquanto alguém espia. Se o Plasma cair, o próximo encontra a marca e desfaz o realce uma única vez. Sem marca, nada é pedido. Testei um realce pedido por outro componente: ele continuou depois do reinício do Plasma. Não há consulta periódica nem arquivo do KDE alterado.

**Limite.** Se o seletor próprio não puder ser usado e o nativo assumir, vale o comportamento do Plasma, sem essa proteção.

## Espiada no uso

- **O alvo é só a imagem**, como no próprio Plasma. No ensaio da rodada 4 era o cartão inteiro. Ícone da Dock, título, ×, botões e volume não a começam. Arrastar o volume por cima da imagem também não.
- **Da Dock ao botão de pausa**, o ponteiro não passa pela imagem. O vídeo pausa e retoma sem espiar nem ativar a janela.
- **Encerram a espiada:** sair, clicar, fechar, abrir o menu, Tab, Esc e o fechamento da janela vista.
- **Do mouse para o teclado:** o Tab encerra e só navega. A espiada volta quando o mouse anda de novo sobre a imagem, pelo menos 6 px. Um tremor não basta, nem abrir o seletor pelo teclado com o mouse parado ali.
- **Só o clique e o Enter ativam.** A ordem e a janela ativa ficam como estavam nos demais casos.

**Para observar no PC:** entre duas imagens há um vão de cerca de 21 px, no qual a espiada termina e recomeça. Pode aparecer um piscar rápido das outras janelas. É o comportamento nativo, e as fotos da VM são lentas demais para avaliar isso. Não criei lógica extra.

## Som

- **Alvo invisível:** não ficou. Um clique naquele ponto age como clique na Dock, sem silenciar. Com som tocando, o Tab ia do Firefox ao vizinho em duas paradas; agora vai em uma.
- **Silenciar e desfazer:** o item **Silenciar** do menu do botão direito faz as duas coisas. Com duas janelas ambíguas, silencia e reativa o aplicativo inteiro.
- **Miniatura:** com uma janela, mostra o mudo. Com duas ambíguas fica compacta, e os controles voltam ao restar uma.

## Integração e volta

- **Só duas chaves mudam:** `highlightWindows` e `indicateAudioStreams`, na Dock do SerraOS. O comando `serraos-pure-glass miniaturas ativar` as aplica e anota os valores de antes; `miniaturas voltar` os devolve. Ele reinicia só a Dock e o topo.
- **Quem ativa o Pure Glass do zero** já recebe as duas.
- **Conferidos:** calendário, Central, fixados, tela cheia e nenhuma imagem ao vivo com o seletor fechado.
- **Volta à 0.7.2:** são dois passos, `miniaturas voltar` e depois o pacote anterior. Configuração, topo e Dock iguais aos do começo.
- **Peças faltando:** sem uma peça essencial, o seletor nativo assume. Sem os módulos de mídia, o B fica sem comandos.

## Anterior e Próximo

Continua intermitente e igual nas duas versões: nos ensaios desta rodada, os botões faltaram em 2 de 16 aberturas na 0.7.2 e em 2 de 16 na candidata. As duas da candidata vieram seguidas, no mesmo ensaio. O aviso do Firefox chegou até 6 ms depois da leitura do Plasma, e não só até 1 ms como nas rodadas anteriores. A releitura única segue como estudo separado; nada foi alterado.

## Correções durante a rodada

- Na primeira montagem a espiada não acendia, por um nome repetido no código.
- Quando a janela vista fechava sozinha, a miniatura vizinha ia parar sob o mouse e passava a mostrar a dela. Agora ela espera o mouse andar.

## Para a direção decidir

1. **Validação da 0.7.3 no PC?** Recomendo sim, com teste curto e a volta ensaiada antes.
2. **Incluir na 0.7.3 o realce da hora branca a 12%,** já decidido para a próxima atualização do topo? Não incluí, porque não estava no roteiro.

## Prints (VM)

01 reinício com janela minimizada, durante e depois · 02 queda do Plasma: antes, durante e depois · 03 Tab sem espiar, botão de pausa sem espiar, imagem espiando · 04 Dock na 0.7.2 e na candidata, com som tocando · 05 mudo na miniatura · 06 Silenciar no menu, com uma e com duas janelas
