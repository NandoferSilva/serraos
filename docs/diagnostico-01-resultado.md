# SerraOS · Pure Glass · Diagnóstico 01 · Painéis, avisos e indicadores

**28/12/2026 · Retorno do Claude para a direção e Fernando · nada foi implementado, publicado ou instalado no PC**

## Recomendação

**O desenho aprovado é viável sem substituir os serviços do KDE.** A bandeja, os avisos e os indicadores continuam nativos por baixo. O SerraOS entra em três camadas, da mais segura para a mais trabalhosa:

| Camada | O que resolve | Dependência |
|---|---|---|
| **1. Estilo do Plasma** | Vidro, cantos, contorno e sombra em todas as superfícies de uma vez. Depois, botões, chaves, barras, busca e listas | Recurso oficial do KDE. O SerraOS já tem um estilo próprio, o da Dock |
| **2. Moldura por código** | Quatro níveis de vidro, distância das bordas e altura | Nomes internos do Plasma, como nas miniaturas |
| **3. Conteúdo próprio** | Um desenho interno diferente do nativo: Mídia, avisos e indicadores | Propriedade pública para os painéis. Nomes internos para avisos e indicadores |

**Primeiro piloto: Reprodutor de mídia e Bluetooth.** A Mídia testa as três camadas. O Bluetooth testa até onde as duas primeiras vão sozinhas, com o conteúdo nativo.

**Principal limite:** todos os painéis da bandeja usam **uma única janela**, com um tamanho só. O Plasma grava esse tamanho a cada fechamento e o usa em todos os painéis. A altura conforme o conteúdo funciona, mas não convive com um tamanho escolhido à mão sem uma regra nossa (decisão 1).

## Como foi examinado

- **VM:** Plasma, KWin e plasma-pa 6.8.4, Qt 6.12.1, KDE Frameworks 6.33, Firefox 162.0.2. Tela de 2560 × 1440 a 100%, tema escuro.
- **PC:** o último registro que tenho é Plasma 6.8.4 e Firefox 162.0.1. A versão do Qt e a lista da bandeja no PC não foram conferidas nesta rodada.
- **Sonda descartável:** um pequeno componente de teste, só na VM, para observar as janelas e experimentar uma técnica por vez. Foi retirado no fim. Os esboços das imagens **não são proposta visual**.
- **Legenda:** **VM** é o que vi funcionar. **Código** é leitura do fonte da mesma versão. **Hipótese** ainda precisa de teste.

## Matriz por caminho técnico

| Superfície ou grupo | Origem e evidência local | O que pode ser compartilhado | Limite e alternativa nativa | Risco e próximo teste |
|---|---|---|---|---|
| Painéis da bandeja, 8 dos 9 | `org.kde.plasma.systemtray`. Uma janela `AppletPopup` recebe o conteúdo de cada miniaplicativo. **VM e código** | Estilo, moldura, cabeçalho, voltar, fixar, Esc e clique fora, que já são nativos | O tamanho é comum a todos. Sem a moldura, sobra o vidro do estilo | Médio. Piloto na VM |
| Conteúdo de cada painel | Miniaplicativo próprio. `fullRepresentation` aceita outro conteúdo. **VM:** esboço hospedado e botão comandando o tocador (`VM/06`) | Controles pelo estilo. Dados e ações do miniaplicativo nativo | A troca só vale antes de o painel ser criado. Sem ela, o painel nativo volta | Médio. Refazer a troca quando o miniaplicativo renasce |
| Tempo, painel 9 | `org.serraos.topo.clima`, **nosso**, em outra janela `AppletPopup`. **VM** | Tudo, com o calendário e a Central | Nenhum do KDE. Faltam os dados por hora | Baixo |
| Avisos flutuantes | `org.kde.plasma.notifications`. Uma `NotificationWindow` por aviso. **VM** | Estilo, moldura e material. Modelo e ações iguais aos do histórico | Se uma peça interna faltar, o aviso fica nativo com o estilo | Alto, por causa das ações. Piloto separado |
| Histórico, painel 7 | O mesmo miniaplicativo, dentro da bandeja. **Código** | Botões, resposta, tarefas e miniaturas com os avisos | Agrupamento e limpeza são próprios do histórico | Médio |
| Volume, brilho e microfone | Uma `OsdWindow` do plasmashell para os três. **VM** | Um desenho para os três e para os demais indicadores | Os dados são poucos (seção 4) | Baixo a médio. Piloto separado |
| OneDrive | Aplicativo nosso. O item da bandeja abre a janela dele. **VM e código** | Material e controles, no próprio aplicativo | Não passa pela janela da bandeja | Baixo, em etapa própria |
| Menus de aplicativos externos | Desenhados pelo aplicativo ou pelo Qt. **Código** | Nada pela bandeja | Permanecem nativos. Vão para "Janelas e apps" | Fora do escopo |

