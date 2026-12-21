# SerraOS · Pure Glass 0.6 r7 — resultado na VM

**Escopo:** prova reversível só na VM. **Nada foi instalado no PC.**
- Pacote: `serraos-prova-06` 0.2.6. O 0.1.4 da r6 era a base.
- Ambiente: Plasma 6.8.4 Wayland, KWin 6.8.4, Qt 6.12.1, 2560×1440 a 100%.
- Desenho de referência: HTML r6, com o branco 2 · Nítido e o grafite 4 · Nítido.

**Rodadas desta etapa:**
- **r7:** cenários completos.
- **r7b:** algarismos simulados com dois-pontos, temperatura negativa, centro físico, canto ativo e custo rotulado.
- **r7c:** borda recalibrada.
- **r7d:** bandeja medida ícone por ícone.

Os motivos das rodadas extras estão na seção 9.

---

## 1. Regra única de leitura (o que mudou)

**Sem exceções por imagem.** Não há tabela por nome, caminho, hash ou região. Os papéis de parede não foram alterados.

**Pixels iguais aos exibidos.** A leitura repete o caminho do próprio Plasma 6.8 (`TransientImage`):
- `QImageReader` com orientação EXIF automática;
- o mesmo tamanho de leitura;
- o mesmo recorte, encaixe e filtro linear;
- a cor de fundo do modo "caber inteira" ou "centralizado".

O cálculo usa só a faixa de cima da tela, em pixels físicos.

**Caixas estáveis.**
- **Hora:** uma célula por caractere do modelo `88:88`, com números tabulares. A altura é a dos algarismos, mais 1 px de cada lado.
- **Tempo:**
  - o símbolo é uma célula com alvo 3:1;
  - cada caractere de `-88°` é uma célula com alvo 4,5:1, numa caixa que já cabe −12°.
- **Bandeja:** cada ícone visível e o traço de "mostrar área de trabalho", todos com alvo 3:1.
- **Efeito:** a cor não muda de um minuto para o outro.

**Contraste.** Usa a luminância relativa sRGB linearizada e a razão (L₁+0,05)/(L₂+0,05).
- Aprovação pelo **p5 de cada célula**: uma falha que pega um traço inteiro de um algarismo reprova o grupo.
- O pior pixel de cada célula vai para o registro.

**Ordem dos candidatos (a mesma para qualquer foto):**
1. **Cores habituais**, branco 2 · Nítido ou grafite `#1C1D20`, com o acabamento aprovado. Se as duas passam, fica a de mais folga.
2. **Grafite mais escuro, passo a passo:** `#141518` → `#0E0F11` → `#08090A` → `#000000`. Usa o primeiro que passa e mantém o brilho curto do grafite.
3. **Nenhum tom único passa:** o melhor tom com **borda externa fina e contínua** da cor oposta.
   - Feita com 8 cópias deslocadas 1 px, numa camada só e com uma opacidade só.
   - O texto vai por cima, então o traço não engrossa para dentro e não fecha os vãos do 8.
   - Começa na menor opacidade que atinge o alvo. A espessura fica em 1 px.

**Evento e cache.**
- O cálculo só roda quando muda a imagem, o encaixe, a cor de fundo, o tema, a tela, o tamanho do texto ou a largura do grupo.
- A imagem só é relida quando muda **o que o Plasma mostra**.
- Não há captura de tela, laço contínuo nem serviço novo.

**Registro.** Cada decisão vai para o diário (`serraos-prova-06 registro`) com a tinta, a cor, o acabamento, a borda e o p5/pior de cada célula.

## 2. Tabela por cenário (escolha dos três grupos)

Valores **nominais**, cor × foto: o menor p5 entre as células do grupo. A **leitura composta** (o que a captura mostra, incluindo a borda) está na seção 3.

