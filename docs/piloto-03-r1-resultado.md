# SerraOS · Pure Glass · Piloto 03 · Rodada 1 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · prova só na VM · nada publicado, PC sem mudança (0.7.9-1)**

## Em resumo

**Os avisos e o histórico funcionam com o desenho novo e voltam ao nativo sem sobra.** A última passada, com doze VMs e um pacote só, terminou sem falha e sem queda do Plasma. O serviço, as janelas, o tempo, o foco e as ações continuam os do Plasma. A prova troca apenas o conteúdo de cada aviso.

**Peço a avaliação antes de levar ao PC**, com atenção às cinco escolhas listadas adiante.

## Identidade, ativação e retorno

| | |
|---|---|
| Revisão do pacote | ramo `avisos-01`, `6322e86` (depois dela só mudaram os ensaios) |
| Pacote | `serraos-prova-avisos` 0.1.0, separado, sobre a 0.7.9-1 publicada |
| SHA-256 | `f6467e4480bf23889c8e00ff08c4492c877e564a87229c65208df372824e7628` |
| Ligar | `serraos-prova-avisos ativar` |
| Voltar ao Plasma | `serraos-prova-avisos voltar`. Vale na hora, até com avisos na tela |
| Remover | `sudo pacman -Rns serraos-prova-avisos` |

Depois de remover, a 0.7.9-1 ficou íntegra (245 arquivos, nenhum alterado), com bandeja, indicadores e preferências iguais.

## Cena crítica

| Situação | Resultado |
|---|---|
| Dois avisos juntos | 366 px de largura, 11 entre eles e 15 da borda, medidos na posição real das janelas |
| Ponteiro em cima de um | Só esse para o tempo, e o outro expira |
| Ação depois de o outro sair, com o aviso já em outro lugar | Executada uma vez, na origem certa |
| Fechar um | O outro continua respondendo |
| Expirar | Os dois passam ao histórico, e a ação de lá também sai uma vez, na origem certa |
| Desligar a prova com avisos na tela | Voltam os nativos, sem diferença de imagem para os do começo |

## Os demais casos, na VM

- **Spectacle de verdade:** captura inteira, na proporção, com Anotar e "…" fora dela. Anotar abriu o Spectacle uma vez. Caminho longo quebra a linha e aparece inteiro. Se o arquivo não existe, o aviso diz isso e mantém as ações.
- **Firefox de verdade, com página local:** ícone do Firefox na origem e imagem recebida ao lado, inteira. Clicar chegou à página uma vez.
- **Imagens:** larga, muito larga, em pé e pequena, todas inteiras. A pequena não é ampliada.
- **Texto:** sem imagem, não sobra espaço vazio. O longo para em oito linhas e a roda do mouse mostra o resto.
- **Resposta, com um remetente de teste:** enviada uma vez, com o texto certo. Esc desiste, e clicar fora guarda o texto. Nada saiu da VM.
- **Cópia pelo Dolphin:** uma tarefa só, com a porcentagem subindo no lugar. Pausar, continuar, detalhes e conclusão corretos. Limpar o histórico não parou a cópia, e cancelar foi testado só na descartável.
- **Topo durante a cópia:** o anel de progresso aparece mesmo com Não perturbe ligado e some no fim.
- **Histórico:** grupos, abrir e recolher, fechar, limpar, rolagem, vazio e prazos do Não perturbe funcionam. Largura útil de 432 px.
- **Foco e privacidade:** avisos não tomam o teclado. Crítico, Não perturbe e tela cheia seguem a regra do Plasma. Com a tela bloqueada e dois avisos por baixo, nada deles aparece. O resumo ao sair do Não perturbe também vem com o desenho novo.
- **Integração:** bandeja já aberta em outro painel, aviso persistente e sessão nova corretos. Em repouso, 4 a 5 despertares em 30 s com a prova e 8 sem ela.
- **Peças ausentes:** cinco faltas simuladas. Em todas, os avisos ficaram nativos, com um registro no diário.

## Leitura

Menor contraste medido na tela. A meta é 4,5 para texto e símbolo fino e 3 para a linha do tempo.

