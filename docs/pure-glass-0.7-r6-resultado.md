# SerraOS Pure Glass · 0.7 r6 · indicadores do topo e mensagens do OneDrive

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A r6 funciona na VM e está parada para revisão.** Nada foi instalado no PC do Fernando, que continua com a prova 0.4.2, o Pure Glass 0.6.0 e o painel 0.1.7. Os pacotes da r6 nem foram publicados: existem só em um ramo separado do projeto.

- **Versões do ensaio:** `serraos-pure-glass` 0.6.1 (bandeja) e `serraos-onedrive-painel` 0.1.8 (mensagens).
- **Resultado:** 31 de 31 verificações no ensaio final, mais um complemento curto para o botão "Detalhes".
- **Corrigido no caminho:** no primeiro ensaio, o Caps Lock voltava ao desenho antigo na segunda vez que aparecia. A correção vale para todos os itens que somem e voltam.

## 1 · O que peço na revisão

1. **Aprovação dos indicadores** em `VM/01` a `VM/04`.
2. **Aprovação das mensagens do OneDrive** em `VM/05` a `VM/07`, incluindo o botão "Detalhes", que acrescentei.
3. **Uma frase para decidir:** "tentará sincronizar novamente quando a conexão voltar" é um pouco otimista (seção 4).
4. **Decisão sobre a consolidação** proposta na seção 6.
5. **Desenhos que faltam**, pedidos no fim da seção 3. Sem pressa: não seguram a consolidação.

## 2 · Mídia

| Item | Resultado |
|---|---|
| O que o símbolo representa | O **estado**, não a ação. Tocando mostra o triângulo, pausado mostra as barras |
| Parado | O Plasma mostra o quadrado por alguns segundos e depois retira o item. Por isso usei também o `serra-media-stop` |
| Peso | O contorno passou a acompanhar os vizinhos nos dois fundos (`VM/01`) |
| Posição | Igual à anterior. O relógio não se move quando o símbolo entra ou sai |
| Ações nativas | O clique do meio continua pausando e retomando. O clique abre o painel de mídia e a dica aparece |
| Outros programas | A troca vale só para o item de mídia da bandeja. Os botões de pausa dos aplicativos não mudam |

Testado com um vídeo local real no reprodutor do sistema.

## 3 · Cobertura das 24 entradas

| Situação | Entradas |
|---|---|
| Já cobertas na 0.6 | OneDrive, Bluetooth, Brilho e cor, Redes por cabo, Volume, Área de transferência, Notificações |
| **Corrigidas e vistas na VM** | Reprodutor de mídia, Discos e dispositivos (USB), Impressoras, Teclas de bloqueio (Caps Lock) |
| Corrigidas, mas **não vistas** | Clique por permanência e Configurações da tela, que não consegui fazer aparecer na VM |
| Nativas de propósito | Cofres, Câmera, Método de entrada, Layout do teclado |
| Nativas, sem desenho no pacote ou sem teste | Bateria, KClock, Previsão do tempo, Contato, Wi-Fi, rede desconectada e discos que não são USB |
| Desativadas, sem mudança | Sessões do Kate, Lixeira, Quota de disco |

**Por que quatro ficaram nativas:**

- **Cofres:** o item só aparece com um cofre **aberto**, e o desenho é de cofre fechado.
- **Câmera:** o símbolo nativo distingue "pronta" de "em uso", com o ponto vermelho de privacidade.
- **Método de entrada:** são três estados do teclado virtual, que um desenho só não distingue.
- **Layout do teclado:** mostra a sigla do idioma.

**Desenhos que faltam.** O Fernando perguntou se esses também podem seguir o padrão do topo. É possível, com um desenho para cada estado, na mesma grade 20 × 20 e nas três versões da r6:

- **Cofres:** aberto e com erro.
- **Câmera:** pronta, em uso (mantendo o ponto vermelho) e desligada.
- **Teclado virtual:** mostrar, ocultar e desligado.
- **Rede:** níveis de sinal do Wi-Fi, Wi-Fi desconectado e cabo desconectado.

São itens que raramente aparecem no PC dele. Podem entrar na 0.7, se chegarem a tempo, ou em uma atualização depois. O layout do teclado continua com a sigla do idioma.

**Cuidados nos novos desenhos:** o número de trabalhos da impressora continua visível (`VM/03`). O desenho de Caps Lock não aparece para outras teclas presas, que usam o mesmo ícone no Plasma.

**Texto a 150%** (`VM/04`): os símbolos do SerraOS crescem juntos. Só os que ficaram nativos continuam menores, como o Contato, que o Fernando mantém oculto.

