# SerraOS Pure Glass · 0.7 r1 · viabilidade da Central de Controle

**24 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A Central aprovada é viável no Plasma 6.8.4, com posição, vidro e raio da prévia.** Nada foi programado nem alterado no PC.

**Base da análise:** código do KDE na versão 6.8.4, código do SerraOS, uma leitura das interfaces na VM e outra no PC do Fernando (`PC/01-leitura-do-pc.png`). O que não foi testado está indicado como ensaio.

**O HTML da prévia não chegou até mim.** Usei as medidas do roteiro. Por favor, envie `SerraOS-0.7-r1-Central-de-Controle.html` com o próximo roteiro: preciso dele para conferir a fidelidade.

## 1 · Decisões de Fernando e o que falta no desenho

**Decidido por Fernando em 24/12, depois da análise:**

- **Energia sem confirmação.** Escolher Suspender, Reiniciar, Encerrar sessão ou Desligar executa na hora, como no Windows. Ele conhece o risco de um clique errado e o considera muito pequeno. Se um dia houver confirmação, deve ser no painel, não na tela do KDE.
- **Sem Luz noturna.** Ele não gosta do recurso e não precisa dele. O bloco sai da Central. O recurso continua nas Configurações do sistema.

**Falta no desenho:**

1. **Grade com três blocos.** Sem a Luz noturna ficam rede, Bluetooth e Não perturbe. É preciso definir a nova composição e se a altura de 414 px diminui. Prefiro não preencher o espaço com um controle que ele não pediu.
2. **Submenu de Energia sem confirmação.** As quatro ações ficam no segundo nível, então ainda são três cliques até desligar: abrir a Central, Energia e a ação. Sugiro que o teclado não entre com uma ação já selecionada, para um Enter repetido não desligar o PC.
3. **Rede.** O PC tem cabo conectado e também Wi-Fi, hoje sem uso. Falta o desenho para Wi-Fi conectado e para sem rede.
4. **Recursos ausentes.** Recomendo recolher a linha de brilho ou de volume quando o controle não existir, e reduzir a altura do painel. Bluetooth sem adaptador some, e a grade precisa de uma versão com dois blocos.

## 2 · Componente, posição e foco

**Recomendação:** um miniaplicativo do SerraOS para o botão, entre a bandeja e o traço da área de trabalho, e uma **janela própria** para o painel, no mesmo princípio da Central de Aplicativos.

| Caminho | Resultado | Diferença visível |
|---|---|---|
| **Janela própria (recomendado)** | 374 × 414, raio 21, 15 px da lateral, topo em 44 | Nenhuma prevista |
| Pop-up nativo do Plasma | Âncora, foco e fechamento prontos | Raio de cerca de 6 px, vidro e borda do Breeze, uma só margem para todos os lados |
| Item dentro da bandeja | Menos código | Não fica entre a seta e o traço; abre no pop-up da bandeja |

O pop-up nativo não permite desligar o fundo do tema. Mudar esse fundo no tema alteraria também o calendário e a bandeja.

- **Posição.** A barra tem 40 px, então o topo em 44 é uma margem de 4 px. O painel fica preso ao canto direito do monitor do botão, sem depender da largura da bandeja.
- **Centralização.** Não interfere. Os dois espaçadores do Plasma compensam a largura de cada lado, e o relógio continua no centro enquanto houver espaço. Quando o ícone de contatos saiu, a hora não se moveu.
- **Abrir e foco.** O painel recebe o teclado ao abrir. Ao fechar, o KWin deve devolver o foco à janela anterior. **Requer ensaio.**
- **Esc.** Volta um nível ou fecha. Já usamos essa técnica na Dock.
- **Clique fora.** Fechar ao perder o foco cobre janelas e, em princípio, a área de trabalho. **O ponto delicado é clicar no topo ou na Dock**, que podem não tirar o foco do painel. Como são do mesmo processo, dá para detectar o clique ali, sem janela transparente. **Requer ensaio.**
- **Jogos.** A janela ficaria na camada dos painéis, abaixo de um jogo em tela cheia ativo. Sem atalho global e sem abertura automática, só o clique no botão a abre.

