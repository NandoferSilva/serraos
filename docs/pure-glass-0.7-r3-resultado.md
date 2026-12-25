# SerraOS Pure Glass · 0.7 r3 · etapa 2: Central de Controle com os comandos

**25 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A etapa 2 funciona na VM e está parada para revisão.** Volume, mudo, brilho, Não perturbe, Bloquear, Encerrar sessão, Suspender, Reiniciar e Desligar agora agem de verdade. Nada foi instalado no PC do Fernando.

- **Resultado:** 53 de 54 verificações no ensaio completo. A que falhou foi Suspender: a VM ficou sem saída de som depois de reiniciar, o painel encolheu e o meu clique automático caiu fora do botão. Suspender passou no ensaio anterior e no complementar, com o mesmo pacote.
- **Executado de verdade:** todas as ações acima, na sessão descartável da VM, refeita do zero a cada ensaio.
- **Simulado:** Bluetooth e Wi-Fi. A saída de som da VM é virtual e o brilho é por software.

## 1 · Decisões que peço

1. **Progresso no lugar do Não perturbe.** O conflito é real: durante uma cópia, o Plasma troca o círculo por um disco com o número de tarefas (`VM/02` e `VM/04`). **O Fernando dá a palavra final.** Minha recomendação é aceitar.
2. **Linha "Cancelar saída".** Acrescentei em Energia por segurança, sem desenho prévio (seção 2). O texto e a aparência estão bons?
3. **Aviso de saída escondido pelo Não perturbe.** Recomendo que a Central abra sozinha em Energia nesse caso (seção 2). Pode desenhar esse comportamento?

## 2 · Achado principal: cancelar no aplicativo não cancela a saída

**No Plasma 6.8, escolher "Cancelar" na pergunta do aplicativo não interrompe a saída.** Dez segundos depois do pedido, o sistema mostra um aviso com "Cancelar encerramento de sessão". Se ninguém responder, sai mesmo assim cerca de 2 minutos após o pedido. Vi isso acontecer na VM com um texto não salvo aberto.

**Com o Não perturbe ligado, esse aviso nem aparece na tela.** É o comportamento do próprio Plasma e vale para qualquer menu de energia, não só para a Central.

**O que fiz:** enquanto a saída corre, a primeira linha de Energia vira "Cancelar saída · Um aplicativo não fechou" e usa o cancelamento nativo (`VM/06`). Ela só fica disponível depois dos 10 segundos; antes disso mostra "Saída em andamento". Testei com o Não perturbe ligado e desligado: mais de dois minutos depois, a sessão e o texto não salvo continuavam lá.

**O que ainda falta:** com o Não perturbe ligado, quem não abrir a Central não fica sabendo da contagem. Por isso a decisão 3.

## 3 · Verificações

| Área | Resultado |
|---|---|
| Volume | Mouse, setas e mudança externa. Só a saída padrão muda, e a troca de saída aparece na hora |
| Mudo | Independente do volume |
| 125% | Mostra 125% com o cursor em 100%. Clicar no cursor, silenciar, fechar e abrir não reduz |
| Brilho | Arraste rápido termina no valor certo, sem voltar a valores antigos. Setas e mudança externa funcionam |
| Ao abrir | Nenhuma escrita em cinco aberturas |
| Não perturbe | Liga e desliga pela Central, pela bandeja e pelo atalho do Plasma, sempre iguais. Preferências intactas |
| Automático | "Automático" no bloco pequeno; motivo completo na dica, com ponteiro ou teclado, e na descrição acessível (`VM/05`) |
| Transferência | O círculo volta ao terminar e ao cancelar. Desligado durante a cópia, não reaparece. A janela nativa continua acessível (`VM/03`) |
| Rede | Leitura e uma linha nova, "Configurações de rede", que abre a página do Plasma (`VM/09`) |
| Energia | Foco neutro. Enter segurado ou repetido e clique duplo não escolhem nada |
| Impedimento real | Mostra "Impedido por" e o nome informado pelo sistema. Volta sozinho quando acaba |
| Bloquear e sessão | Bloqueou e desbloqueou. Encerrar, Reiniciar e Desligar saíram com um pedido só, sem confirmação |
| Suspender | A VM dormiu, voltou e pediu senha |
| Preservado | Tela cheia, Esc e troca de tema com o painel aberto. Clique fora e foco não foram repetidos por inteiro |

## 4 · Repouso e memória

- **Processador:** 70 ms por minuto sem a prova e de 50 a 60 ms com ela. Diferença sem significado.
- **A Central não acumula memória.** Ficou estável em 40 aberturas seguidas e em séries de volume, brilho e Não perturbe.
- **O Plasma da VM acumula, com ou sem a prova.** Depois de cópias e avisos, cresceu de 410 para 695 MB sem a prova e de 403 para 811 MB com ela, inclusive parado. Em outro ensaio chegou perto de 1,1 GB e depois recuou. Não sei ainda se a origem é o Plasma, a nossa base 0.6 ou a VM sem placa de vídeo. Vou investigar à parte, começando por uma leitura no PC.

## 5 · Reversão

- **Painéis, preferências e geometria:** iguais aos de antes. O volume de teste foi restaurado.
- **Imagem:** comparei a tela inteira sem excluir nada. O único ponto diferente foi o símbolo do clima, que mudou com o tempo (`VM/11`).
- **Volta à prova anterior:** instalei a 0.1.1 por cima, ela funcionou só para leitura, e avancei de novo para a versão nova.

## 6 · Limitações

- **Depois de suspender, a tela virtual da VM não volta a desenhar.** A sessão e a Central responderam, mas não há captura.
- **Acima de 100%,** o símbolo de volume da bandeja usa o desenho nativo com laranja.
- **Bluetooth:** com um adaptador real, os botões ainda só abrem a página do Plasma. Os comandos ficam para a etapa no PC.
- **Sem ensaio:** segundo monitor, brilho por DDC/CI e Não perturbe automático por tela cheia.

## 7 · Versões e comandos

SerraOS: `serraos-prova-07` 0.2.3 sobre `serraos-pure-glass` 0.6.0 e `serraos-visual` 0.8.0, sem alteração. Plasma e KWin 6.8.4, Qt 6.12.1.

```
serraos-prova-07 ativar
serraos-prova-07 desativar
```

## 8 · Próxima etapa

Com as três decisões, falta a etapa no PC: brilho do Dell, Bluetooth e uma conferência curta dos comandos. A escala dos símbolos do topo com texto a 150%, o OneDrive ao acordar e a reconexão do Bluetooth continuam anotados.