| Situação | Aviso, escuro | Aviso, claro | Histórico, escuro | Histórico, claro |
|---|---|---|---|---|
| Médio | 7,4 | 5,6 | 6,7 | 6,3 |
| Baixo | 7,5 | 4,9 | 6,6 | 4,9 |
| Desativado e sem desfoque | 5,6 | 4,6 | 5,6 | 4,6 |
| Alto sobre fundo oposto | 4,6 | 5,0 | 4,5 | 6,1 |

- **Linha do tempo:** mínimo de 4,1. O azul da referência ficou estável nos dois temas e foi mantido.
- **Texto a 150%:** tudo dentro das janelas, sem sobreposição, nos dois temas.
- **Sem exceção nas peças novas.** O vidro geral não foi alterado.

## Escolhas minhas, para a direção confirmar

1. **Altura do histórico:** acompanha o conteúdo até 60% da área útil. Sem esse teto, um aviso que chegava com o painel aberto cobria o cabeçalho dele.
2. **Destaque nos botões:** se há uma ação só, ela recebe o destaque. Com duas ou mais, todas ficam neutras.
3. **Aviso crítico:** um símbolo de alerta ao lado da origem, no lugar da barra lateral do Plasma.
4. **Cópia:** o gráfico de velocidade virou texto ("5,8 MiB/s") dentro dos detalhes. O ícone arrastável do arquivo concluído saiu, e o menu "…" continua.
5. **Cartões do histórico:** têm um pouco mais de fundo que o painel, para o texto pequeno se ler no Alto.

## O que é do Plasma

- **Grupos com muitas entradas:** ao abrir, podem mostrar três e não oferecer "Mostrar mais". Com cinco avisos faltaram dois, igual com e sem a prova. Pelo teclado o grupo abriu inteiro.
- **Aplicativo desconhecido:** o Plasma não guarda os avisos dele no histórico.
- **Imagem grande de página:** a página de teste mandou um ícone e uma imagem ampla, e o aviso trouxe só o ícone. Por isso a área larga aparece apenas quando há um arquivo local.

## Falhas encontradas e corrigidas

| O que apareceu | Correção |
|---|---|
| Clicar na mensagem não executava a ação padrão, só no título | Mesmo tratamento do Plasma. A comparação com o nativo ficou igual |
| Na primeira abertura, o histórico podia ficar mais baixo que o conteúdo | A altura é medida de novo quando a lista existe |
| Entrada de grupo sem a mensagem | Corrigida e coberta no ensaio local |
| Roda do mouse parava sobre uma mensagem do histórico | Voltou a rolar a lista |
| Contraste de 3,9 no aviso e 3,1 no histórico, no Alto | Só o fundo das peças novas ficou mais cheio |

**Duas conferências minhas não provavam o que diziam:** a do campo limpo depois de Esc e a da tela de bloqueio, que olhava o canto errado. Refiz as duas com o mesmo pacote, e passaram.

## Ainda não verificado

- **No PC:** a posição escolhida por Fernando (na VM os avisos saem embaixo, à direita), o desfoque com a placa de vídeo, avisos de aplicativos reais e jogo em tela cheia.
- **Nem na VM:** arrastar o arquivo para fora do aviso, percorrer os botões só com Tab e leitor de tela.

## Tempo

| Etapa | Duração |
|---|---|
| Ensaio local, até o primeiro envio à VM | 15 min |
| Seis passadas na VM, com as correções entre elas | cerca de 2 h 30 min |
| Bateria final, doze VMs | 23 min |
| Três passadas extras com o mesmo pacote | cerca de 35 min |

As duas primeiras passadas se perderam em erros do meu ensaio, não da prova.

## Sugestão para o PC, se aprovada

Uma visita curta, com quatro itens: dois avisos juntos com uma ação, uma captura com Anotar, uma cópia com pausa e o histórico aberto quando chega um aviso.

**Evidências** em `SerraOS-Piloto-03-R1-Evidencias.zip`: a prancha do par, a do histórico com a cópia e o registro das interações.
