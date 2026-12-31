# SerraOS · Piloto 04 · Rodada 1 · Controles compartilhados da bandeja

**Resultado: viável nos quatro painéis.** Volume, Bluetooth, Redes e Brilho e cor recebem o desenho da Central de Controle sem trocar a função nativa: o Plasma continua dono de valores, cliques, teclado e conexões. Prova só na VM. Nada foi publicado nem instalado no PC, e a base continua na 0.7.13-1.

- Pranchas: `1-antes-e-depois-escuro.png`, `2-recorte-claro.png`, `3-estados.png`
- Revisão: ramo `controles-01`, `f6e7a1f`. Pacote separado `serraos-prova-controles` 0.1.0-1, SHA-256 `2f258c17511ff2ed544d59fc2ee46f79e571cb9d4358c1d2c682881e642a7570`
- Ensaio final: 88 verificações em dez VMs, com o mesmo pacote, sem falha. Base com Plasma 6.8.4 e a configuração do PC (Central, miniaturas, bandeja e indicadores ativos)

## Estratégia recomendada

**Vestir o controle nativo, só dentro do painel aberto.** O desenho do Plasma fica transparente e o nosso é pintado no mesmo lugar. Os controles são reconhecidos pelos tipos públicos do Qt (barra, chave, escolha, aba, botão, campo). O que não for reconhecido continua como o Plasma desenha.

| Caminho | Por que sim ou não |
|---|---|
| **Vestir localmente (recomendado)** | Alcança só estes painéis e se desfaz por inteiro |
| Mudar o estilo de controles do Plasma | Mudaria todos os miniaplicativos e a Central, sem poder limitar a quatro painéis |
| Copiar os miniaplicativos | Passaríamos a manter a lógica de rede, som e Bluetooth a cada versão do KDE |

**Custo desta escolha:** ela depende da estrutura interna dos painéis do Plasma 6.8. Uma versão nova pode deixar uma peça sem reconhecer; ela apareceria nativa, funcionando. Os cartões, as divisas e a altura são a parte mais sensível.

Para a rodada 2, sugiro levar isso para dentro do Pure Glass como módulo próprio, com a mesma chave de ligar e voltar das outras partes.

## O que é comum, local e nativo

| Alcance | Peças |
|---|---|
| **Comum aos quatro** | Barra, chave, escolha, abas, botão, campo, realce e foco, título de seção, título do painel. Cores e tons vêm dos mesmos componentes da Central, com o destaque do sistema |
| **Local** | Volume: cartões de saída, entrada e limite. Bluetooth: rádio em cartão, com a chave à direita. Bluetooth e Redes: cartão da lista com divisas. Brilho: um cartão para o monitor, outro para luz noturna e tema |
| **Continua nativo** | Menus, dicas, aviso laranja do volume, gráfico de velocidade, texto dos detalhes, barra de rolagem, indicador de espera e ícones coloridos dos aparelhos |

Preservados: 432 px úteis, vidro, borda, desfoque, posição e um painel por vez. As alturas mudam com o conteúdo: Redes e Brilho perderam a sobra vazia de baixo, e Volume cresceu 54 px por causa dos cartões.

## Fluxos

| Painel | Exercitado | Real ou simulado |
|---|---|---|
| Volume | Escolher saída e entrada; arrastar, clicar e rodar a barra; silenciar um aplicativo e um microfone sem mexer nos outros; menu; limite de 150%; tudo por teclado | Serviço de som real, aparelhos e aplicativos virtuais |
| Bluetooth | Rádio, conectar, desconectar, lista vazia, nome longo, 16 e 30 aparelhos, teclado | Serviço **simulado**; a tela e os pedidos enviados são reais |
| Redes | Conexão ativa, busca, detalhes e volta, senha no painel, Wi-Fi desligado e religado; o cabo da VM ficou de pé | Pedidos reais ao serviço de rede, em rádios simulados pelo kernel. A conexão com senha foi pedida uma vez e chegou à etapa do endereço; não terminou, porque só a rede “Casa da Serra” distribui endereços nesse ensaio |
| Brilho e cor | Barra, roda e porcentagem; suspender a luz noturna; trocar o tema | Brilho por software da VM. **"Sem monitor ajustável" é só visual** |

