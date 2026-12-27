# SerraOS · Miniaturas da Dock · rodada 6 · teste no PC

27/12/2026 · Pure Glass 0.7.3 no PC de Fernando · nada publicado

## Resultado

**Fernando aprovou a 0.7.3 em todos os pontos** ("Pra mim ficou simplesmente perfeito!") e escolheu continuar nela.

Ele fez um pedido: o seletor demorava a aparecer. A espera de 350 ms, escolhida por ele no PC, já está em uma revisão nova, a **0.7.3-2**, ensaiada só na VM.

## Teste no PC

Pacote exato da rodada 5, `serraos-pure-glass-0.7.3-1`, SHA-256 `38e401c1454790f93a8772d638c3ed162137bd984f1b3b1e3dcc7f5e052e9737`. Plasma 6.8.4, Firefox 162.0.1, 2560 × 1440 a 165 Hz, escala 1, tema claro, vidro Médio.

| Ponto | Resposta |
|---|---|
| Passar de uma imagem à outra, velocidade normal | "Piscam, mas não é algo que me incomoda, até gostei na verdade" |
| Passar rápido | piscam também |
| Parar no vão: as outras janelas voltam | pareceu natural |
| Sair sem clicar: mesma janela ativa | sim |
| Janela minimizada: aparece e continua minimizada | sim |
| Clique ativa; Tab encerra a espiada; Enter e Esc | sim |
| Da Dock direto à pausa, sem o programa da frente sumir | sim |
| Arrastar o volume por cima da imagem | sim |
| Apontar para a imagem mostra o vídeo; descer aos botões encerra | sim |
| Dock sem o alto-falante | sim |
| Duas janelas do Firefox sem controles; Silenciar desliga e religa | sim |
| × fecha só a janela de teste e os controles voltam | sim |
| Calendário, Central e tela cheia | sim |

**O piscar entre imagens fica como está**, por escolha de Fernando. Nenhuma correção proposta.

**Estado do PC.** 0.7.3-1 em uso. Só as duas preferências da Dock mudaram, com os valores anteriores anotados. Nenhuma queda do Plasma, do KWin ou do Firefox. O pacote da 0.7.2 e o caminho de volta estão guardados; a volta não precisou ser usada.

## Pedido: o seletor aparecer antes

> "O tempo de aparecer a miniatura pra mim está um pouco alto, eu reduziria um pouco."

O Plasma espera 700 ms com o mouse parado, em todas as dicas, e depois faz uma animação de cerca de 150 ms. Fernando experimentou 250 e 350 ms no próprio PC e escolheu: **"350 ficou ótimo"**. A gravação dele, com 250, confirma a conta: 0,25 a 0,28 s até começar a aparecer e mais 0,15 s de animação (print PC 02). Com 350, o seletor fica completo em cerca de meio segundo.

**Como ficou na 0.7.3-2:**

- O tempo muda só nos aplicativos da Dock. As dicas do topo continuam em 700 ms.
- Quem desligou as dicas no KDE, ou escolheu ali um tempo menor, continua com a própria escolha.
- Usa o próprio contador do Plasma, sem gravar configuração. Depende de um nome interno do Plasma 6.8; se ele mudar, vale o tempo nativo.

| Medido na VM | 0.7.2 | 0.7.3-2 |
|---|---|---|
| Do mouse no ícone ao seletor abrir (mediana de 10) | 694 ms | 363 ms |
| Dica da hora, no topo | 671 ms | 698 ms, dentro da variação |
| Atravessar a Dock, até 0,2 s por ícone | não medido | não abre |
| Clicar logo após chegar ao ícone | sem seletor | sem seletor |

**Ensaios da 0.7.3-2:** 52 de 52 da candidata, 43 de 43 da bateria completa e 15 de 15 do tempo, todos com o mesmo pacote. Incluem a atualização da 0.7.3-1 para a 0.7.3-2, que mantém as preferências e a anotação da volta, e o retorno à 0.7.2.

Pacote `serraos-pure-glass-0.7.3-2`, SHA-256 `414a703b57bdb6d4323627a5bdd4234df50d09b603b31eb97e1124a2cff51633`, ramo `miniaturas-07`.

## Observações

- **Clique em janela minimizada.** Na gravação, a janela espiada some por um instante e volta com a animação de restaurar do KDE. Fernando não se queixou. Só registro.
- **Anterior e Próximo.** Seguem intermitentes na VM: faltaram em 1 de 2 aberturas da candidata nesta bateria. O estudo da releitura única continua separado.

## Para a direção decidir

1. **Consolidar a 0.7.3-2?** Recomendo sim. A única diferença para a versão aprovada no PC é o tempo de espera, com o valor escolhido por Fernando.
2. **Dispensar outra rodada de teste antes da publicação?** Recomendo sim: basta Fernando conferir o tempo e a Dock logo depois de atualizar.

A publicação depende também da autorização de Fernando. O realce da hora branca a 12% continua para a próxima alteração do topo.

## Prints

**PC:** 01 Dock sem o alto-falante, com vídeo tocando · 02 o seletor aparecendo, quadros da gravação de Fernando com 250 ms

**VM:** 01 espiada na 0.7.3-2
