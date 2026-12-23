# SerraOS · Pure Glass 0.6 r10 — resultado na VM

**Data:** 23/12/2026. **Só VM: nada foi instalado nem alterado no PC do Fernando.**

**Resumo:** a opção 2 funciona no Plasma. O vidro novo da Dock, os símbolos do topo, a nuvem do OneDrive, os indicadores que acompanham a troca de tema e as miniaturas nativas passaram na VM. A volta à base também. **Recomendo avançar.** Há quatro decisões para você na seção 7.

**Versões:** prova `serraos-prova-06 0.4.4`, painel do OneDrive `0.1.5`, base Pure Glass 0.5.12-1, Central de Aparência 0.2.1-1, Plasma 6.8.4, Qt 6.12.1, 2560×1440 a 100%.

## 1. O que a Dock compõe

**Resposta curta:** no PC, o vidro da Dock funciona. Ela parecia lisa porque o desfoque é largo, a mata atrás é quase toda escura e a cor de base também era escura. Não achei fundo duplo nem versão sólida selecionada por engano.

**Quem desenha cada superfície:**

| | Dock | Central |
|---|---|---|
| Fundo | Miniaplicativo do lançador; o painel nativo fica sem fundo. `panel-background` não é usado | A própria janela |
| Camadas de base | Uma | Uma, sobre a sombra do cartão |
| Desfoque | KWin, só na área arredondada de 512×64 | KWin, só no cartão |
| Nível salvo | O mesmo (`Transparencia`) | O mesmo |

**No PC (capturas da r9):** comparei a linha y=1374 com o papel de parede atrás dela.

| | Correlação com o papel | Leitura |
|---|---:|---|
| PC, Dock da r9 | 0,04 | Desfocado: nenhum detalhe da mata passa |
| VM, antes da correção abaixo | 0,63 | Transparência simples, sem desfoque |
| VM, 0.4.4 | 0,05 | Desfocado, igual ao PC |

**Defeito encontrado e corrigido.** O painel do Plasma apaga o pedido de desfoque de quem usa "sem fundo" a cada troca de tema, de geometria ou de máscara. Na VM, a Dock ficava sem desfoque e continuava translúcida. A prova agora refaz o pedido depois do painel. As capturas da r9 no PC mostram o desfoque funcionando; não sei se ele chegou a sumir em algum outro momento.

**Padrão de listras, nível Médio (luminosidade de 0 a 255):**

| | Mín. a máx. | Maior salto entre pixels vizinhos |
|---|---:|---:|
| Dock escura, r10 | 93 a 101 | 2 |
| Central escura | 58 a 62 | 1 |
| Dock clara, r10 | 216 a 224 | 2 |
| Central clara | 191 a 195 | 2 |

As linhas de 8 px somem nas duas. As faixas de 65–70 px também quase se misturam, porque o desfoque do KWin é mais largo que elas. Por isso não aumentei o desfoque.

**Transmissão real, medida com fundos lisos preto e branco:**

| | Nominal | Medida |
|---|---:|---:|
| Dock escura r9 / r10 | 28% / 32% | 28% / 31–32% |
| Dock clara r9 / r10 | 36% / 38% | 36% / 37% |
| Central escura | 32% | **25%** |
| Central clara | 38% | **30%** |

A Central deixa passar menos que o nominal porque a sombra do cartão também fica por baixo do vidro. É a aparência que o Fernando aprovou, então **não mexi nela**.

**Sem desfoque:** com o efeito desligado no KWin, a Dock e a Central ficam sólidas. O nível salvo continua Médio e volta ao religar.

## 2. Material novo da Dock

- **Base:** #26333F no escuro e #F0F4F7 no claro, com os seus níveis (0/24/32/40% e 0/24/38/44%).
- **Luz:** fio interno de 1 px no alto, que afina nos cantos, e gradiente branco que some a 67% da altura.
- **Borda e sombra:** borda de 1 px e sombra curta só do lado de fora, para não escurecer o vidro.
- **Geometria:** 64 px de altura, raio 20, mesma largura, mesmo vão e mesma área de clique.
- **Limite:** sua sombra longa (12 px / 28 px) não cabe na janela da Dock, que tem 8 px de folga em volta. Ficou só a curta.
- **Topo:** sem mudança de fundo. Com uma janela maximizada, o topo e a Dock ficam sólidos, como antes.

Para comparar na VM: `serraos-prova-06 acabamento-dock 1` (r9) ou `2` (r10).

## 3. Símbolos do topo

O ícone nativo continua por baixo, com o clique, a dica e as atualizações dele. O desenho novo só aparece quando existe um para aquele estado.

| Símbolo | Situação |
|---|---|
| Brilho, rede por cabo, volume, seta (aberta e fechada) | Conferidos na VM |
| Área de transferência, Bluetooth | Ligados pelo nome do ícone, **não vistos**: a VM não os mostrou na bandeja |
| Mudo, volume acima de 100%, Wi-Fi, rede desconectada, Bluetooth desligado, luz noturna | Continuam nativos |
| Pessoa e sino de notificações | Continuam nativos |
| Aplicativos de terceiros | Intactos |