## 1 · O que as imagens mostram

**A moldura sozinha não basta** (`VM/01`, coluna do meio). Sobram faixas escuras em três lugares: no cabeçalho de **todos** os painéis, no rodapé da Mídia e no rodapé do Volume. Nas Redes e na Área de transferência, a busca também mantém fundo opaco.

**O estilo resolve as faixas de uma vez** (`VM/01`, à direita, e `VM/02`). Na sonda, usei um cabeçalho vazio. Pelo código, basta o estilo não trazer cabeçalho: o próprio Plasma deixa de desenhar a faixa. Botões, chaves, busca e barras continuam no desenho do Breeze até o estilo cobri-los também.

- **Alcance do estilo:** o mesmo arquivo vestiu os painéis, o Tempo, os avisos e os indicadores. Pelo código, alcança também o KRunner e a janela da Área de transferência aberta por atalho.
- **Vidro desligado ou sem desfoque:** pelo código, o Plasma escolhe entre dois desenhos do mesmo estilo, um com desfoque e outro sem. A versão sólida entra sozinha.
- **Níveis de vidro:** cada arquivo tem uma opacidade fixa. O estilo traria o Médio, e a moldura aplicaria os outros níveis.
- **Posição:** o painel nativo encosta na barra e na lateral direita. Na VM, afastei-o para 44 px do topo e 19 px da direita, com os quatro cantos (`VM/03`). Os 15 px do estudo são só um ajuste.
- **Altura:** 300 px funcionaram com o painel aberto. Ao trocar de painel, o seguinte herdou os 300 px, e o valor foi gravado.
- **Largura:** o nativo tem 432 px úteis. No código, esse é o mínimo da bandeja e também o da Área de transferência, portanto os 394 px do estudo não servem a todos.

## 2 · Os nove painéis

| Painel | O que o nativo tem e o HTML não mostra | O que o HTML pede e falta conferir | Camadas |
|---|---|---|---|
| 1 · Mídia | Velocidade, repetição, atalhos de teclado, volume pela roda, abrir e encerrar o tocador, abas quando há várias fontes | Capa panorâmica: a imagem do tocador pode ser quadrada, pequena ou não existir. Sem duração, a linha de tempo some | 1, 2 e 3 |
| 2 · Volume | Menu de cada dispositivo, dispositivos virtuais, silenciar tudo, entradas na aba Aplicativos, manter aberto | Nada estrutural | 1 e 2 |
| 3 · Redes | Modo avião, dados móveis, velocidade em gráfico, detalhes, ler e mostrar QR, página de login da rede | Ponto de acesso é um botão, só com Wi-Fi livre | 1 e 2 |
| 4 · Bluetooth | Enviar arquivo, detalhes, bateria do aparelho, esquecer, copiar endereço | Nada estrutural | 1 e 2 |
| 5 · Brilho e cor | Vários monitores, brilho e cor do teclado, transições da luz noturna | "Modo escuro" aplica o tema na hora. A convivência com a troca automática é **hipótese a testar** | 1 e 2 |
| 6 · Área de transferência | Estrela, filtro, editar, QR, executar ação, aviso de dado sensível | O alfinete do HTML corresponde à estrela | 1 e 2, depois 3 se quiserem os rótulos de tipo |
| 7 · Notificações | Prazo do Não perturbe, grupos, resposta, detalhes da tarefa | O cartão por aviso é diferente da lista nativa | 1 e 2, depois 3 junto com os avisos |
| 8 · Notificações e status | A grade mostra o que está oculto agora, e não uma lista fixa | "Ver notificações" não existe no nativo | 1 e 2 |
| 9 · Tempo | É nosso: atual, máxima, mínima, horário e troca de cidade | **Dados por hora não são pedidos hoje.** Nossa fonte só pede o atual e os dias. Dá para acrescentar | 1, 2 e 3 |

**Clima repetido:** os dois são independentes. Na VM, o da esquerda mostrava São Paulo, e o da bandeja ainda pedia a localização.

## 3 · As 24 entradas

A lista da VM tem as mesmas 24. "Visto" quer dizer que abri o painel na VM.

