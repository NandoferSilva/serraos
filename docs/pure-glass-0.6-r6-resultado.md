# SerraOS · Pure Glass 0.6 r6 — resultado da prova de viabilidade (VM)

**Escopo:** prova só na VM. Ela é reversível e **não foi aplicada no PC**. Base: Pure Glass 0.5.12 + Central de Aparência 0.2.1. Plasma 6.8.4 (Wayland), KWin 6.8.4, Qt 6.12.1, Kirigami 6.33.
**Pacote da prova:** `serraos-prova-06` 0.1.4. Liga com `serraos-prova-06 ativar` e volta com `serraos-prova-06 desativar`.
**VM:** 2560×1440 a 100 %. As capturas estão na resolução original, e os recortes de tempo, hora, bandeja e Dock não têm escala.

---

## 1. Estado inicial registrado (antes da prova)

| Item | Valor |
|---|---|
| Topo (painel 27) | `org.serraos.central` · espaçador · `digitalclock` · espaçador · `systemtray` |
| Dock (painel 48) | `icontasks` com os favoritos Dolphin, Firefox, Konsole, Haruna, Elisa, Configurações |
| Super | `Meta` / `Alt+F1` abrem o lançador (Central de Aplicativos) |
| Canto quente | padrão do KWin, sem mudanças |
| Fonte do sistema | Inter 10 |
| Tempo (Pure Glass) | serraos_openmeteo · São Paulo, SP · °C |

`ativar` guarda `plasma-org.kde.plasma.desktop-appletsrc`, `plasmashellrc` e as preferências da prova em `~/.local/share/serraos-prova-06/copia`. `desativar` devolve exatamente esse layout: a captura `r6-restaurado` mostra o topo e a Dock do 0.5.12 de volta.

## 2. Como foi feito (sem mexer em arquivos do KDE)

- **Topo livre:** o painel continua nativo. Só o **fundo** dele sai: o contêiner fica com `backgroundHints = NoBackground`, o que tira a imagem de fundo, o desfoque, o contraste e a sombra do painel. Áreas de clique, canto quente e a "faixa de exclusão" das janelas ficam iguais.
- **Janela maximizada:** quando uma janela encosta no painel, o Plasma avisa (`ContainmentPrefersOpaqueBackground`). Nesse caso o topo volta a ter o fundo opaco do tema e o texto usa a cor do tema. Não redesenhei a decoração das janelas.
- **Três miniaplicativos novos** (pacote próprio):
  - `org.serraos.topo.clima`: reaproveita o provedor e o local que já estavam configurados (`serraos_openmeteo`), e a busca é feita direto pela biblioteca de tempo do Plasma. Não há segunda consulta nem serviço extra.
  - `org.serraos.topo.relogio`: hora em uma linha, centrada **na tela** e não no espaço que sobra.
  - `org.serraos.topo.mostrar`: barra de "mostrar área de trabalho" no canto direito, usando o recurso do KWin `showDesktop`.
- **Lançador:** `org.serraos.lancador`, com o ícone `SerraOS-Aplicativos.svg` e o nome acessível "Central de Aplicativos". Fica no 1º lugar da Dock e abre a mesma Central do Super, sem criar um segundo lançador.
- **Cor do topo:** é calculada a partir do **arquivo** do papel de parede e da geometria da tela. Não há captura de tela, laço contínuo nem serviço permanente. O recálculo só acontece quando muda o papel de parede, o tema, a tela ou a largura da bandeja.

## 3. Medido

### 3.1 Posição e tamanhos (2560×1440, 100 %)

| Item | Pedido | Medido na VM | Situação |
|---|---|---|---|
| Faixa do topo | 40 px, centros em y=20 | painel de 40 px; texto da hora entre y 14–25 | ✅ |
| Centro da hora, bandeja curta | x=1280 ±1 | 1281 (caixa da tinta 1262–1299) | ✅ no limite |
| Centro da hora, bandeja longa | x=1280 ±1 | 1281 | ✅ não se mexe |
| Símbolo do tempo | ~23 px | 21×19 px de tinta (caixa de 23 px) | ✅ |
| Espaço símbolo → "32°" | 6 px | 8 px | ⚠️ +2 px |
| Símbolos da bandeja | ~18 px | 16 px de tinta, em ícones de 22 px do Plasma | ⚠️ ver limitações |
| Espaço entre símbolos da bandeja | ~15 px | 14–19 px (passo de ~34 px) | ⚠️ aproximado |
| "Mostrar área de trabalho" | no canto direito | barra de 2×17 px em x 2538; acesa ao passar o mouse | ✅ |
| Dock: altura visível | 64 px | 62 px de preenchimento + 1 px de borda de cada lado | ✅ |
| Dock: raio | 20 | curva medida compatível com 16–20 px | ✅ aprox. |
| Dock: folga inferior | 12 px | 9 px | ⚠️ ver limitações |
| Dock: centralizada e do tamanho do conteúdo | — | x 1027–1534, centro 1281 | ✅ |
| Ícones da Dock | 44 px em passo de 60 | 44 px; passo de 70 (lançador→Dolphin) e ~72 (entre tarefas) | ⚠️ ver limitações |