- **Cor:** segue a região do papel, também com fundo claro no tema escuro e o inverso.
- **Mostrar área de trabalho:** o traço ganhou a borda de 1 px quando o fundo é difícil.
- **Dois desenhos meus, derivados dos seus:** volume com uma onda só (baixo e médio) e Bluetooth com dois pontos (aparelho conectado). Precisam da sua aprovação.
- **Diferença visível:** pessoa, sino e mudo ficaram mais finos que os símbolos novos.

### Nuvem do OneDrive

| Estado do cliente | Nuvem | Dica |
|---|---|---|
| Sincronização completa, sem erro depois | Marca de verificação | Tudo em dia |
| Sincronizando | Setas | Sincronizando… |
| Serviço parado | Barras | Pausado |
| Sem conexão | Riscada | Sem conexão |
| Erro | Exclamação | Precisa de atenção |
| Preparando, aguardando login ou sem conta | Vazia | Conforme o caso |

- **Como foi testado:** as cinco primeiras e "preparando" foram conferidas com mensagens simuladas, lidas pela lógica real do cliente. Nenhuma conta ou arquivo pessoal foi usado. "Aguardando login" e "sem conta" não foram fotografados.
- **Cor:** o cliente publica só o nome do ícone; quem aplica a cor da região é a bandeja. O papel não é analisado duas vezes.
- **Limite já existente:** para o cliente, qualquer parada do serviço é "Pausado", inclusive uma falha. Não mudei essa lógica.
- **Fora da prova:** o cliente continua com os ícones de antes. Ao desativar, eles voltaram.

## 4. Indicadores e troca de tema

**Resolvido.** Cada tema tem o seu estilo, e o próprio KDE aplica o certo. Enquanto os indicadores estão ligados, cópias dos temas SerraOS Claro e Escuro na pasta do usuário apontam para eles. Não há vigia nem reaplicação periódica.

| Teste | Resultado |
|---|---|
| Escuro → claro → escuro pela Central de Aparência | Indicadores mantidos |
| Troca automática pelo horário do KDE (simulado) | Mantidos |
| Novo login | Mantidos |
| Desativar em um tema diferente do inicial | Voltou ao estilo certo daquele tema |

**Contraste sobre o vidro novo, com a Mantiqueira à noite (mediana):**

| | Repouso | Com ponteiro |
|---|---:|---:|
| Escuro, traço / "+" (#82BAFF) | 7,5 / 7,4 | 5,5 / 5,4 |
| Claro, traço / "+" (#343E16) | 4,2 / 4,3 | 3,6 / 3,7 |

- **Mudei a cor do claro.** Numa rodada anterior, ainda sem o desfoque corrigido, #414C1B deu 2,7∶1 com o ponteiro. Usei #343E16, o mesmo oliva um pouco mais escuro.
- **Insígnia:** o tema controla o disco e o "+". No escuro, o "+" ficou #112337; no claro, branco.
- **Grupo ativo:** o traço aparece atrás do "+", como duas pontas. Está em `4-indicadores.png`.

**Teclado:** o foco passou pelas 7 posições, do lançador às Configurações. Enter acionou o item certo nas três testadas: Dolphin (abriu o seletor), Konsole e Haruna. A linha nativa no alto se confundia com o fio de luz, então acrescentei um anel de 2 px em volta do item. Ele só aparece com o foco do teclado.

## 5. Janelas agrupadas

O seletor é o nativo do Plasma, com duas janelas do Dolphin, uma delas minimizada.

- Ao passar o ponteiro, as duas miniaturas aparecem com título e botão de fechar, inclusive a da minimizada.
- O caminho até a segunda miniatura não fecha o seletor. O clique abriu a janela certa.
- **Clique no grupo abre o seletor na hora.** É uma opção nativa que a prova liga; antes, o clique alternava entre as janelas.
- Com uma janela só, o clique vai direto nela.
- As outras janelas não são escondidas.

**Limites:**
- A espera antes de aparecer é uma configuração geral do KDE. Não apareceu em 0,3 s e já estava lá na foto de 0,7 s. Chegar aos seus 300 ms mudaria todas as dicas do sistema.
- Aberto pelo teclado, o seletor não fechou com Esc.
- O visual é o do KDE, sem o vidro da r10.

## 6. Volta à base e limites da VM

- `desativar` devolveu o estilo, os temas do sistema e a nuvem antiga. Painéis, favoritos e papel ficaram **iguais** ao arquivo de antes, e não sobrou nenhum arquivo da prova na pasta do usuário.
- A VM desenha sem placa de vídeo. Custo e fluidez na RX 7600 não foram medidos.
- Não testei escala fracionária, grupo com muitas janelas nem jogo em tela cheia nesta rodada.
- O calendário não foi alterado; fica para a 0.7.

## 7. Decisões para você

1. **Pessoa, sino e mudo:** desenhar no mesmo traço ou manter os nativos? A pessoa está sempre visível na bandeja do Fernando.
2. **Volume com uma onda e Bluetooth conectado:** aprovar meus desenhos ou enviar os seus.
3. **Oliva do tema claro:** confirmar #343E16.
4. **Grupo ativo:** manter o traço atrás do "+" ou mostrar só o "+" em destaque.

## 8. Conteúdo do zip

- `VM/recortes/`: comparações em 100%, numeradas de 1 a 9.
- `VM/`: telas inteiras, incluindo a Central sobre o mesmo padrão de listras.
- Não há pasta `PC`, porque esta rodada foi só na VM.