## 3 · Origem de cada controle

"Pública" é uma interface feita para outros programas. "Interna" é do Plasma e pode mudar entre versões.

| Controle | Origem do estado | Mudança externa | Se faltar | Tipo |
|---|---|---|---|---|
| Rede | NetworkManager | Sinal imediato | "Sem rede" | Pública |
| Bluetooth | BlueZ, pela biblioteca BluezQt | Sinal imediato | Bloco some | Pública |
| Não perturbe | Serviço de notificações do Plasma | Sinal imediato | Bloco inativo | Leitura por D-Bus; ligar usa módulo do Plasma |
| Brilho | PowerDevil | Sinal, com a exceção abaixo | Linha some | D-Bus do Plasma |
| Volume | PipeWire, pela biblioteca PulseAudioQt | Sinal imediato | Linha some | Pública |

Todos funcionam por aviso, **sem consulta contínua**. As interfaces de brilho e notificações responderam na VM e no PC. A luz noturna também respondeu e está desligada no PC.

### Brilho no Dell S2721DGF
- **É brilho real do monitor.** O PC detectou DDC/CI, que envia o comando pelo cabo DisplayPort, e o brilho por software está desligado. A leitura foi de 75%. Em 14/12 já havia sido registrado como funcionando.
- **Arraste.** O PowerDevil espaça os comandos em cerca de meio segundo para proteger o monitor. O número acompanha o dedo, mas a luz da tela pode mudar em degraus. Não convém animar a barra esperando a resposta.
- **Botões do próprio monitor.** Se o brilho mudar por eles, o sistema **não é avisado** e o valor pode ficar desatualizado até o próximo ajuste. É um limite do Plasma.
- **Sem DDC/CI.** O KWin pode escurecer a imagem por software. O controle continua aparecendo, como na VM, mas não altera a luz do monitor.

### Bluetooth
- No PC: adaptador ligado, um aparelho pareado e conectado.
- É possível ligar e desligar, listar aparelhos pareados, conectar, desconectar e mostrar a bateria **quando o aparelho informa**.
- Parear um aparelho novo deve abrir o assistente do KDE. Não recomendo refazer essa parte agora.
- Se o teclado ou o mouse for Bluetooth, desligar pode deixar a pessoa sem controle. Por isso o clique no bloco deve abrir detalhes, como você propôs, e não desligar.

### Não perturbe
- Por padrão, o Plasma também o ativa sozinho com um aplicativo em tela cheia, com telas espelhadas ou quando um programa pede. O bloco deve mostrar o estado real e, ao desligar, retirar também esses motivos, como o botão nativo faz.
- Ligado pelo nosso botão, fica até ser desligado.

### Volume
- Mudo e nível são independentes: ao tirar do mudo, volta o nível anterior sem guardarmos nada.
- O painel controla a saída padrão. No PC é o headset Corsair, a 40%. Uma troca de saída aparece na hora.
- O Plasma aceita volume acima de 100%. Sugiro limitar a barra a 100% e mostrar o número real se vier de fora.

## 4 · Bloqueio, suspensão e fim de sessão

O caminho recomendado é o módulo de sessão do próprio Plasma (`org.kde.kworkspace`), usado pelos botões nativos. É instalado para outros programas, mas o KDE não garante que não mude.

| Ação | Caminho | Confirmação |
|---|---|---|
| Bloquear | Bloqueio de tela do KDE | Nenhuma |
| Suspender | systemd-logind, com autorização se necessário | Nenhuma |
| Reiniciar, encerrar, desligar | Encerramento de sessão do Plasma | Nenhuma, por decisão de Fernando |

