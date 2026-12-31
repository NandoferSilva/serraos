# SerraOS · Volume e bandeja · R2 · Pure Glass 0.7.15-1 no PC

**Resultado: os dois ajustes funcionam no PC e ficaram ativos. Recomendo consolidar a 0.7.15-1 com uma pendência pequena:** a linha do som não some quando o aplicativo é pausado. Fernando considera isso muito irrelevante e sugeriu corrigir em outro momento, sem bateria nova. Concordo.

| Ajuste | Recomendação |
|---|---|
| Linha do som | Consolidar. Correção da pausa na próxima versão |
| Dicas da bandeja | Consolidar, sem ressalva |

## Pacote

- `serraos-pure-glass-0.7.15-1`, revisão `b31e83d`, publicado em 31/12 com autorização de Fernando
- SHA-256 `5c5fd7d4546243a24f823e73c579ec447bd8707e521ad1e29a47613e9dca529b`: arquivo, assinatura e índice do canal conferidos, iguais aos da R1
- Atualizado da 0.7.14-1 pelo `pacman -Syu`. Foi o único pacote trocado. PC reiniciado, 313 arquivos, nenhum alterado, nenhum pacote de prova

Tema claro, vidro Médio, 2560×1440 a 165 Hz, sino sempre à vista.

## As três cenas

**1 · Aplicativos.** Música no Elisa, vídeo com fala no Firefox.

| Conferência | Resultado |
|---|---|
| Som iniciado com o painel aberto: a linha aparece sem reabrir | Sim |
| Elisa a 40%: varia nos trechos fortes e fracos | Sim |
| Elisa a 55%: legível, sem colar no botão | Sim |
| Fala no Firefox, a 100%: acompanha a voz e para nos silêncios | Sim |
| Mudo de um com outro tocando | Só a linha do silenciado some |
| **Linha some na pausa** | **Não** |

**2 · Dispositivos e indicador.** Nas três saídas a linha acompanhou o som sem ficar presa ao botão: Dell a 30%, analógica a 45% e fones Philips TAH1108 a 55%, com o Elisa a 100%. As três entregam a leitura sem o volume aplicado, como a placa emulada da R1 indicava. O indicador na tela apareceu nas duas vezes: 55% → 50% → 55%.

**3 · Bandeja.** Todos os painéis abriram no primeiro clique, sem dica por cima. A aba Aplicativos respondeu de primeira. Com o painel fixado, os ícones ficaram sem dica e "Manter aberta" apareceu. Com tudo fechado, as dicas voltaram.

## A pendência: linha parada na pausa

**Causa provável, pela leitura do código.** Ao pausar, o aplicativo mantém o som aberto, mas para de enviar dados. O medidor do Plasma só muda quando recebe um valor novo e guarda o último. O ajudante registrou o Elisa e o Firefox nesse estado, "pausado".

**Por que a VM não pegou.** Na R1, a "pausa" era um trecho de silêncio dentro de um som que continuava tocando. O aplicativo pausado de verdade ficou sem ensaio. A falha de cobertura foi minha.

**Já existia?** Pelo código, o medidor é o mesmo no Plasma e na 0.7.14-1. A linha antiga era tão curta em volume baixo que passaria despercebida. Não ensaiei essa comparação.

**Correção proposta.** O Plasma informa quando o aplicativo está pausado. Basta não desenhar a linha nesse estado, sem leitura nova nem temporizador. Sugiro incluir na próxima versão do Pure Glass, com um ensaio dirigido de pausa e retomada num tocador real, junto da bateria que essa versão já tiver.

## Preferências, níveis e diário

- **Configurações:** a única diferença é a aba lembrada pelo painel de Volume, agora Aplicativos. O Plasma grava isso sozinho.
- **Níveis:** o Dell ficou em 30% (era 40%) e a analógica em 45% (era 50%). Fones conectados e em uso a 55%. Elisa de volta a 100%. Brilho em 75%. Fernando foi avisado, caso queira os valores de antes.
- **Quedas:** nenhuma. **Diário:** nenhuma mensagem dos controles, das dicas ou dos indicadores.

## Limites

- No PC, conferido só no tema claro. Escuro e escala até 150% continuam validados na VM.
- A falta do indicador numa VM da R1 não se repetiu no PC. A causa segue desconhecida.
- Seguem sem ensaio: escala fracionada, segundo monitor e leitor de tela.

## Tempo

Publicação e ensaio do ajudante: 13 min, das 11h35 às 11h48. No PC: 22 min, das 11h58 às 12h20.

## Decisões para você

1. Consolidar a 0.7.15-1 com a pendência registrada?
2. Levar a correção da pausa junto da próxima versão, em vez de uma rodada própria?

Volta, se precisar: `serraos-pure-glass linha voltar`, `serraos-pure-glass dicas voltar`, ou a 0.7.14-1 com nova sessão.