## 4 · OneDrive

O painel agora lê o erro inteiro, e não só a primeira linha. A queda de rede é reconhecida pela causa que o cliente registra na mesma tentativa.

| Situação | O que o painel mostra |
|---|---|
| Sem rede, com nova tentativa ativa | "Sem conexão" e uma frase. Sem quadro laranja (`VM/05`) |
| Sem rede e um erro sem causa clara | A frase e um aviso em português, com "Detalhes" (`VM/06`) |
| Login recusado | "Precisa de atenção", com ou sem rede, e o caminho para entrar de novo |
| Sem espaço no OneDrive ou acesso recusado a um item | Aviso próprio, com "Detalhes" |
| O cliente desistiu de reconectar | "Sem conexão" sem prometer nova tentativa, e o que fazer |
| Pausa manual durante a queda | "Pausado" (`VM/07`) |
| Rede de volta | "Sincronizando" e "Em dia" só depois que o cliente confirma |

- **"Detalhes"** mostra o texto original do cliente, sem o identificador do pedido. O registro não mudou.
- **Ajuste extra:** o cartão dizia "Em dia" em verde mesmo com um aviso aberto. Agora diz "Precisa de atenção", igual ao topo da janela.
- **Aviso do sistema:** a queda de rede também deixa de disparar a notificação "Houve um problema na sincronização".

**Sobre a frase:** o cliente não percebe a volta da rede. Ele testa de tempos em tempos, e no código o intervalo dobra a cada falha, até o limite de 1 hora. Isso pode explicar a demora depois da suspensão. Usei a frase aprovada. Uma opção mais exata seria "O OneDrive está tentando se reconectar sozinho."

**Tudo aqui foi simulado**, com mensagens no formato do cliente instalado. A conta real não foi usada. No "Detalhes", testei abrir, não fechar.

## 5 · Memória no PC

Só reaproveitei as leituras já enviadas, de 6h45 às 9h45 de 26/12, uma a cada 5 minutos.

| Período | Processo | Leitura |
|---|---|---|
| 0.6, 6h45 às 9h05 | O mesmo o tempo todo | Subiu de 257 a 334 MB em 20 minutos, depois estável perto de 314 MB |
| Prova, 9h10 às 9h20 | Dois, por reinícios do Plasma | 274 a 286 MB |
| Prova, 9h40 e 9h45 | Um, após a suspensão | 299 e 301 MB |

- **Interrupções:** reinícios do Plasma durante o teste e uma pausa entre 9h20 e 9h40, pela suspensão.
- **Tendência:** estável com a 0.6. Com a prova, os períodos são curtos demais para concluir.
- **Coleta:** o anotador continua ligado no PC até o Fernando mandar o arquivo do dia. Ele fica fora dos pacotes.

## 6 · Proposta de consolidação da 0.7

| Pacote | Conteúdo |
|---|---|
| `serraos-pure-glass` 0.7.0 | 0.6.0, Central de Controle e indicadores da r6 |
| `serraos-onedrive-painel` 0.1.8 | Mensagens da r6, em atualização separada |
| `serraos-visual` 0.8.0 | Sem mudança |

- **Sai do pacote final:** cenários de teste, `retrato`, `memoria` e medições.
- **Atualização do PC:** o 0.7.0 substitui a prova e mantém o botão no mesmo lugar, porque usa o mesmo componente. As preferências e a ativação explícita são preservadas.
- **Reversão:** um comando retira só a Central. Para voltar tudo, reinstala-se a 0.6.0, que continua no repositório. O sistema também cria um ponto de restauração antes de cada instalação.
- **Validação na VM antes do PC:** atualização com a prova ativa, atualização só com a 0.6.0, volta à 0.6.0 e novo login.
- **Fica para decisões próprias:** calendário, miniaturas e instalações novas.

## 7 · Reversão da r6

Reinstalei a 0.6.0 e o painel 0.1.7. Os painéis e as preferências ficaram iguais, e a prova 0.4.2 continuou funcionando.

## 8 · Pendente

- Central e detalhes do Bluetooth no tema escuro do PC, quando aparecer no uso normal.
- Arquivo de memória do fim do dia.

## 9 · Recortes, todos a 100%

- `VM/01`: pausa, antes à esquerda e depois à direita
- `VM/02`: tocando e parado, com a r6
- `VM/03`: Caps Lock, USB e impressora com dois trabalhos
- `VM/04`: texto a 150%, sem e com mídia
- `VM/05`: OneDrive sem rede, antes e depois
- `VM/06`: acesso recusado com detalhes, login recusado, sem espaço e erro incerto
- `VM/07`: pausa manual e em dia
