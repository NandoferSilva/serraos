# SerraOS Pure Glass · 0.7 r5 · prova física da Central de Controle

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A Central funcionou no PC do Fernando, com o brilho físico do Dell e o Bluetooth real.** Ele achou "muito útil e muito bonita" e escolheu continuar usando. A prova não foi consolidada e está parada para revisão.

- **Versão:** `serraos-prova-07` 0.4.2, sobre `serraos-pure-glass` 0.6.0 e `serraos-visual` 0.8.0, no Plasma 6.8.4.
- **Resultado:** todos os itens do roteiro físico passaram, menos a comparação de memória, que ficou incompleta (seção 5).
- **Correção da r4:** informei que a dica "Saída pendente" aparecia no botão, e ela não aparecia. Está corrigida e conferida na VM (`VM/02`). A dica comum também apareceu no PC (`PC/05`).

## 1 · O que peço na revisão

1. **Aprovação da Central no PC** (`PC/01` a `PC/06`) para planejar a consolidação da 0.7.
2. **Mensagem do OneDrive sem rede** (`PC/08`): posso esconder o texto técnico em inglês enquanto o estado for "Sem conexão"? Não mudei nada ainda.

## 2 · O que mudou da 0.3.1 para a 0.4.2

- **Bluetooth com comandos:** ligar e desligar o rádio, conectar e desconectar um aparelho já pareado. A Central não pareia nem remove aparelhos. "Adicionar dispositivo" abre o assistente nativo.
- **Resultado pelo estado real:** a linha mostra "Conectando…" e depois o estado informado pelo sistema. Se não der certo, mostra "Não foi possível conectar" (`VM/01`).
- **Dica do botão:** "Saída em andamento" antes de o cancelamento existir e "Saída pendente" depois.

Antes do PC, a 0.4.2 passou em 34 de 34 verificações na VM. Lá o Bluetooth era simulado.

## 3 · Resultados no PC

| Área | Resultado | Origem |
|---|---|---|
| Abertura | Abrir e fechar não mudou nenhum valor | Fernando |
| Brilho do Dell S2721DGF | A luz do monitor mudou de verdade. Há um pequeno atraso, que ele aceita e já existia no controle do Plasma. Voltou a 75% (`PC/04`) | Fernando e registro |
| Origem do brilho | DDC/CI permitido. Plasma e monitor informaram 75 nas três leituras, antes, durante e depois da prova | Registro |
| Volume | Funcionou e acompanhou a tecla de volume do teclado | Fernando e registro |
| Mudo | Ligou e desligou pela Central | Registro |
| Não perturbe | Ícone aparece e some. O relógio continuou no centro | Fernando e registro |
| Rádio Bluetooth | Desligou em cerca de 0,06 s e ligou em 0,6 s, duas vezes cada | Registro |
| Conectar o controle do Xbox | Confirmado em 4,5 s, com bateria de 100% (`PC/02`) | Registro e imagem |
| Desconectar o controle | Confirmado em 2,5 s | Registro |
| Adicionar dispositivo | Abriu o assistente nativo (`PC/07`) | Fernando e imagem |
| Energia e sessão | Ordem correta (`PC/06`) | Fernando e imagem |
| Suspender pela Central | Fernando testou por conta própria e funcionou | Fernando e registro |

## 4 · Retomada da suspensão

- **Rede e OneDrive:** depois da volta, o painel ainda mostrou "Sem conexão" (`PC/08`). Ele normaliza sozinho depois de um tempo, e Fernando diz que não atrapalha.
- **Mensagem do painel:** o estado está certo, mas o quadro laranja mostra só o começo de um erro técnico em inglês. É o painel copiando a primeira linha do registro do cliente.
- **Bluetooth após a retomada:** o controle do Xbox não volta sozinho, porque ele se desliga ao perder a conexão. Fernando prefere assim e pediu para não mexer. Não testamos um acessório que continue ligado.

## 5 · Memória do Plasma no PC

**Com a 0.6, não houve crescimento contínuo em 2 h 30 de sessão.** A memória chegou a 334 MB nos primeiros 30 minutos e ficou estável em 314 MB das 7:50 às 9:05.

| Situação | Leitura |
|---|---:|
| 0.6, das 7:50 às 9:05 | 314 MB |
| Prova, logo após os testes | 357 MB |
| Prova, Plasma recém-iniciado, 1 a 6 min | 267 a 288 MB |
| Prova, reativada e após a suspensão, das 9:40 às 9:50 | 286 a 301 MB |

- **O que dá para concluir:** o crescimento visto na VM não se repetiu na 0.6 com a placa de vídeo real, nesse período.
- **O que não dá:** calcular o custo da prova. As duas séries comparáveis foram interrompidas, a da 0.6 antes da primeira leitura e a da prova aos 6 minutos. O comando não avisava que levava 11 minutos.
- **Em andamento:** um anotador registra a memória a cada 5 minutos durante o uso normal, agora com a prova ativa.

## 6 · Reversão

Fernando desativou a prova e os painéis voltaram idênticos, conferidos pela assinatura dos arquivos. Depois ele reativou por escolha própria, às 9:21. O brilho terminou em 75%, como no início. O volume passou de 35% para 30% por escolha dele.

## 7 · Recortes, todos a 100%

- `PC/01`: Central completa
- `PC/02`: Bluetooth conectado e desconectado
- `PC/03`: Bluetooth desligado
- `PC/04`: brilho em 40% e em 75%
- `PC/05`: dica do botão
- `PC/06`: Energia e sessão
- `PC/07`: assistente nativo, com o nome de um aparelho próximo coberto
- `PC/08`: OneDrive após a retomada
- `VM/01`: conectando e falha ao conectar
- `VM/02`: dica em andamento e pendente

As imagens do PC são todas no tema claro. No escuro, a Central só foi vista na VM.