- Cada ação conferida gerou um pedido só. O foco fica visível.
- Tema e destaque trocados com o painel aberto valem na hora e na reabertura.
- Texto a 150%: os quatro painéis cabem, nomes longos terminam em reticências, e a lista de 30 aparelhos rola até o fim.
- Primeira abertura na sessão: nenhum quadro capturado mostrou o desenho antigo.

## Contraste medido na tela

| Situação | Texto (meta 4,5) | Barras, chaves e marcas (meta 3) |
|---|---|---|
| Vidro Médio com a paisagem, e modo sólido | mínimo **4,87** | mínimo **3,19** |
| Extremos, tema claro | mínimo **4,87** | mínimo **4,1** |
| Extremos, tema escuro, vidro Alto sobre branco puro | **3,05 a 3,97** nos textos secundários | mínimo **3,23** |

**Desvio:** no último caso, títulos de seção, legendas e "Testar…" ficam abaixo de 4,5. Subir esses tons mudaria a paleta da Central, então deixei como está para decisão.

## Efeito nos outros componentes

- **Muda:** o cabeçalho da janela da bandeja é um só. O peso do título e o desenho dos botões aparecem também em Notificações, Área de transferência, Bateria, Tela e nos demais.
- **Imagem idêntica, com a prova ligada:** o conteúdo desses painéis abaixo do cabeçalho, a grade, a Central, o topo e a Dock.
- As dicas e o Não perturbe no histórico não têm peça vestida; não fiz um ensaio dirigido a eles.

## Custo

Processador do Plasma na VM, em 10 s parado, como parte de um núcleo:

| | Nativo | Com a prova |
|---|---|---|
| Painel fechado | 1,9% | 1,9% |
| Volume aberto | 0,9 e 3,1% | 3,1 e 3,1% |
| Redes aberto | 13,9 e 15,0% | 17,5 e 18,0% |

Redes atualiza a velocidade o tempo todo, e ali há um acréscimo de cerca de 3 pontos. Não há consulta periódica: painel aberto e parado não refaz nada. Falta medir no PC.

## Reversão

Desligar a prova devolveu os quatro painéis com imagem idêntica à de antes. Depois de remover o pacote, não sobrou arquivo e as preferências comparadas ficaram iguais, **com o sino sempre à vista**. Sem um dos módulos do SerraOS, os painéis abrem nativos.

## Encontrado no caminho

1. **Já existe na 0.7.13-1:** ao ligar "Aumentar o volume máximo", o aviso laranja aparece, mas o painel não cresce, e a lista passa a rolar (308 px à vista de 390). A prova corrige; convém levar à base.
2. **Um clique em Silenciar não teve efeito** com a prova, em uma bateria intermediária. Repeti 60 cliques com ela e 60 no painel nativo: nenhum se perdeu com a prova, e um se perdeu no nativo. Portanto também acontece sem ela; a causa, na VM ou no Plasma, não foi identificada.

## Para o Chat decidir

1. O título mais forte do cabeçalho vale para toda a bandeja, ou só para estes quatro painéis? Sugiro toda a bandeja, por coerência.
2. O Volume mostra o nível do som ao vivo como uma linha fina dentro da barra. Manter ou retirar?
3. O aviso laranja do volume entra na próxima rodada ou continua nativo?
4. O desvio de contraste no extremo é aceitável?

## Lacunas

PC real: Bluetooth, Wi-Fi e brilho do monitor físico; escala fracionada; segundo monitor; leitor de tela; custo com a placa de vídeo.

## Tempo

| Etapa (30/12) | Horário |
|---|---|
| Leitura e levantamento na VM | 17:21 às 17:41 |
| Primeira versão e ajustes de desenho | 17:41 às 18:43 |
| Contraste, primeira abertura e estados | 18:43 às 19:43 |
| Entrada de som, entorno, retirada e pranchas | 19:43 às 20:30 |

Aguarda a avaliação antes de integrar.

## Correção, na rodada 2

A comparação da Área de transferência e do indicador de câmera não valia: vazios, eles não abriam, e as duas fotos mostravam só o papel de parede. A Área de transferência foi comparada com conteúdo na rodada 2; a câmera segue sem ensaio.