| Entrada | Identificador `org.kde.…` | Destino |
|---|---|---|
| Reprodutor de mídia, Volume, Redes, Bluetooth, Brilho e cor, Área de transferência, Notificações | `plasma.mediacontroller`, `volume`, `networkmanagement`, `bluetooth`, `brightness`, `clipboard`, `notifications` | Painéis 1 a 7. Vistos, com Bluetooth simulado |
| Cofres, Previsão do tempo, Configurações da tela, Discos e dispositivos, Energia e bateria | `plasma.vault`, `plasma.weather`, `kscreen`, `plasma.devicenotifier`, `plasma.battery` | Janela da bandeja. Vistos. Camadas 1 e 2 bastam |
| Contato, Impressoras, Câmera, Teclas de bloqueio, Clique por permanência | `merkuro.contact.applet`, `plasma.printmanager`, `cameraindicator`, `keyboardindicator`, `dwellclicker` | Têm painel do mesmo tipo. **Abertura não vista:** estavam inativos ou não os abri |
| Método de entrada, Layout do teclado | `plasma.manage-inputmethod`, `keyboardlayout` | **Sem painel.** O clique executa a ação |
| KClock | `plasma.kclock_1x2` | Vem do aplicativo KClock. Não estava carregado, não verificado |
| OneDrive | Item de aplicativo, `OneDrive` | Janela própria, nossa |
| Sessões do Kate, Lixeira, Quota de disco | `plasma.addons.katesessions`, `trash`, `diskquota` | Desativados. Não reativei. Se um dia forem ligados, recebem o estilo |

- **Mídia e Bluetooth nascem e morrem** com o tocador e com o serviço de Bluetooth. Ao fechar e reabrir o tocador, a troca de conteúdo se perdeu, como esperado. O piloto precisa refazê-la sempre.
- **Sete acessos do painel 8:** cinco foram vistos na mesma janela da bandeja. Contatos e Impressoras têm painel do mesmo tipo, e a abertura deles não foi vista.

## 4 · Avisos flutuantes

- **Controle do Plasma:** ordem, posição, duração, Não perturbe e ações ficam no KDE. O conteúdo próprio só muda o desenho.
- **Provado na VM com um esboço** (`VM/04`): o botão chegou ao aplicativo de origem, o × fechou, o aviso não expirou com o ponteiro em cima e expirou depois que ele saiu.
- **Linha dourada:** é o **tempo restante** do aviso, na cor de destaque do sistema, que no PC vem do papel de parede. Na VM ela é azul. Existe uma preferência nativa para ocultá-la.
- **Medidas:** o nativo usa 324 px de largura e 18 px entre avisos. Mudei para 366 e 11 px, e o empilhamento acompanhou.
- **Tela cheia:** pelo código, o aviso comum fica atrás do aplicativo em tela cheia, e o crítico, na frente. Não muda.

| Exemplo | O que encontrei | Consequência |
|---|---|---|
| Dois avisos | Uma janela por aviso, posicionadas pelo Plasma | O empilhamento aprovado sai quase de graça |
| Captura de tela | O Spectacle envia o **endereço do arquivo**. O Plasma põe os botões sobre a imagem | Separar os botões exige a camada 3. A prévia pode usar o arquivo inteiro |
| Mensagem com foto | O Firefox usa o **serviço do sistema**. A foto chega como imagem do aviso, sem dizer que é um avatar | Manter a imagem inteira em cantos suaves. O círculo não tem base segura |
| Imagem ampla | Imagem enviada dentro do aviso é reduzida a **256 × 256 px**, pelo código | Só com arquivo dá para usar área ampla com nitidez |
| Somente texto | Altura já compacta. O corpo tem limite e rola | Sem obstáculo |
| Cópia | Um só aviso, de 13% a 28% na mesma janela, com Pausar, Cancelar e Detalhes | O progresso real já é separado do tempo restante |

**Fora da cobertura:** avisos que um site desenha dentro da própria página e os painéis internos do Firefox.

## 5 · Volume, brilho e microfone

**Os três usam a mesma janela.** Quinze ajustes seguidos atualizaram uma só, sem duplicar. Pelo código, ela não recebe foco, deixa o clique passar, fica acima da tela cheia e dura 1,8 s.

| Situação | O que o Plasma informa | O que dá para fazer |
|---|---|---|
| Volume | Valor e limite. Acima de 100%, a cor muda | Linha aprovada, com o limite preservado |
| **0% ou mudo** | **O mesmo recado, "Sem áudio"** (`VM/05`) | Consultar o estado do som, que a Central já lê. Isso dá "0%", "Mudo" e o nível guardado |
| Brilho, um monitor | Percentual | Linha com sol |
| Brilho, vários monitores | Uma lista em texto, pelo código | Manter texto nesse caso |
| Microfone, ajuste | Percentual | Linha com microfone |
| Microfone, mudo ou reativado | "Sem som" ao silenciar. Ao reativar, só o percentual | Ler também o estado do microfone, que a Central ainda não acompanha, para escrever "Ativado" |

- **Posição:** o KWin centraliza a janela a dois terços da altura, longe da Dock. Os 296 × 46 px funcionaram e continuaram centralizados.
- **Outros recados na mesma janela:** layout do teclado, Bluetooth, perfil de energia, Não perturbe e outros. O desenho precisa de uma forma "ícone e texto".
- **Desligar o indicador nativo não é caminho:** com ele desligado, o Plasma também deixa de avisar o que mudou. É preciso vestir a janela nativa.
- **Tela de bloqueio:** usa uma cópia própria, que fica nativa.