### 3.2 Contraste por região, independente do tema

Regras da medida:
- Faixa de 20 px centrada em cada região.
- O fundo é reconstruído do arquivo do papel de parede.
- O contraste da cor da tinta é comparado com o p5 e com o pior pixel sob a tinta.
- Alvos: 4,5:1 para o texto; o tempo também conta como texto, por causa do "32°". A bandeja tem só símbolos, com alvo 3:1.

| Papel · tema | Tempo | Hora | Bandeja | Centro da hora |
|---|---|---|---|---|
| Serra·noite · escuro | branco · p5 7,26 ✅ | branco · p5 7,03 ✅ | branco · p5 5,98 ✅ | 1281 |
| Serra·noite · **claro** | branco · p5 7,26 ✅ | branco · p5 7,03 ✅ | branco · p5 5,98 ✅ | 1281 |
| Cafezal · claro | grafite · p5 14,85 ✅ | grafite · p5 14,99 ✅ | grafite · p5 15,09 ✅ | 1281 |
| Cafezal · **escuro** | grafite · p5 14,85 ✅ | grafite · p5 14,99 ✅ | grafite · p5 15,09 ✅ | 1281 |
| Litoral · claro e escuro | branco · p5 16,94 ✅ | grafite · p5 **2,52** · pior 1,72 ❌ | grafite · p5 6,40 ✅ | 1281,5 |
| Litoral · bandeja longa | branco ✅ | grafite · p5 2,64 ❌ | grafite · p5 5,94 ✅ | 1281 |
| Serra·dia · claro | grafite · p5 4,80 ✅ | grafite · p5 5,05 ✅ | grafite · p5 6,88 ✅ | 1281 |
| Ipê · claro | grafite · p5 4,86 ✅ | grafite · p5 **4,47** ❌ (por 0,03) | grafite · p5 5,72 ✅ | 1281 |
| Pico · claro | grafite · p5 6,37 ✅ | grafite · p5 8,51 ✅ | grafite · p5 7,72 ✅ | 1281 |
| Neve · claro | grafite · p5 4,52 ✅ | branco · p5 5,04 ✅ | branco · p5 4,38 ✅ | 1281 |

**O que isso mostra:**
- A cor do topo **não depende do tema**. Serra·noite fica branca no claro e no escuro, e Cafezal fica grafite nos dois.
- Cada região escolhe a sua tinta. Na Neve, o tempo fica em grafite e a hora e a bandeja em branco.
- **Falhas registradas, sem faixa adicionada:**
  - Litoral (hora): o "1" encosta na folhagem escura e o resto da hora fica sobre o céu claro. Nenhuma das duas tintas passa. A guarda "borda" (contorno fino) entra, mas não chega a 4,5:1.
  - Ipê (hora): 4,47, falha por pouco.

### 3.3 Comportamento

