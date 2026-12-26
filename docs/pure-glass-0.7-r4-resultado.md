# SerraOS Pure Glass · 0.7 r4 · saída pendente na Central

**25 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A r4 funciona na VM, igual à prévia aprovada, e está parada para revisão.** Nada foi instalado no PC do Fernando.

- **Versão:** `serraos-prova-07` 0.3.1, a partir da 0.2.3. A base 0.6 e o perfil não mudaram.
- **Resultado:** 42 de 42 verificações no ensaio final, feito em uma VM refeita do zero. No ensaio anterior, com a 0.3.0, duas verificações falharam por erro do meu teste, não da Central. Corrigi o teste e repeti tudo.
- **Executado de verdade:** encerrar, reiniciar e desligar com o KWrite aberto e texto não salvo, todos cancelados, e uma suspensão da VM.
- **Só simulado:** a falha ao cancelar (`VM/08`). O sistema confirmou todos os cancelamentos reais.

## 1 · O que peço na revisão

1. **Aprovação visual** do alerta, do estado recolhido e do retorno (`VM/01`, `VM/03` e `VM/04`).
2. **Três escolhas minhas que o roteiro não definia:**
   - O ponto âmbar também aparece durante "Saída em andamento", se a pessoa recolher.
   - Se ela recolher nessa fase inicial, a Central ainda se apresenta uma vez quando o caso vira pendente.
   - Enquanto a saída corre, a Central abre direto no aviso. Volume e os outros controles voltam quando a saída é resolvida.

## 2 · Sequência observada

| Momento | Não perturbe desligado | Não perturbe ligado |
|---|---|---|
| Pedido feito | "Saída em andamento", sem botão | Igual |
| Cerca de 10 s depois | O aviso do Plasma aparece (`VM/09`). A Central não abre sozinha e mostra o ponto âmbar | A Central se apresenta uma vez, sem tomar o foco (`VM/01`) |
| Digitando no KWrite | O texto continua chegando ao editor | O texto continua chegando ao editor (`VM/02`) |
| Cancelamento | Pelo aviso do Plasma ou pela Central. Nos dois casos ela se atualiza sozinha | Pela Central |
| 141 s depois do pedido | Sessão, KWrite e texto continuam lá | Sessão, KWrite e texto continuam lá |

"Saída cancelada" só aparece depois que o gerenciador da sessão confirma. Para escolher outra ação de energia, é preciso fechar e reabrir a Central.

## 3 · Verificações

| Área | Resultado |
|---|---|
| Recolher | Não cancela e não reabre sozinha. O ponto âmbar fica no botão. **Correção de 26/12:** a dica "Saída pendente" não aparecia; corrigida na 0.4.2 (r5) |
| Clique fora | O aviso pendente continua. O resultado final fecha |
| Esc | No editor, não afeta a Central. Com o foco no aviso, só recolhe |
| Teclado | Com o aviso à vista e sem foco, dá para chegar ao botão da Central pelo atalho do topo e Tab. Espaço leva o foco ao aviso |
| Enter segurado e clique duplo | Um pedido só. Não aciona "Concluir" sozinho |
| Reiniciar e Desligar | Textos próprios: "Cancelar reinicialização" e "Cancelar desligamento" (`VM/05`) |
| Tela cheia | Nada por cima. Apresenta ao sair |
| Tela bloqueada | Nada aparece. Apresenta ao desbloquear |
| Pedido feito fora da Central, dois aplicativos | "Um aplicativo continua aberto." e "Cancelar saída" (`VM/06`) |
| Sem aplicativo aberto | Encerra direto, sem aviso |
| Suspender | Localizado pela posição real do controle, com e sem saída de som. A VM dormiu e o aviso de saída não apareceu |
| Aparência | Escuro, claro e sólido nos dois temas (`VM/07`) |

"Automático" e "Configurações de rede" continuam. Retirei só a frase repetida abaixo da rede.

## 4 · Sinais usados

- **Saída em andamento:** presença do serviço de encerramento do Plasma (`org.kde.Shutdown`).
- **Pendente e cancelável:** o aviso nativo do KWin, reconhecido pelo identificador `cancellogout`, nunca pelo texto traduzido.
- **Cancelar:** fecha esse mesmo aviso, que é o cancelamento nativo.
- **Confirmação:** resposta do gerenciador da sessão (`isShuttingDown`).
- **Quando se apresentar:** Não perturbe em vigor, bloqueio de tela e janela em tela cheia.
- **Nome do aplicativo:** lista de janelas do Plasma, consultada só durante uma saída.

Não há consulta permanente, contagem regressiva nem mudança de preferência. Se a confirmação não vier em 5 segundos, a Central mostra a falha. Ela nunca supõe que deu certo.

## 5 · Limitações

- **Nome do aplicativo:** só aparece quando todas as janelas abertas são de um único aplicativo. Com mais de um, o texto é genérico.
- **Ação pedida fora da Central:** o Plasma não informa se é encerrar, reiniciar ou desligar. O texto fica em "Encerramento pendente".
- **Canto superior direito:** o aviso pode cobrir uma janela que esteja ali. Recolher resolve.
- **Leitor de tela:** os nomes e descrições existem, mas não testei com um leitor real.

## 6 · Reversão

Reinstalei a 0.2.3 e ela funcionou. Depois de desativar a prova, painéis, preferências e geometria ficaram iguais aos de antes, sem arquivos sobrando. Na barra do topo, a única diferença foi o símbolo do clima, que mudou com o tempo.

## 7 · Memória, à parte

**O crescimento existe sem o Pure Glass e sem a prova.** Rodei a mesma série três vezes, sempre com o Plasma reiniciado: 3 minutos parado, dois avisos e 6 minutos parado.

| Plasma da VM | Início | Antes dos avisos | Fim | Crescimento |
|---|---:|---:|---:|---:|
| Sem o Pure Glass | 444 MB | 449 MB | 781 MB | 337 MB |
| Com o Pure Glass 0.6 | 385 MB | 509 MB | 646 MB | 261 MB |
| Com o 0.6 e a prova | 392 MB | 529 MB | 704 MB | 312 MB |

- **O que dá para concluir:** nem o Pure Glass nem a prova são necessários para o crescimento acontecer.
- **O que não dá:** foi uma série de cada, na mesma ordem. A diferença de 58 MB no fim entre a 0.6 e a prova pode ser variação ou custo real.
- **Ressalva:** a primeira série rodou logo depois de ligar a VM, com o processador mais ocupado nos primeiros minutos.
- **O que falta:** a leitura no PC do Fernando, para saber se isso também acontece com placa de vídeo real.

## 8 · Próximo passo

Com a r4 aprovada, o roteiro físico pode cobrir o brilho do Dell e o Bluetooth real. Bluetooth e OneDrive ficam para observar na próxima retomada habitual, mantendo o despertar pelo botão do gabinete.

## 9 · Recortes, todos a 100%

- `VM/01`: alerta pendente
- `VM/02`: digitando no KWrite com o alerta à vista
- `VM/03`: recolhida, escuro e claro
- `VM/04`: saída cancelada
- `VM/05`: reiniciar e desligar
- `VM/06`: em andamento e aplicativo genérico
- `VM/07`: tema claro, vidro e sólido
- `VM/08`: falha, simulada
- `VM/09`: aviso nativo do Plasma, com o Não perturbe desligado

`VM/07`, `VM/08` e a metade clara de `VM/03` usam cenários simulados. As outras são de saídas reais na VM.