- **Sem a tela do KDE.** O próprio módulo tem a opção de pular a confirmação. Não é preciso mudar a preferência geral do KDE, que continua valendo para outros caminhos, como o menu da área de trabalho.
- **Permissões.** O módulo informa quais ações existem. No PC, suspender, reiniciar e desligar estão liberados. **Hibernar não está disponível** e não deve aparecer.
- **Trabalho não salvo.** O encerramento passa pelos aplicativos, que podem pedir para salvar ou cancelar. Essa proteção continua mesmo sem confirmação, nos programas que a oferecem. A suspensão não fecha nada.
- **Impedimentos ativos.** Um programa pode bloquear a suspensão ou o desligamento. O módulo do Plasma ainda mostra a ação como disponível e não diz o motivo. Podemos ler a lista do sistema e mostrar algo como "Impedido por: nome do programa".
- **Suspensão no PC.** Testada em 24/12 às 04h03, depois da consulta: **funcionou** (suspensão profunda, uma tentativa, nenhuma falha). Ver a seção 8.

Nenhuma ação de energia ou sessão foi executada nesta análise.

## 5 · O que é possível, o que requer ensaio e a alternativa

| Item | Situação | Alternativa nativa |
|---|---|---|
| Botão, posição e relógio central | Possível agora | Item na bandeja |
| Vidro, raio, níveis e modo sólido | Possível agora, já feito na Dock e na Central | Pop-up do Breeze |
| Leitura de todos os estados | Possível agora | Ícones atuais da bandeja |
| Fechar ao clicar no topo ou na Dock | Requer ensaio | Pop-up nativo |
| Volta do foco | Requer ensaio | Pop-up nativo |
| Brilho em arraste no Dell | Requer ensaio no PC | Controle nativo de brilho |
| Bluetooth com aparelho | Requer ensaio no PC; a VM não tem Bluetooth | Item nativo |
| Suspender e acordar | Testado no PC, liberado | Menu nativo |
| Escala fracionada, texto grande e segundo monitor | Requer ensaio na VM | – |

## 6 · Menor prova reversível

Um pacote separado, `serraos-prova-07`, somente na VM, sobre a 0.6.0. Desligar devolve o layout salvo, como na prova da 0.6.

**Etapa 1 · só leitura**
- Botão e painel no desenho aprovado, claro e escuro, com vidro e sólido.
- Estados reais de rede, Bluetooth, brilho, volume e Não perturbe, atualizados quando mudam por fora.
- Barras e blocos não alteram nada. Energia mostra a lista, **sem ligação com o sistema**.
- Verificar: 20 aberturas e fechamentos, Esc, Tab, clique em janela, área de trabalho, topo e Dock, volta do foco, tela cheia, relógio no centro, troca de tema com o painel aberto e custo parado.

**Etapa 2 · controles, depois da sua revisão**
- Volume, mudo, brilho e Não perturbe passam a agir.
- Bloquear, reiniciar, encerrar e desligar testados na VM, que pode ser desligada sem risco, incluindo um programa com trabalho não salvo.

**Etapa 3 · PC**
- Teste curto do brilho no Dell e do Bluetooth. Suspender pelo botão da Central.

## 7 · Registro

- **Instalações novas:** de acordo com manter a ativação explícita durante a 0.7 e com as três ilhas como layout legado. A decisão final é do Fernando.
- **Troca automática com a 0.6 consolidada no PC:** ainda não relatada. Fica para o uso normal.
- **Fora desta consulta:** calendário, seletor de janelas e contraste de 2,4∶1.

## 8 · Ensaio de suspensão no PC · 24/12

Feito por comando, com a 0.6.0 em uso. O PC ficou 54 segundos suspenso.

| Item | Resultado |
|---|---|
| Ventoinhas e luzes | Pararam |
| Acordar | Só pelo botão do gabinete. Teclado e mouse não acordam, e **Fernando prefere assim** |
| Tela | Voltou normal, pedindo a senha |
| Janelas, vidro da Dock e ícones do alto | Iguais |
| Brilho, volume e saída de som | Mesmos valores nas leituras de antes e depois (75% e 40%) |
| Internet por cabo | Demorou um pouco e voltou sozinha |
| OneDrive | Mostrou erro de conexão enquanto a rede voltava, depois normalizou |
| Aparelho Bluetooth | Não testado: nada estava conectado |

- As linhas "GPU reset" do registro são o reinício que o driver da placa AMD faz ao suspender. Não são falha.
- **Pendência do painel do OneDrive:** ao acordar, esperar a rede por um tempo curto antes de mostrar erro.