| Teste | Resultado |
|---|---|
| Clique no tempo | abre o detalhe: "Tempo · São Paulo", 32 °C, condição, máx./mín., hora da atualização, crédito do Open-Meteo e "Mudar local…" ✅ |
| Tempo sem rede (Plasma reiniciado offline) | símbolo "sem dados" + "—" ✅; volta sozinho quando a rede volta ✅ |
| Hora: passar o mouse | dica com a data por extenso ("Segunda-feira, 21 de dezembro de 2026") ✅ |
| Hora: clique | calendário do Plasma ✅ |
| Lançador (1º da Dock): clique | abre a Central de Aplicativos ✅ |
| Clique fora | fecha ✅ |
| Super | abre a Central ✅; continua funcionando depois do teste de tela cheia ✅ |
| Super + digitar "konsole" + Enter | abre o Konsole ✅ |
| Mostrar área de trabalho | 1º clique esconde as janelas ✅; 2º devolve ✅; o Dolphin que já estava minimizado **continua minimizado** ✅ |
| Janela normal / maximizada / restaurada | maximizada: o topo ganha o fundo opaco do tema e o texto usa a cor do tema ✅; restaurada: volta ao topo livre ✅ |
| Dock com 6 e com 14 tarefas | cresce do centro e continua centralizada ✅ |
| Tela cheia (janela de teste) | 3 cliques no topo (x 1280, 30 e 2547) **chegaram na janela**; nenhum painel por cima ✅ |
| Foco pelo teclado | anel de 2 px no tempo e na hora ✅; na bandeja fica o realce nativo do Plasma, bem discreto ⚠️ |
| Esc | fecha o detalhe do tempo, o calendário e a Central ✅ |

### 3.4 Vidro da Dock (experimental)

| Tema | Nível | Visual |
|---|---|---|
| Claro sobre Cafezal | off (0 %) | branco opaco, raio 20 ✅ |
| | low 24 % · medium 36 % · high 42 % | cada nível deixa passar mais folhagem; a diferença entre eles é visível ✅ |
| Escuro sobre Serra·noite | off · high (0 % · 32 %) | diferença pequena: o fundo da foto também é escuro |
| Desfoque do KWin desligado (escuro, high) | — | logo depois de desligar, a Dock **continua translúcida** ⚠️ (limitação abaixo). Na próxima troca de nível ela fica opaca ✅ (cor idêntica ao off). Ao religar o desfoque, volta a translúcida ✅ |

A Central continua com os níveis dela (claro 0/24/38/44, escuro 0/24/32/40). O topo não tem preenchimento em nenhum nível.

### 3.5 Branco: "1 · Anterior" × "2 · Nítido"

Os dois estão no recorte ampliado 4× (`recortes/comparacao-branco-2-em-cima-1-embaixo-4x.png`). O 2 tem a borda da letra mais definida; o 1 tem a sombra mais espalhada. A diferença é pequena a 100 %. Os números de contraste são iguais, porque a cor da tinta é a mesma e só a sombra muda.
**Confirmado pelo Fernando: o "2 · Nítido" é a referência** ("a diferença realmente é bem pequena, mas prefiro o 2 Nítido"). O 1 fica só como comparação.

## 4. Visual (impressões, não medidas)

- Topo realmente "livre": a foto continua até a borda nos 7 papéis de parede, sem faixa, cápsula ou linha.
- O grafite com o brilho branco leve fica nítido no Cafezal, no Pico e na Serra·dia. O branco com sombra dupla fica limpo na Serra·noite.
- No Litoral, a hora fica legível a olho, mas o contorno aparece um pouco, e a medida confirma que ela não passa.
- A Dock com o lançador no começo ficou equilibrada. O ícone novo combina com os do Breeze em 44 px.

## 5. Limitações por componente

| Componente | Limitação | Por quê |
|---|---|---|
| **Fonte** | Peso 550 aproximado por **Noto Sans Medium (500)** | O Noto Sans instalado é estático (Thin/Light/Regular/Medium/Bold/Black), sem SemiBold e sem a versão variável. Pedido "550", o `fc-match` devolve **Black**, por isso a prova fixa Medium. Não mexi na fonte do sistema (Inter). |
| **Bandeja: tamanho** | Ícones de 22 px (tinta de 16 px), não ~18 px | O tamanho vem do próprio miniaplicativo da bandeja do Plasma (`smallMedium`). Mudar exigiria um tema de ícones ou um fork da bandeja. |
| **Bandeja: espaçamento** | 14–19 px, não 15 px exatos | O Plasma só deixa o espaço em passos de 4 px (`iconSpacing`). Usei o valor 3, o mais próximo. |
| **Bandeja: cor** | Só os ícones **simbólicos** mudam de cor | A cor do tema (Kirigami) não passa para os filhos. A prova pinta cada ícone simbólico um por um, e os coloridos (ex.: a nuvem do app de sincronia, o X vermelho do som mudo) ficam como são, de propósito. |
| **Bandeja: foco** | O anel de foco da bandeja é o nativo, discreto | Ele é desenhado dentro do miniaplicativo do Plasma. |
| **Tempo / hora** | O "1" da hora no Litoral e a hora no Ipê ficam abaixo de 4,5:1 | A foto muda de claro para escuro bem debaixo do texto. A regra não adiciona faixa: só entra o contorno "borda". |
| **Dock: folga** | 9 px em vez de 12 | A distância do painel flutuante vem do tema do Plasma e não é configurável por painel. |
| **Dock: passo dos ícones** | ~70–72 px em vez de 60 | O gerenciador de tarefas nativo define a largura da célula pela espessura do painel. O lançador usa a célula de 60 px. |
| **Dock: desfoque** | Se o efeito de desfoque for desligado com a Dock aberta, ela só percebe na próxima troca de nível ou de tema | O KWin não emite aviso quando o efeito é descarregado. Ao ligar ou mudar o nível, a Dock confere na hora. |
| **Texto maior (12 pt)** | **Não acompanhou na VM**: o topo continuou do tamanho de 10 pt | O painel do Plasma lê o tamanho da fonte uma vez, quando nasce. A prova passou a ler também o tamanho da fonte do aplicativo, mas na VM nem isso mudou sem reiniciar o Plasma. **Não verifiquei depois de reiniciar o Plasma.** |
| **Ícone do tempo** | O desenho segue a condição do Open-Meteo e muda junto com ela | Na VM, a condição passou de "parcialmente nublado" para nublado e depois para trovoada durante o teste. |

