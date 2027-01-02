# SerraOS · Piloto 06 · R3 no PC · Pure Glass 0.7.17-1

**Resultado: as três cenas passaram no PC de Fernando. Recomendo fechar o Piloto 06 e consolidar a 0.7.17-1.** Fernando autorizou a publicação no chat em 02/01/2027, às 3h25, e aprovou o resultado: "os painéis ficaram ótimos".

## Identidade do pacote

- `serraos-pure-glass 0.7.17-1`, código da revisão `7ede952`, publicado no commit `402f933`
- SHA-256 `7b40093fd8d2a7766b190319727477e6b87ccf29a763f75bb3b8202688861204`, igual no pacote ensaiado, no arquivo do canal, no índice e no arquivo baixado pelo PC
- Assinatura válida da Fábrica SerraOS. No PC, 321 arquivos e nenhum alterado. A 0.7.16-1 continua no canal para a volta

## Conferência antes de publicar

O pacote das repetições da R2 era outro arquivo (`b9fe2495…`), recompilado. Como o roteiro pediu, refiz no arquivo original só o que dependia dele: Silenciar, leituras ao abrir o Volume, Bluetooth com o ponteiro fora do item e a volta dos três painéis, com reativação, três vezes na mesma sessão. **96 de 96 conferências aprovadas em 6 VMs.**

A verificação automática do repositório falhou uma vez, 15 segundos depois do envio, por assinatura inválida do índice. A assinatura conferida em seguida estava válida, e a repetição passou. O mais provável é que ela tenha lido o canal no meio da troca dos arquivos.

## As três cenas

| Cena | O que foi conferido | Resultado |
|---|---|---|
| Telas | Desenho do monitor, "Uma tela conectada" e textos sem corte | Passou |
| | Modo de apresentação ligado e desligado, conferido no sistema | Passou |
| | Configuração da tela igual no começo e no fim | Passou |
| Discos | Nome inteiro, botão fácil de achar, barra e espaço livre | Passou |
| | Dolphin aberto no pendrive certo | Passou, segundo Fernando |
| | Remoção segura, com o pendrive já desmontado no sistema | Passou |
| Energia | Cartões e textos sem corte, barra com o nome do perfil em uso | Passou |
| | Equilibrado → desempenho → equilibrado, conferido no sistema | Passou |

## Por que a cena de Discos mostra números diferentes do esperado

Foi falha do ajudante, e não do painel. O pendrive já estava conectado e montado quando a cena começou. O ajudante o contou como um disco que deveria continuar ali e passou a esperar um segundo. Por isso pediu a remoção duas vezes, embora a primeira já tivesse funcionado.

Consequência: a montagem pelo botão não foi medida à parte no PC. Ela está confirmada por Fernando e pelos ensaios na VM. Na próxima vez, o ajudante deve perguntar se o pendrive já está conectado.

## Estado do PC

- Tema escuro com troca automática, vidro Médio, sino sempre à vista, 2560 × 1440 a 165 Hz
- Perfil equilibrado e nenhum bloqueio de suspensão, antes e depois
- Som e brilho iguais antes e depois: saída analógica em 20%, Dell em 0%
- Nenhuma queda e nenhuma mensagem dos painéis no diário
- Única diferença de configuração: `pin=true`, o alfinete que mantém o painel aberto. Fernando o ligou de propósito e já o soltou. Depois disso, o painel voltou a fechar com um clique fora
- Junto com o Pure Glass vieram outras 26 atualizações do Arch, entre elas firmware, microcódigo da AMD e o kernel LTS. Plasma, KWin e o kernel do SerraOS não mudaram

## Não verificado no PC

- Lista vazia de Discos, remoção recusada e nome comprido: só na VM
- Dois monitores físicos e os cinco comandos de disposição: só na VM, com uma saída virtual
- Tema claro nos três painéis e `aparelhos voltar`: só na VM
- Linha do som: nada tocava na hora. Os dois acompanhamentos da R2 continuam na fila
- Leitor de tela e escala fracionada

## Recomendação

Consolidar a 0.7.17-1 com os três painéis ativos. Sem nova rodada para Discos.

**Tempo:** cerca de 50 min entre conferência, publicação e ensaio do ajudante, e 11 min no PC.
