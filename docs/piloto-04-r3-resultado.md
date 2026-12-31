# SerraOS · Piloto 04 · Rodada 3 · Pure Glass 0.7.14-1 no PC

**Resultado: aprovada nos três momentos, sem regressão.** Os controles ficaram ativos e as preferências estão como antes. Fernando fez duas ressalvas, que ele diz não atrapalharem. Reproduzi as duas na VM, e nenhuma nasceu na 0.7.14: o Plasma nativo faz o mesmo. Proponho um ajuste para cada uma. Nada foi alterado nem publicado depois da conferência.

> "De resto, tudo certo e a interface ficou muito bonita." (Fernando)

## Pacote

- `serraos-pure-glass-0.7.14-1`, publicado em 31/12 com autorização de Fernando
- SHA-256 `0cbb0225dc5a58e6faefac6ac4294311f1a04c71a155a0cd5f30ce936c30305d`: o mesmo arquivo da rodada 2, baixado do canal e com assinatura válida
- Atualizado da 0.7.13-1 pelo `pacman -Syu`, seguido de reinício do PC. 312 arquivos, nenhum alterado, nenhum pacote de prova
- A mesma atualização trouxe outros 19 pacotes do sistema, entre eles systemd 263 e glib2 2.90.3. Plasma, KWin, Qt, Mesa e o kernel em uso não mudaram

## Os três momentos

Tema claro, vidro Médio, 2560×1440 a 165 Hz.

| Momento | Resultado |
|---|---|
| **Bluetooth e Volume** | Fones Philips TAH1108 e controle Xbox conectados pelo painel, na primeira tentativa. Som na saída escolhida. Legendas, seleção e "Testar…" bons de ler. Silenciar o Teste A não afetou o Teste B. O aviso âmbar apareceu inteiro, o painel cresceu junto e o × fechou só o aviso |
| **Brilho e troca de painéis** | O Dell respondeu de verdade: 75% → 50% → 75%. Títulos e botões iguais em todos, nenhum painel cortado. A primeira abertura do Volume não incomodou |
| **Redes e cópia** | Painel aberto durante toda a medida, conexão mantida. Duas cópias canceladas, em 55% e 48%: a água sumiu de onde estava, sem encher. O Dolphin informou cancelamento nas duas, e o original ficou intacto |

O caso da VM em que a água chegou a 100% **não reapareceu**. A causa continua desconhecida.

## Custo de Redes na RX 7600

Wi-Fi real, mesmo tráfego, trechos de 20 s na ordem nativo, SerraOS, SerraOS, nativo. Em milissegundos de processador por segundo; 10 equivalem a 1% de um núcleo.

| | Nativo | SerraOS | Painel fechado |
|---|---|---|---|
| Plasma | 15,0 e 13,5 | 15,0 e 17,0 | 0,0 |
| KWin | 73,8 e 73,3 | 73,3 e 72,8 | 68,8 |
| Placa de vídeo | 5% | 5% | 5% |

A diferença média do Plasma é de **1,8 ms/s, cerca de 0,2 ponto de um núcleo**, próxima da variação entre dois trechos iguais. Os 5 pontos vistos na VM vinham mesmo da placa de vídeo imitada.

## As duas ressalvas

### 1. A linha do som não aparecia a 40%

Fernando só viu a linha ao subir o som de teste para 100%. Dois motivos se somam:

- **O som do meu ajudante era fraco demais.** A 40%, a linha tinha 2 pontos de largura.
- **A escala é linear, e a do volume não é.** Com um som forte, na VM:

| Volume do aplicativo | Nível lido | Linha SerraOS | Linha nativa |
|---|---|---|---|
| 40% | 0,04 | 5 pontos | 6 pontos (o mínimo dele) |
| 61% | 0,16 | 27 | 30 |
| 100% | 0,69 | 193 | 216 |

Na barra do aparelho, a 40%, a linha passa de 2 para 5 pontos no máximo. *(Correção de 31/12: vale só para a saída virtual da VM; numa saída física a leitura chega sem o volume, ver `controles-ajustes-r1-resultado.md`.)* Ou seja, nos níveis que Fernando usa (40% a 55%), ela quase nunca é vista.

**Proposta:** desenhar a linha na mesma escala da barra (raiz cúbica do nível). O som forte a 40% passaria de 5 para cerca de 100 pontos, dentro dos 116 preenchidos, e nunca ultrapassaria o botão. Muda só a largura desenhada; a leitura continua a do Plasma. É conta, ainda não testada na tela.

### 2. O clique que cai na dica

Ao trocar de painel, a dica do ícone seguinte abre logo abaixo dele, **por cima do painel aberto**. Na VM ela mediu 315 × 91 e cobriu o título, os botões do alto e parte das abas. Um clique nela só a fecha; o painel não troca, e é preciso clicar de novo no ícone. Acontece igual com os controles do SerraOS, com os do Plasma e com a bandeja nativa.

Clicando no próprio ícone, com a dica aberta ou não, Redes e Volume abriram sempre no primeiro clique. O sino não entrou nessa medida, porque na VM ele fica na área oculta.

**Proposta:** com um painel da bandeja aberto, não mostrar as dicas dos ícones. Com tudo fechado, elas continuam como hoje. O nome acessível não muda.

Imagem: `1-dica-e-linha-do-som.png`, da VM, com nomes fictícios.

## Preferências e diário

- **Configurações:** nenhuma diferença. Tema claro com troca automática, vidro Médio, sino sempre à vista e limite de volume desligado, como antes.
- **Som:** monitor a 40% e saída analógica a 50%, como antes. Ao fechar o teste, os fones seguiam conectados e em uso, a 55%.
- **Quedas:** nenhuma. **Diário:** nenhuma mensagem dos controles, da Maré ou da bandeja.

## Decisões para você

1. Encerrar o Piloto 04 com a 0.7.14-1? **Recomendo que sim.**
2. Linha do som na escala da barra?
3. Sem dicas enquanto um painel da bandeja estiver aberto?

Recomendo as duas mudanças juntas, numa próxima versão pequena, com ensaio na VM antes.

## Pendências

- No PC, os controles foram conferidos só no tema claro. Escuro e vidro Alto foram medidos na VM.
- Wi-Fi: conferido com a rede em uso. Entrar numa rede nova com senha foi ensaiado só na VM.
- Seguem sem ensaio: escala fracionada, segundo monitor, leitor de tela e indicador de câmera.

Volta completa, se precisar: 0.7.13-1 e nova entrada na sessão.
