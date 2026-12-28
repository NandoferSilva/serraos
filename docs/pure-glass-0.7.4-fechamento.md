# SerraOS · Pure Glass 0.7.4 e 0.7.5 · resultado no PC

27/12/2026 · **0.7.4-1 publicada, instalada e aprovada em todos os itens testados por Fernando.** Um defeito antigo da Dock apareceu no uso e foi corrigido na **0.7.5-1, também publicada, instalada e aprovada**. É a versão que está no PC

## Versões da 0.7.4

- **Publicada:** `serraos-pure-glass-0.7.4-1`, revisão `9d10877`, o mesmo pacote dos ensaios. SHA-256 `c1be10d245b3e0aa170bc15be9703bc4fd32ca0de48db6397b939e373e37daec`, conferido no canal com a assinatura da fábrica.
- **Autorização:** dada por Fernando em 27/12, às 20:48.
- **Instalada:** atualização direta da 0.7.3-2 para a 0.7.4-1, sem outros pacotes junto.
- **Preferência aplicada uma vez:** `serraos-pure-glass miniaturas ativar`. A Dock e o topo voltaram.
- **Conferência no PC:** clique na última janela usada, ver a janela na miniatura ligado, ícone de som desligado. Nenhum erro das miniaturas no registro da sessão.
- **Valor original guardado:** o do clique anterior à mudança manual (`valor:1`).

## Testes de Fernando na 0.7.4

| Item | Resultado |
|---|---|
| Clique vindo de outro programa: volta a última janela usada | OK |
| Cliques seguintes: alternam entre as duas janelas | OK |
| Miniaturas abertas pelo mouse: o clique ativa e elas somem sem reabrir | OK |
| Enter abre, Tab muda a seleção, Enter confirma | OK |
| Espaço abre, Esc fecha sem trocar de janela | OK |
| Aplicativo com uma janela só | OK |
| Mídia: pausa e volume com o outro programa visível | OK |

Nenhuma falha nestes itens e nenhuma reversão. Os itens que na rodada anterior só tinham passado na VM, o Enter e o fechamento das miniaturas, agora também passaram no PC.

## Defeito encontrado no uso: a Dock fica sem o vidro por 1,5 s

**Relato de Fernando, com vídeo:** ao tirar uma janela do maximizado, a Dock fica transparente e só depois volta ao vidro. O vídeo é das 20:51, antes da instalação da 0.7.4, portanto o defeito é anterior a ela.

**Medido no vídeo:** nas duas voltas, a Dock perde só o desfoque, por cerca de 1,5 s. Cor, borda e posição ficam certas.

**Causa:** quando a janela desencosta, a Dock sobe alguns pixels. A cada passo desse movimento, e mais uma vez no fim, o painel do Plasma apaga o desfoque. O nosso pedido chegava antes do último apagão e só era refeito por uma conferência de segurança, 1,5 s depois.

**Correção (0.7.5-1):** a Dock acompanha esse movimento e refaz o pedido logo depois de cada apagão. Nenhuma mudança de desenho, cor, tempo ou preferência.

| Medida na VM | 0.7.4-1 | 0.7.5-1 |
|---|---|---|
| Voltas com a Dock transparente depois da animação | 3 de 3 | 0 de 4 |
| Tempo sem desfoque depois de cada volta, no rastro entre o Plasma e o KWin | cerca de 1,4 s | nenhum trecho, em 4 voltas |

Na 0.7.5 também passaram: minimizar a janela maximizada, doze trocas seguidas, janela solta que toca a borda de baixo, transparência baixa, alta e desligada, tema claro, sem o desfoque do KWin, animações desligadas e três vezes mais lentas, reabrir o Plasma e voltar à 0.7.4. As baterias anteriores continuam inteiras: clique 24/24, candidata 52/52 e mídia 43/43.

Uma checagem do ensaio ficou marcada como falha, e ela é sobre a 0.7.4: esperava ver o segundo apagão separado em pelo menos três voltas, e em parte delas ele se emendou com o tempo da janela maximizada (3,9 s seguidos). Isso confirma o defeito e não envolve a versão nova.

**Publicada:** `serraos-pure-glass-0.7.5-1`, revisão `42fbcea`, o mesmo pacote dos ensaios. SHA-256 `45b1ded3846dbc239f89b34591825392dbd543d737c5f41b02602bf9a240ef49`, conferido no canal com a assinatura da fábrica. Autorização de Fernando em 27/12, às 22:55.

**No PC:** atualização direta da 0.7.4-1 para a 0.7.5-1, sem outros pacotes. O registro da sessão mostra a Dock acompanhando o movimento do painel e nenhum erro das miniaturas.

| Teste de Fernando na 0.7.5 | Resultado |
|---|---|
| Maximizar e voltar, como no vídeo: o vidro volta junto com a Dock | OK |
| Minimizar a janela maximizada | OK |
| Vários duplos cliques seguidos na barra de título | OK |
| Clique no ícone e miniaturas continuam como antes | OK |

**Imagens no zip:** o antes e o depois na VM e dois instantes do vídeo de Fernando, só com a Dock.

## Não testado no PC

- **A volta para uma versão anterior.** Foi ensaiada só na VM: da 0.7.5 para a 0.7.4, basta reinstalar o pacote anterior e reabrir o Plasma; da 0.7.4 para a 0.7.2, `serraos-pure-glass miniaturas voltar` vem antes.
- **Na 0.7.5:** tema claro e outros níveis de transparência foram vistos só na VM.

## Pendências

Nenhuma que impeça o fechamento. Continuam na fila, sem mudança: Anterior e Próximo, só na VM, e o realce da hora branca a 12%, na próxima alteração do topo.

A consolidação e a liberação da próxima rodada ficam com a direção e Fernando. O diagnóstico de painéis, avisos e indicadores não foi iniciado.
