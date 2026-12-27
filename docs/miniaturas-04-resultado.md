# SerraOS · Miniaturas da Dock · rodada 4 · teste no PC

27/12/2026 · prova 0.3.0 sobre o Pure Glass 0.7.2 · **aprovada por Fernando em todos os pontos** · nada publicado

## Resultado

O seletor funcionou no PC como na VM, e o PC voltou à 0.7.2 original, sem sobras. Fernando fez dois pedidos novos. Os dois já funcionam na VM e aguardam a decisão da direção:

1. **Ver a janela ao passar na miniatura**, como no Windows.
2. **Tirar o ícone de som** que aparece sobre o aplicativo na Dock.

## Revisão usada

O pacote do PC é o mesmo que passou na bateria completa da VM (42 de 42), com o ajuste do Tab. SHA-256: `c42b0d825f6300aaef9b095154930e240ed26b0da131851b823c75a62ba1561d`.

PC: Plasma 6.8.4, Firefox 162.0.1, 2560 × 1440 em escala 1, tema claro, vidro Médio.

## Teste no PC

| Ponto | Resposta |
|---|---|
| Firefox abre normalmente com a prova | OK |
| Pausar e retomar sem a janela vir para a frente | OK |
| Volume | OK |
| Anterior e Próximo | aparecem em playlist; em vídeo único, só a pausa, como esperado |
| Duas janelas: duas imagens, sem controles | OK |
| Levar o mouse até a segunda miniatura | OK, com o pedido 1 |
| Fechar pelo ×: controles voltam e agem no vídeo certo | OK |
| Vídeo flutuante: o acesso pelo topo basta | OK |
| Vidro: desfoque, títulos e × legíveis | OK |
| Harmonia com a Dock | OK |
| Tab e Esc | OK |
| Tela cheia: nada aparece por cima | OK |
| Depois da volta: seletor antigo e Firefox | OK |

**A volta.** Configurações iguais às do começo, tema, vidro e fixados preservados, nenhuma sobra e nenhuma queda do Plasma, do KWin ou do Firefox. O primeiro `desligar` parou no pedido de senha, que passou despercebido; o seletor antigo já tinha voltado, e a segunda execução removeu o pacote. O ajudante agora avisa que vai pedir a senha.

**O que faltou.** As duas fotos com e sem vidro saíram só com a Dock, sem o seletor aberto. Não há, portanto, um par comparável do cartão no PC; a aprovação do vidro é a observação de Fernando no monitor. Os prints PC 02 e 04 mostram o cartão com vidro sobre fundo detalhado.

## Pedido 1: ver a janela ao passar na miniatura

> "quando eu passo o mouse na miniatura, aquela janela fica na frente das outras enquanto eu estiver com o mouse nela, se eu só tirar o mouse, volta pra que estava ativa antes, se eu clicar, ela se torna a janela ativa."

O Plasma já tem esse recurso (`highlightWindows`), e o nosso seletor já faz a chamada. Ele está desligado na Dock desde a r10, por decisão nossa: "passar o ponteiro não esmaece as outras janelas". **Ligar muda essa decisão.**

Como fica: as outras janelas somem numa transição curta (150 ms no Plasma) e só a apontada aparece, no lugar e no tamanho dela. A ordem das janelas e a janela ativa não mudam.

Medido na VM, com o seletor da prova:

| Situação | Resultado |
|---|---|
| Mouse só no ícone da Dock | nada muda |
| Cada miniatura mostra a sua janela | sim, também se estiver minimizada |
| Tirar o mouse | tudo volta; a minimizada continua minimizada |
| Clicar | a janela vista vira a ativa |
| 24 trocas rápidas; entradas curtas | tudo volta |
| Menu do botão direito; fechar pelo ×, até a última | tudo volta |
| Pausar e arrastar o volume | funciona, sem ativar a janela |
| Plasma reiniciado com o mouse na miniatura | **falha:** as outras janelas ficam ocultas até a próxima passagem do mouse por uma miniatura |

A falha é rara, mas esconde janelas. Proponho que o nosso seletor cancele o realce toda vez que o Plasma inicia. A correção ainda não foi feita nem testada.

## Pedido 2: tirar o ícone de som da Dock

Também é uma opção do Plasma (`indicateAudioStreams`). Na VM, sem o ícone, a pausa, o volume e o silenciar da miniatura continuam funcionando.

O que muda junto:

- **O anel de foco do alto-falante (print 19) deixa de existir**, porque pertence a esse ícone. Isso resolve o item que estava guardado para o próximo refinamento da Dock.
- **A Dock deixa de mostrar quem está tocando ou silenciado.** Isso passa a ser visto na miniatura.
- **Com duas janelas do mesmo aplicativo**, a miniatura não tem controles. Para silenciar, resta o menu do botão direito, em **Silenciar**, que vale para o aplicativo inteiro (print VM 05).

## Decisões para a direção

1. Ligar o recurso do pedido 1 com o novo seletor, junto com a correção do reinício? **Recomendo sim.**
2. Pelo teclado, o Tab também deve mostrar a janela? Hoje só o mouse mostra. **Sugiro começar só com o mouse.**
3. Tirar o ícone de som, aceitando que a Dock não indique mais um aplicativo silenciado? **Recomendo sim.**
4. Com isso resolvido, integrar as miniaturas ao Pure Glass?

Continua na fila, só na VM: a releitura única de Anterior e Próximo ao abrir o seletor.

## Prints

**PC:** 01 uma janela, playlist · 02 uma janela, vídeo único, sobre fundo detalhado · 03 duas janelas · 04 vídeo flutuante · 05 foco do teclado · 06 Dock com vidro Médio (em cima) e Desativado (embaixo)

**VM:** 01 antes, primeira e segunda miniatura apontadas · 02 o mesmo com vídeo · 03 Dock com e sem o ícone de som · 04 controles na miniatura, sem o ícone · 05 Silenciar no menu