| Cenário | Tempo | Hora | Bandeja | Tema claro × escuro |
|---|---|---|---|---|
| `claro.png` (#FAFAFA) | grafite · 16,15 | grafite · 16,15 | grafite · 16,15 | igual ✅ |
| `escuro.png` (#141414) | branco Nítido · 18,42 | branco · 18,42 | branco · 18,42 | igual ✅ |
| `invertido.png` | branco · 18,42 | grafite · 16,15 | branco · 18,42 | igual ✅ |
| `cinza.png` (#777777) | **preto puro · 4,69** (sem reforço) | **preto puro · 4,69** | branco · 4,48 (alvo de símbolo 3:1) | igual ✅ |
| `metade.png` (corta em x=1280) | branco · 18,42 | **preto + borda branca 65%** (nominal 4,69 no lado escuro) | grafite · 16,15 | igual ✅ |
| `faixas.png` (listras de 4 px) | preto + borda 65% | preto + borda 65% | preto + borda 50% (3,34) | igual ✅ |
| Litoral (regressão) | branco · 16,97 | **preto + borda 50%** (6,50) | grafite · 6,08 | igual ✅ |
| Ipê (regressão) | grafite · 4,83 | **grafite `#141518` · 4,84** (a r6 tinha 4,47 com `#1C1D20`) | grafite · 5,62 | igual ✅ |
| Cafezal (controle) | grafite · 14,67 | grafite · 14,96 | grafite · 14,86 | igual ✅ |
| Serra·noite (controle) | branco · 7,29 | branco · 7,02 | branco · 5,79 | igual ✅ |
| Foto externa 1 (montanha, 3:2) | branco · 6,13 | branco · 15,46 | branco · 14,94 | — |
| Mesma foto com outro nome | idêntico à foto 1 | idêntico | idêntico | — |
| Mesma foto, 1600 px de largura | branco · 6,13 | branco · 15,64 | branco | — |
| Mesma foto, outro recorte | branco · 12,42 | branco · 15,07 | branco · 14,49 | — |
| Mesma foto deitada + EXIF 6 | tela idêntica à original (diferença média 0,7/255) e mesmas escolhas | | | — |
| Foto externa 2 (panorama 2,1:1) | grafite · 8,70 | grafite · 10,43 | grafite · 12,82 | — |
| Hora 11:11 e 20:08 em metade / faixas / Litoral | — | as mesmas escolhas da hora real, com todas as células aprovadas | — | — |
| Temperatura −12° (claro / escuro / metade) | grafite / branco / branco, com "-12°" inteiro na caixa | — | — | — |
| Bandeja longa (17 células) em metade / Litoral / faixas | — | igual à curta | grafite / grafite 5,72 / preto + borda 50% | — |

**Sem falha nominal em nenhum cenário.** As fotos externas são do Wikimedia Commons, CC0 (Unsplash anterior a 2017):
- *Cloud on a mountaintop*;
- *Countryside mountain*.

Elas foram baixadas no executor do teste e não entraram no repositório nem na coleção.

## 3. Resultado composto (a borda desenhada, medida na captura)

O cálculo usa o arquivo original e não enxerga a borda desenhada. Por isso a borda foi medida direto nas capturas dos padrões de fundo conhecido, comparando a captura com o próprio PNG:

| Medida | r7 (borda 50% nominal) | **r7c (calibrada, 65%)** |
|---|---|---|
| Cor efetiva da borda, lado escuro de `metade` | rgb(93,97,94), ~32% de branco | rgb(110–118), ~40% de branco |
| Contraste preto × borda (mediana) | 3,9–4,1 ❌ | **5,1–5,7 ✅** |
| p5 dos pixels de borda | 1,4–1,5 | 1,35–1,55 |
| Espessura | 1º pixel com borda em 72–85% das posições, 2º pixel em 72–75% | 1º pixel 75–96%, 2º pixel 70–86% |
| Continuidade junto ao traço da hora | 100% | 100% |
| Bandeja em `faixas` (borda aproximada) | — | continuidade 81%, mediana 5,5 |

**O que isso mostra:**
1. **A primeira versão falhou e foi corrigida.** Na r7, a borda pedida a 50% saía com só ~33% efetivos, porque as cópias deslocadas são suavizadas nas pontas. O contraste real ficava abaixo de 4,5. Medi a cobertura efetiva (~65%), e a conta passou a usar a opacidade efetiva. A r7c confirmou a correção.
2. **O p5 dos pixels de borda continua baixo (~1,5).** São as pontas suavizadas de 1 px nos cantos dos algarismos. Uma borda de 1 px não chega a 4,5:1 em todo pixel. Pela mediana e pela continuidade ela funciona, mas **não é garantia universal**.
3. **Alternativa mais simples, se a direção quiser margem extra:** borda de 1,5 px, ou seja, mais cópias deslocadas em 1,5 px. Não adicionei: fica proposta.

**Recortes pareados** (r7 em cima, r7c embaixo; a 100% e ampliados 4×) para metade, faixas e Litoral, de tempo, hora e bandeja: `VM/recortes/*-antes-r7-depois-r7c.png`.

## 4. Mesmo nome, origem dinâmica, vídeo

**Arquivo regravado com o mesmo nome (`mesmo-nome.jpg`):**
- O **Plasma não relê sozinho** a imagem regravada: a tela continuou idêntica, com diferença 0,0.
- A prova **também não relê**, então a cor segue o que está na tela.
- Ao trocar de papel e voltar, os dois releem. A tela mostrou o conteúdo novo (idêntico ao Litoral), e a escolha mudou junto (hora preta + borda, bandeja grafite).
- Reiniciar a sessão também relê os dois.

**Origem inacessível ou dinâmica** (apresentação de slides, papel animado, outro plugin de papel, ladrilho, arquivo ilegível):
- A prova registra "sem leitura" e usa o comportamento previsível: branco 2 · Nítido.
- A escolha manual continua disponível: `serraos-prova-06 cor branco|grafite`.

**Vídeo:** fica fora do escopo.

## 5. Ajustes da seção 3 do roteiro

### 5.1 Calendário ✅
- **Mudança:** a hora virou um botão do tamanho dela, entre os dois **espaçadores nativos** do painel no modo "ótimo".
- **Destaque de "aberto":** era uma linha de 2235 px; agora fica só sob o botão, em x 1252–1309 (58 px).
- **Calendário:** fica em x 1097–1464, centro **1280,5**, igual com a bandeja curta e a longa. Antes estava 78 px à esquerda.
- **Clique no espaço vazio** (x=800): não abre nada.
- **Foco pelo teclado:** anel visível no tempo e na hora.
- **Centro físico:** os espaçadores arredondam 1 px, e o conteúdo da hora corrige até ±4 px para o centro físico. Medida da tinta: **1280,5** com a bandeja curta e com a longa. A caixa da tinta varia ±1 px conforme os algarismos, porque o "1" é mais estreito.

### 5.2 Texto 10 → 12 → 10 pt ✅

**Causa:** o painel do Plasma lê a fonte uma vez só, quando nasce. A prova agora lê o tamanho do texto no `kdeglobals`, pelo aviso do KConfig, que é o mesmo que a Central de Aparência e as Configurações enviam. Não há consulta periódica nem troca da fonte global.

**Medido:**
- **10 pt:** algarismos com 12 px de altura de tinta e caixa 1263–1299.
- **12 pt na mesma sessão:** 14 px de altura e caixa 1260–1303, sem corte no painel de 40 px.
- **Novo login da VM:** o mesmo resultado de 12 pt.
- **Volta a 10 pt:** caixa igual à inicial.

O tempo e a bandeja acompanham a mudança. A fonte efetiva é Noto Sans Medium 500, a aproximação aceita do 550.

### 5.3 Dock sem desfoque ✅

O KWin 6.8 avisa pelo protocolo Wayland **`ext-background-effect-v1`** (evento `capabilities`). Esse é o primeiro evento confiável e o mesmo que a libplasma usa. A prova passou a ouvi-lo, sem sondagem.

| Teste (claro, nível Alta salvo) | Resultado |
|---|---|
| Iniciar com o efeito desligado | Dock sólida, rgb(245,247,249) ✅ |
| Ligar o efeito com a Dock visível | translúcida no nível salvo **na hora** ✅ |
| Desligar com a Dock visível | sólida **na hora** ✅ (na r6, só na próxima troca de nível) |
| Religar | volta ao nível salvo ✅ |

O nível salvo não mudou em nenhum momento.

### 5.4 Lançador e tarefas

**Lançador:** a causa dos ~32 px é que o `Kirigami.Icon` arredonda o tamanho para os valores padrão, e 44 virava 32. A prova desligou esse arredondamento.

| Tamanho pedido | Desenho visível medido |
|---|---|
| 32 | 32 × 32 |
| 40 | 40 × 40 |
| **44** | **44 × 44** |

- Os vizinhos medem: Dolphin 44 × 40 e Firefox ~44–46.
- A célula e a área de clique continuam com 60 px, e o SVG não mudou.
- **Recomendação: 44**, que agora é o padrão.

**Tarefas:** os blocos retangulares com a linha superior vêm do SVG `widgets/tasks` do tema do Plasma.
- O gerenciador nativo só oferece `taskHoverEffect` e `iconSpacing`, e nenhum dos dois muda o bloco das janelas abertas.
- Deixar o realce mais discreto **sem fork** exige sobrepor só esse SVG num tema do Plasma. Isso é suportado pelo KDE, mas mexe no tema. Não fiz nesta rodada e fica proposto.
- Vão de 9 px e passo de 70–72 px mantidos, como pedido.

**Itens da Dock (8 apps abertos pelo teste):**
- 1 lançador;
- 6 favoritos, dos quais 3 com janela;
- 6 apps não fixados com janela.
- Total: 13 itens visíveis.

### 5.5 Medição curta

| Item | Resultado |
|---|---|
| Super | abre a Central ✅ |
| Clique fora | fecha ✅ |
| Canto ativo | ⚠️ **não demonstrável na VM.** Com o tablet USB virtual (posição absoluta), o ponteiro chega ao canto mas não "empurra" a borda, que é o que o KWin espera. Testei a chegada direta e a gradual. A prova não mexe no `kwinrc`: o diagnóstico mostra o canto no padrão antes e depois. **Conferir no PC.** |
| Reversão | `serraos-prova-06 desativar` volta ao Pure Glass 0.5.12 nas 4 rodadas ✅ |

**Custo nas mesmas condições.** Antes de cada medida: Plasma reiniciado, 60 s de estabilização, Serra·noite no tema escuro e nenhum app aberto. Duas repetições:

| | Pure Glass 0.5.12 | Prova 0.2.x |
|---|---|---|
| PSS do plasmashell em repouso | 374–380 MB | 445–464 MB (**+65 a +85 MB**) |
| Processador em repouso (60 s) | 40 ms | 60–70 ms (+20 a +30 ms por minuto) |
| Linhas de execução | 25 | 27 (+2: busca do tempo e aviso de rede) |
| Troca de papel de parede (20 s, troca no 3º s) | 2760–2870 ms | 3110–3170 ms (**+~300 ms**: a leitura da faixa para o contraste) |

- O repouso e a troca de imagem foram medidos separadamente.
- A memória extra é real nas mesmas condições: a r6 tinha comparado estados diferentes.
- Prováveis fontes: as camadas de efeito (sombras e bordas da bandeja), o plugin de tempo e o módulo de rede. Vale investigar antes do teste no PC.
- A VM **não comprova** desempenho em jogos.

## 6. Limitações por componente

| Componente | Limitação |
|---|---|
| Borda | 1 px: mediana acima de 4,5 depois da calibração, mas com pontas suavizadas abaixo (p5 ~1,5). Não é garantia universal (G18 orienta, não certifica). |
| Borda da bandeja | Aproximada com o desenho dos ícones achatado e deslocado. Continuidade de 81% em `faixas`. |
| Bandeja | Ícones coloridos de terceiros entram na medida, mas não mudam de cor, como pedido. Tamanho de 22 px e espaçamento em passos de 4 px, como na r6. |
| Hora | Caixa da tinta varia ±1 px conforme os algarismos; o centro do botão é estável. |
| Tarefas | Realce dos blocos só muda pelo tema do Plasma (seção 5.4). |
| Canto ativo | Não testável com o tablet virtual. |
| Memória | +65 a +85 MB no plasmashell. |
| Papel em ladrilho, animado ou apresentação | Sem leitura: branco Nítido ou a cor manual. |
| Arquivo regravado com o mesmo nome | Segue o Plasma: só relê quando a configuração muda ou a sessão reinicia. |

## 7. Depende do PC
- Canto ativo de verdade.
- Jogo real em tela cheia.
- RX 7600 a 165 Hz.
- Bandeja pessoal do Fernando.
- Custo de memória e processador no hardware real.

## 8. Reversão
`serraos-prova-06 desativar` restaura o `plasma-org.kde.plasma.desktop-appletsrc`, o `plasmashellrc` e as preferências guardados antes do `ativar`. Isso foi confirmado nas capturas `*-restaurado.png` das quatro rodadas.

## 9. Transparência sobre esta rodada

1. **A primeira execução da r7 não carregou o pacote.** Faltou compilar o código C do protocolo Wayland (símbolo `ext_background_effect_manager_v1_interface`). Corrigido no 0.2.3 e conferido no pacote antes de repetir.
2. **A r7 completa mediu a bandeja só pelo traço de "mostrar área de trabalho".** Um filtro (`isMask`) excluía os ícones. Corrigido no 0.2.6 e remedido na r7d: 7 células com a bandeja curta e 17 com a longa. **As escolhas de cor da bandeja não mudaram** em nenhum cenário.
3. **Na r7, os dois-pontos da hora simulada saíram como "Ç"** (teclado ABNT da VM), **e o −12° não foi aplicado** (o número negativo virou opção do comando). Os dois foram refeitos na r7b, com 11:11, 20:08 e −12°.

## 10. Evidências (zip)
- `VM/capturas/`: 118 capturas em 2560×1440 das rodadas r7, r7b, r7c e r7d.
- `VM/recortes/`: recortes pareados a 100% e 4× (metade, faixas, Litoral, antes e depois da calibração), cinza, Ipê, invertido, −12°, fotos, calendário, lançador 32/40/44, Dock sem desfoque e tarefas.
- `PC/`: vazia nesta rodada.

## 11. Pendência herdada resolvida
- **Troca natural do tema ao anoitecer (PC, 21/12):** o tema mudou sozinho para o escuro e a transparência da Central continuou no nível escolhido. Confirmado pelo Fernando.