## 6 · Riscos e como voltar

- **Nomes internos** (camadas 2 e 3 de avisos e indicadores): cada peça é conferida antes de vestir. Se faltar alguma, a superfície fica nativa com o estilo, como já fazem as miniaturas.
- **Desfoque:** nestas janelas, o Plasma refaz o desfoque quando o tamanho muda. O pedido precisa voltar junto com esse sinal, sem verificação contínua. É a lição da 0.7.5.
- **Conteúdo hospedado:** ele é criado no contexto do Plasma. Precisa ser um arquivo independente, que recebe o miniaplicativo depois.
- **Retorno:** retirar a moldura devolveu o painel de Volume sem diferença visível. Sem a troca, o painel de mídia nativo voltou.
- **Dock e miniaturas:** o estilo é compartilhado com os indicadores da Dock. O piloto precisa reconferir as duas.

## 7 · Ordem sugerida

1. **Piloto na VM:** fundo do estilo nos dois temas, moldura, Mídia e Bluetooth.
2. **Indicadores:** pequenos, isolados e com ganho diário.
3. **Avisos flutuantes** e, com as mesmas peças, o histórico.
4. **Controles do estilo** e revisão de Volume, Brilho, Redes, Área de transferência e grade.
5. **Tempo**, com os dados por hora se forem aprovados.
6. **Conferência** das entradas raras, só com o estilo.

### Escopo mínimo do piloto

- Estilo com fundo de vidro e versão sólida, claro e escuro. Sem mexer ainda em botões e chaves.
- Moldura na janela da bandeja: quatro níveis, 44 px do topo, 15 px da direita e altura conforme o conteúdo.
- Mídia com o conteúdo do estudo. Bluetooth com o conteúdo nativo.
- Ativação e retorno por comando, separados do restante.

### Aprovado se

- **Mídia:** várias fontes, título longo, sem capa, sem duração, posição, atalhos e ações indisponíveis. O ícone e o botão do meio continuam como na 0.7.1.
- **Bluetooth:** ligar, conectar, detalhes, lista vazia e aparelho que chega com o painel aberto.
- **Janela:** voltar, fixar, Esc, clique fora, Tab com foco visível e troca entre painéis sem salto nem corte.
- **Renascimento:** fechar e reabrir o tocador e o serviço de Bluetooth.
- **Aparência:** claro, escuro, os quatro níveis, sem desfoque e texto a 150%.
- **Regressão:** Dock, miniaturas, vidro ao desmaximizar, calendário e Central.

**Volta se** alguma ação nativa sumir, se um painel abrir vazio ou se o tamanho gravado do usuário se perder. O retorno precisa devolver o estilo, a janela e o tamanho anteriores.

## 8 · Decisões para a direção

1. **Tamanho.** Recomendo altura automática pelo conteúdo e **uma largura única** para todos os painéis da bandeja. O tamanho antigo do usuário fica guardado para a volta. O custo é que arrastar a borda deixa de fixar a altura.
2. **Largura.** Recomendo **432 px úteis** em vez de 394, por causa da Área de transferência e para não mudar de largura entre painéis.
3. **Alcance do estilo.** Recomendo aceitar que o vidro chegue também ao KRunner e aos demais painéis do Plasma. É o que garante a consistência nos que ninguém capturou.
4. **Foto em mensagens.** Recomendo cantos suaves sempre, sem círculo.
5. **Linha do tempo restante.** Manter com a cor de destaque, adotar o azul do estudo ou ocultar?

## 9 · Não verificado

- PC, placa de vídeo real, tema claro, texto a 150%, segundo monitor, tela cheia e tela de bloqueio.
- Wi-Fi real, resposta rápida em avisos, teclado dentro do conteúdo próprio e leitor de tela.
- Painéis de Impressoras, Câmera, Teclas de bloqueio, Clique por permanência, Contato e KClock.
- Volume, brilho e microfone com os aparelhos do PC. O brilho e o microfone foram acionados direto na VM.

## Imagens

- `VM/01`: nativo, só a moldura e só o estilo, em Volume e Mídia
- `VM/02`: só o estilo, em oito painéis
- `VM/03`: posição afastada das bordas e altura de 300 px
- `VM/04`: avisos nativos, com estilo e com o esboço
- `VM/05`: indicadores nativos e o esboço
- `VM/06`: painel de mídia próprio na bandeja nativa

Todos os dados são de teste. No Bluetooth, a frase "Nenhum adaptador" aparece sobre a lista porque o adaptador da VM é simulado. As marcas nos cantos vêm do estilo provisório da sonda.
