# SerraOS · Piloto 01 · Rodada 10 — volume sob demanda na miniatura da Dock

29/12/2026 · Só na VM (2560 × 1440, Plasma 6.8.4) · **Pure Glass 0.7.8-1** sobre a 0.7.7-1 · Ramo `candidata-078`, revisão `38c7cc5` · SHA-256 `f8f2522ae8c02853c2cc1fb72cca0725512a8c637136088c0e52e9d6ea6dc7c6` · Nada publicado, nada instalado no PC

## Resultado

**A proposta é viável e está pronta para a avaliação.** O alto-falante abre a coluna de volume dentro do próprio cartão, sem outra janela nem segundo desfoque. Ela não atrapalhou o foco, a espiada nem a permanência da miniatura, e por isso não precisei recorrer à B simples.

**O volume de uma fonte mudou sem afetar a outra:** uma foi a 40%, e a outra ficou em 100%. O mesmo vale para o mudo e para o teclado.

## Composição

- Cartão de 302 × 249 e imagem de 272 × 153, como na 0.7.7. O botão de reproduzir fica no centro exato.
- A coluna tem 50 × 145 px, a 4 px da borda da imagem. **Abrir não move nada no cartão** (prancha 01).
- O alto-falante tem desenhos diferentes para som, zero e mudo.

## Interação

| Gesto | Resultado |
|---|---|
| Clique no alto-falante | Abre ou fecha, sem mexer no som |
| Clique no da outra janela | Fecha a primeira e abre a outra, num clique só |
| Arrastar | Para cima aumenta. Pode sair do cartão sem vazar nem espiar |
| Mudo e Ativar | O nível é guardado. Ajustar em mudo mantém o silêncio. Zero não vira mudo |
| Roda | 2% por estalo, no ícone ou na coluna. No ícone, também abre |
| Botão do meio | Silencia direto, e a janela não fecha |
| Clique fora | Só recolhe. Testado na imagem, no ×, na pausa, no título e no rodapé |
| Teclado | Enter no alto-falante abre já no nível, as setas mudam 5% e o Tab leva ao Mudo |
| Esc | O primeiro fecha a coluna e volta ao alto-falante. O segundo fecha o seletor |

Não encontrei conflito com o Plasma nos atalhos da roda e do botão do meio.

**Se a fonte some ou muda:**

- **Janela fechada no meio do arraste:** a coluna some, e a que toma o lugar não muda.
- **Segunda janela do mesmo Firefox:** a coluna fecha e o seletor fica compacto.
- **Programa só com som:** mostra apenas o alto-falante, e o ajuste é só dele.

## Diferenças em relação à prévia

1. **Cores da trilha.** Usei os tons de barra que o SerraOS já tem na Central, com o contraste já ajustado, em vez dos fixos do HTML. Por isso a barra fica mais clara no escuro.
2. **Forma estreita, com 9 janelas ou mais.** A coluna sobe sobre o fim do título e cobre o ×, para não encolher a trilha. O × volta ao fechar (prancha 04). Os controles agora cabem numa linha, e o cartão passou de 249 para 214 px de altura.
3. **Acima de 100%.** Se outro programa deixou o volume em 130%, a coluna mostra 130%. Daqui ele só desce.

## Para observar no PC

- **Precisão do arraste.** O curso é de 72 px, então cada pixel vale cerca de 1,4%. Na barra da 0.7.7 era cerca de 1,2%. Para ajuste fino, a roda é melhor.
- **Pausar com a coluna aberta pede dois cliques.** O primeiro só a recolhe, como pede o roteiro.
- **Soltar o arraste fora do cartão** deixa o seletor ir embora, porque o ponteiro já saiu dele.

## Ensaios

| Frente | Resultado |
|---|---|
| Volume sob demanda | 54/54 |
| Forma larga, grupos grandes, 125% e texto a 150% | 47/47 |
| 0.7.7-1 com a bandeja ligada → 0.7.8-1 → 0.7.7-1 | 17/17, sem nova ativação |
| Baterias de publicação da Dock | Clique 24/24, candidata 52/52, mídia 43/43 |

**245 de 245 em 9 VMs, todas com o pacote final.** Na soma, as 8 conferências comuns às duas VMs de mídia contam duas vezes.

Cor, Mídia da bandeja, calendário e Central não tiveram mudança no código. Aproveitei a validação da rodada 8.

**O que os ensaios corrigiram no produto:**

- O primeiro Esc fechava o seletor inteiro.
- Na forma estreita, sobrava uma ponta do × ao lado da coluna.

As outras falhas do caminho vieram do meu ensaio, com cliques na ordem errada, e de uma VM que subiu sem dois ícones fixados na Dock.

## Tempo

| | Minutos |
|---|---|
| Bateria final, com fila e 8 min de montagem | 35 |
| Rodadas anteriores: primeiras cenas, bateria e repetição dirigida | 30, 36 e 20 |

A preparação custou mais que a bateria. Um ensaio local do componente, com 39 conferências em segundos, achou dois erros antes da primeira VM. Vale repetir essa etapa. Na próxima, reviso também o roteiro de cliques antes de subir a VM.

## Limites

- **Só na VM.** Falta sentir no PC o arraste, a roda e a abertura.
- **Dois casos só no ensaio local, com fontes simuladas:** a fonte trocada por outra na mesma janela durante o arraste, e o som que acaba com a janela aberta. O Firefox da VM manteve o som por 40 segundos em pausa, e a coluna continuou aberta.
- **Anterior e Próximo** seguem com a falha intermitente do Firefox, como na versão nativa.
- **Janela única pelo teclado:** o Enter na Dock traz a janela. Os controles dela continuam só pelo ponteiro.
- Segundo monitor, leitor de tela em uso real, touchpad e toque não foram ensaiados.

## Recomendação

Publicar a 0.7.8-1, com a autorização de Fernando, e conferir no PC: abrir e arrastar, roda e botão do meio, clique fora, e duas janelas.

## Imagens (pasta `VM`)

01: fechada, aberta, mudo e zero, em tamanho real · 02: temas e níveis · 03: uma por vez, teclado, só som e fonte perdida · 04: forma estreita e escalas.
