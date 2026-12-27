# SerraOS · Dock · clicar em aplicativo com várias janelas

27/12/2026 · pedido de Fernando · candidata **Pure Glass 0.7.4** ensaiada na VM · nada publicado

## Pedido

Depois do fechamento da 0.7.3, Fernando notou que clicar no ícone de um aplicativo com mais de uma janela não abre nenhuma: é preciso escolher uma miniatura.

**A causa é uma decisão antiga nossa.** Desde a r10, o clique no grupo abre as miniaturas. Com elas aparecendo em 350 ms só de parar o mouse, o clique passou a parecer sem efeito. O Windows 11 faz o mesmo por padrão, e tem um ajuste oculto para o clique trazer a última janela usada.

**Escolha de Fernando:** a última janela usada. Ele experimentou no próprio PC com a opção nativa do Plasma: "achei ótimo assim".

## Como ficou

| Gesto | Resultado |
|---|---|
| Clique, vindo de outro programa | traz a última janela usada do aplicativo |
| Clique, já no aplicativo | passa para a janela seguinte, até dar a volta |
| Mouse parado no ícone | miniaturas em 350 ms, como na 0.7.3 |
| Clique com as miniaturas abertas pelo mouse | ativa a janela e fecha as miniaturas |
| Enter ou Espaço na Dock, pelo teclado | abre as miniaturas; Tab, Enter e Esc como antes |
| Aplicativo com uma janela só | sem mudança |

- **O clique é do próprio Plasma** (`groupedTaskVisualization`), só na Dock do SerraOS.
- **O Enter precisou de um ajuste nosso.** Sem ele, a opção nativa também levaria o Enter direto a uma janela, e a escolha pelo teclado se perderia.
- **As miniaturas fecham sempre ao clicar.** Na VM, elas às vezes continuavam abertas depois do clique. Medi o mesmo na 0.7.2, com o seletor nativo, então o comportamento já era do Plasma.

## Ensaios na VM

24 de 24 do clique, 52 de 52 da candidata e 43 de 43 da bateria completa, todos com o mesmo pacote. Incluem a atualização a partir da 0.7.3-2, a espiada, a mídia, a recuperação e a volta à 0.7.2.

Pacote `serraos-pure-glass-0.7.4-1`, SHA-256 `c1be10d245b3e0aa170bc15be9703bc4fd32ca0de48db6397b939e373e37daec`, revisão `9d10877`, ramo `dock-clique`.

**No PC**, Fernando experimentou só a opção nativa do clique, sobre a 0.7.3-2. O Enter preservado e o fechamento das miniaturas foram vistos só na VM.

## Atualização e volta

- Depois de atualizar, `serraos-pure-glass miniaturas ativar` aplica a preferência nova e reinicia só a Dock e o topo. As opções da 0.7.3 ficam como estão.
- Os valores anteriores continuam anotados. Quem já trocou o clique à mão, como Fernando, tem o valor original guardado.
- Para voltar, `serraos-pure-glass miniaturas voltar` antes de reinstalar a versão anterior.

**Correção junto:** com muitos reinícios seguidos em um minuto, o Linux recusava religar o Plasma e o nosso comando dizia "Pronto" mesmo assim. Apareceu só no ensaio. Agora ele religa e avisa se falhar.

## Para a direção decidir

1. **Aprovar o clique na última janela usada,** no lugar da regra da r10? Recomendo sim.
2. **Publicar a 0.7.4 com uma conferência curta depois de atualizar,** como na 0.7.3? Recomendo sim. A publicação depende também da autorização de Fernando.

## Prints

**PC:** 01 aplicativo com duas janelas na 0.7.3, enviado por Fernando
**VM:** 01 miniaturas abertas pelo Enter, com o Tab na segunda
