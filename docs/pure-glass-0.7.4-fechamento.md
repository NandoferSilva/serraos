# SerraOS · Pure Glass 0.7.4 · resultado no PC

27/12/2026 · **0.7.4-1 publicada, instalada e aprovada em todos os itens testados por Fernando**

## Versões

- **Publicada:** `serraos-pure-glass-0.7.4-1`, revisão `9d10877`, o mesmo pacote dos ensaios. SHA-256 `c1be10d245b3e0aa170bc15be9703bc4fd32ca0de48db6397b939e373e37daec`, conferido no canal com a assinatura da fábrica.
- **Autorização:** dada por Fernando em 27/12, às 20:48.
- **Instalada:** atualização direta da 0.7.3-2 para a 0.7.4-1, sem outros pacotes junto.
- **Preferência aplicada uma vez:** `serraos-pure-glass miniaturas ativar`. A Dock e o topo voltaram.
- **Conferência no PC:** clique na última janela usada, ver a janela na miniatura ligado, ícone de som desligado. Nenhum erro das miniaturas no registro da sessão.
- **Valor original guardado:** o do clique anterior à mudança manual (`valor:1`).

## Testes de Fernando

| Item | Resultado |
|---|---|
| Clique vindo de outro programa: volta a última janela usada | OK |
| Cliques seguintes: alternam entre as duas janelas | OK |
| Miniaturas abertas pelo mouse: o clique ativa e elas somem sem reabrir | OK |
| Enter abre, Tab muda a seleção, Enter confirma | OK |
| Espaço abre, Esc fecha sem trocar de janela | OK |
| Aplicativo com uma janela só | OK |
| Mídia: pausa e volume com o outro programa visível | OK |

Nenhuma falha e nenhuma reversão. Os itens que na rodada anterior só tinham passado na VM, o Enter e o fechamento das miniaturas, agora também passaram no PC.

## Não testado no PC

- **A volta para uma versão anterior.** Foi ensaiada só na VM, até a 0.7.2. A ordem continua: `serraos-pure-glass miniaturas voltar` antes de reinstalar o pacote.

## Pendências

Nenhuma que impeça o fechamento. Continuam na fila, sem mudança: Anterior e Próximo, só na VM, e o realce da hora branca a 12%, na próxima alteração do topo.

A consolidação da 0.7.4 e a liberação da próxima rodada ficam com a direção e Fernando. O diagnóstico de painéis, avisos e indicadores não foi iniciado.