## 6. Depende do PC (não dá para garantir pela VM)

- **Desfoque real:** a VM usa vídeo virtual. O desfoque e o custo dele na RX 7600 só aparecem no PC.
- **165 Hz:** fluidez ao passar o mouse e ao abrir os detalhes.
- **Tempo:** se o local do PC é o mesmo (São Paulo) e se a unidade continua em °C.
- **Itens da bandeja do PC:** a bandeja do PC tem outros apps; os ícones coloridos de terceiros vão ficar sem mudar de cor.
- **Texto 12 pt:** ver no PC, com o Plasma reiniciado.
- **Jogos em tela cheia:** a prova da VM usou uma janela de teste. Confirmar com um jogo de verdade e o MangoHud (sem mudar kernel, modo de jogo, escalonador ou MangoHud).

## 7. Custo parado e dependências

| Medida (`serraos-prova-06 estado 30`) | Pure Glass 0.5.12 (logo após o login) | Prova 0.6 (Plasma reiniciado pelo `ativar`) |
|---|---|---|
| Memória própria do plasmashell (PSS) | 527–559 MB | 401 MB |
| Processador em 30 s parado | 10–30 ms | 70–90 ms (≈ 0,3 % de um núcleo) |
| Linhas de execução | 25 | 27 (+2) |

- A memória não é comparável: a medida da prova vem logo depois de reiniciar o Plasma.
- O processador fica na mesma ordem de grandeza. Não há laço; o tempo atualiza a cada 15 min.

**Dependências novas:** nenhum serviço. O pacote depende só de pacotes do Arch que já vêm com o Plasma (`kdeplasma-addons`, `plasma-workspace`, `plasma-desktop`, `qt6-declarative`, `kirigami`, `kconfig`, `kcoreaddons`, `kwindowsystem`, `kunitconversion`), além de `noto-fonts` e `python`. O `python` é usado só no `ativar`, para ler e escrever as configurações. Usa também `serraos-pure-glass` e `serraos-clima`, que o PC já tem.

## 8. Pendências

1. **Texto 12 pt:** decidir se vale testar com o Plasma reiniciado ou aceitar a limitação.
2. **Litoral e Ipê:** a regra atual registra a falha e não adiciona faixa. A direção criativa decide se aceita, se muda a posição ou o peso, ou se o contorno pode ser mais forte.
3. **Herdadas da r5:**
   - troca natural do tema ao anoitecer mantendo o nível: o Fernando verifica hoje à noite;
   - a Central de Aparência guardar o tamanho da janela, que fica para a próxima etapa, como combinado.

**Resolvidas com o Fernando nesta rodada:**
- Branco: fica o "2 · Nítido".
- r5: "ger" + Enter abre o primeiro resultado no PC ✅.

## 9. Evidências (zip)

- `VM/capturas/`: 51 capturas em 2560×1440, resolução original.
- `VM/recortes/`: recortes sem escala do tempo, da hora e da bandeja (15 situações), da Dock (11 situações) e a comparação do branco 1 × 2 ampliada 4×.
- `PC/`: vazia nesta rodada, porque a prova não foi aplicada no PC.
