# SerraOS · Pure Glass 0.6 r8 — resultado na VM

**Escopo:** só VM. **Nada foi instalado no PC.** Não houve mudança no kernel, no agendador, no modo de jogo, no MangoHud nem na Central de Aplicativos.

**Versões exatas:**
- Base: Pure Glass 0.5.12 (`serraos-pure-glass 0.5.12-1`) e Central de Aparência 0.2.1.
- Prova:
  - `serraos-prova-06 0.3.0`: custo e diagnóstico;
  - `0.3.1`: indicadores, 1ª versão;
  - `0.3.2`: indicadores corrigidos.

  *(Correção de 21/12, na r9.)* O custo foi medido na 0.3.0, e não na 0.2.6 exata que o roteiro pedia. Além do diagnóstico, do estilo das tarefas e da reversão mais segura, a 0.3.0 mudou duas coisas no topo: o aviso de rede só é carregado quando há um local de clima, e o estado "sem leitura" ganhou a borda escura discreta. A regra de cor para fotos legíveis é a mesma da 0.2.6.
- Ambiente: Plasma 6.8.4, KWin 6.8.4, Qt 6.12.1, 2560×1440.

**Rodadas:**
- **r8:** custo, ciclos e variantes.
- **r8b:** Dock com os dois estilos.
- **r8c:** ciclos comparados base × prova.
- **r8d:** indicadores corrigidos.

---

## 1. Custo da prova (seção 2 do roteiro)

### 1.1 Base × prova em sessões equivalentes (3 repetições)

**Condições de cada medida:**
- Plasma reiniciado e 75 s de estabilização; depois, 45 s medidos.
- Serra·noite no tema escuro e nenhum app aberto.
- Bandeja curta com os mesmos 6 ícones e a mesma sequência.

| Rep. | Base PSS / privada | Prova PSS / privada | Δ PSS | Δ privada | CPU em 45 s (base → prova) | Linhas de execução | Clima já carregado? |
|---|---|---|---|---|---|---|---|
| 1 | 375 / 310 MB | 436 / 363 MB | **+61** | +53 | 50 → 80 ms | 25 → 27 | não |
| 2 | 427 / 355 MB | 466 / 393 MB | **+39** | +38 | 40 → 60 ms | 25 → 27 | não |
| 3 | 429 / 364 MB | 475 / 402 MB | **+46** | +38 | 40 → 60 ms | 25 → 27 | sim |

- **Diferença ao iniciar:** +39 a +61 MB de PSS (média ~+49) e +38 a +53 MB de memória privada.
- **Processador:** +20 a +30 ms a cada 45 s, ou seja, ~0,05% de um núcleo.
- **Variação entre repetições:** a própria base passou de 375 para 429 MB entre a 1ª e a 2ª repetição. A 1ª medida é a única logo depois do login. **Isso continua sem explicação.**
- **Clima:** nas repetições 1 e 2, os 120 s não bastaram para o clima terminar de carregar. Por isso o custo do clima carregado só entra na repetição 3.
- **KWin:** não medido; o campo saiu vazio. *(Correção de 21/12, na r9: aqui estava escrito que o `pidof` não encontrou o processo. Isso não foi verificado. O script escondia o erro; a causa provável é o sistema proteger a memória do KWin contra leitura por usuário comum.)*

### 1.2 Ciclos na mesma sessão (r8 e r8c)

A r8c fez a mesma sequência na **base** e na **prova**:
- 20, 40 e 60 aberturas do calendário;
- 20 e 40 ciclos de bandeja longa/curta;
- 30 idas e voltas de papel de parede, voltando ao inicial;
- 120 s de repouso.

| Ponto | Base PSS | Prova PSS |
|---|---|---|
| Início | 376 | 453 |
| Calendário 20 | 428 | 570 |
| Calendário 40 | 439 | 643 |
| Calendário 60 | 530 | 659 |
| Bandeja 20 | 633 | 665 |
| Bandeja 40 | 633 | 666 |
| Papel 30 | 628 | 629 |
| Repouso 120 s | **646** | **667** |

Na r8, só com a prova, as trocas de papel deram:

| Trocas de papel | PSS |
|---|---|
| Início | 509 |
| 1 | 569 |
| 10 | 570 |
| 30 | 574 |

**Leitura:**
- **A memória sobe nos dois, base e prova, e para num patamar de ~630–670 MB.** O calendário e a bandeja fazem a base sair de 376 para 633 MB. A subida é do próprio Plasma, porque a base não tem nada da prova.
- A prova chega ao patamar mais cedo. **No patamar, depois do repouso, a diferença cai para ~+21 MB** (646 × 667).
- **Troca de papel:** depois da 1ª troca (+60 MB na r8, igual à 1ª carga de uma 2ª imagem), não há crescimento: 1, 10 e 30 trocas ficaram em 569, 570 e 574 MB.
- **Sem crescimento continuado** nas operações testadas. A memória fica estável no patamar e às vezes cai um pouco no repouso (r8: 677 → 638 MB).
- **Registro por evento, sem repetição:**
  - 6 linhas por ida e volta de papel (3 grupos × 2 mudanças): 180 linhas em 30 trocas;
  - 4 linhas por ciclo de bandeja, porque as células da bandeja mudam de 7 para 17 e voltam;
  - no calendário, nenhuma linha na r8c e 1 na r8, porque a cor não muda.

  Linha igual à anterior não é gravada.

### 1.3 Um fator por vez (variantes temporárias, mesma cena, 1 medida cada)

| Variante | PSS | Privada | CPU (45 s) | Linhas de execução |
|---|---|---|---|---|
| Prova normal | 464 | 391 | 0–60 ms | 27 |
| Sem efeitos (sem sombras, bordas e camadas) | 460 | 388 | 60 | 27 |
| Sem clima (a fonte nem é carregada) | 465 | 392 | 60 | 26 |
| Sem leitura da imagem | 471 | 396 | 60 | 27 |
| Devolvendo memória depois da leitura (`malloc_trim`) | 449 | 376 | 60 | 27 |
| Indicadores da Dock (estilo novo) | 463 | 391 | 60 | 27 |

- **Nenhum fator isolado explica a diferença.** Todas as variantes ficam a ±15 MB da prova normal, que é a variação entre repetições.
- A leitura devolvendo memória marcou −15 MB. Isso é um **indício**, não causa comprovada.
- O clima custa 1 linha de execução e nenhuma memória mensurável.
- **O que sobra:** ~40–50 MB por carregar os miniaplicativos e o módulo QML da prova (o próprio código, o QML compilado, os componentes do Plasma usados, o desenho com efeitos). Na VM, o desenho é feito pelo processador, e as texturas contam como memória do processo. **No PC, com a RX 7600, parte disso vai para a memória de vídeo.** Vale medir lá.

**Recomendação:** o custo é estável e chega a um patamar, sem vazamento detectado. Dá para seguir para o teste físico controlado: medir o PSS do plasmashell no PC nas mesmas condições e depois um jogo real (FPS, tempos de quadro, piores 1%). Se a diferença se confirmar no PC, o próximo passo seria juntar os três miniaplicativos do topo num só.

## 2. Conferências rápidas (seção 4)

### 2.1 Contraste em três colunas (método)

| Caso | Cor sozinha × foto original | Estimativa com a borda (nominal, opacidade efetiva) | Medida na captura final |
|---|---|---|---|
| `metade`, hora (lado #141414) | preto × foto: **p5 1,14** · pior 1,14 (o 4,69 da r7 era a **estimativa com borda**, não o preto sozinho) | preto + borda branca 65% (≈42% efetiva): p5 4,69 | borda efetiva ~40% branco; preto × borda **mediana 5,1–5,7**, p5 1,35–1,55; continuidade 100% |
| `faixas`, hora / tempo | preto: p5 1,14 | p5 4,69 | mediana 5,2–6,6; p5 1,4–1,5; continuidade 100% |
| `faixas`, bandeja (símbolos 3:1) | preto: p5 1,14 | p5 3,34 | mediana 5,5; continuidade 81% (borda aproximada) |
| Litoral, hora | preto: **p5 4,19** · pior 2,14 | preto + borda 50%: p5 6,50 | não medida: o fundo de foto não tem referência exata na captura |
| `cinza`, hora | preto: **4,69** (sem borda) | — | igual ao valor da coluna 1 (fundo liso) |
| Ipê, hora | `#141518`: 4,84 (sem borda) | — | — |

**Métodos:**
- **Coluna 1:** pixels da imagem original reconstruída sob as células.
- **Coluna 2:** a conta do plugin, com a opacidade efetiva da borda.
- **Coluna 3:** comparação da captura com o PNG do padrão. Mede o anel em volta do traço preto sobre o fundo escuro:
  - **mediana** do contraste;
  - **p5**: as pontas suavizadas de 1 px;
  - **continuidade**: fração do contorno do traço com borda colada.

**Aprovação:** só passa quando a coluna 1 ou a coluna 2 atinge o alvo. A coluna 3 mostra que a borda **funciona na mediana, mas não em todo pixel**. Não marquei nada como aprovado só pela mediana.

**Bandeja:** os ícones coloridos de terceiros (a nuvem do app de sincronia, o X vermelho do som mudo) entram na medida, mas **não recebem a cor** e não são classificados por ela. A escolha da bandeja vale para os ícones simbólicos.

### 2.2 Sem leitura (origem ilegível, dinâmica ou não reconhecida)

Testado na variante "sem leitura" sobre `claro.png`:
- **Branco + borda escura discreta (#020E1C a 65% nominal):** legível sobre o branco.
- **Branco puro:** some quase totalmente sobre o branco. Isso justifica a borda.
- **Escolha manual** (`serraos-prova-06 cor grafite`): grafite, sem borda.
- **Volta ao automático** (`cor auto`): volta ao branco com borda.

Não há análise de vídeo. **Limitação:** o traço de "mostrar área de trabalho" não recebeu a borda nesse estado.

### 2.3 Calendário no pacote final

| Bandeja | Caixa do calendário (x) | Centro |
|---|---|---|
| Curta | 1097–1464 | 1281,0 |
| Longa | 1094–1461 | 1278,0 |

O resíduo de 3 px continua, igual à r7. A arquitetura foi mantida, como o roteiro aceita.

### 2.4 Segurança da reversão

**Conferido:**
- Volta ao Pure Glass 0.5.12: topo, Central, Super.
- Os 6 favoritos da Dock ficam iguais antes e depois.
- Posição dos painéis.
- O estilo do Plasma volta ao anterior (`breeze-dark`).

**Melhorias da 0.3.0:**
- Reativar a prova **não sobrescreve** a cópia anterior: ela vai para `~/.local/share/serraos-prova-06/historico/copia-AAAAMMDD-HHMMSS`.
- O `desativar` **lista o que volta ao estado de antes da prova** antes de restaurar.

**O que se perde ao restaurar a cópia:**
- Qualquer troca de papel de parede feita durante a prova.
- Favoritos adicionados ou removidos na Dock durante a prova.
- Mudanças em miniaplicativos e painéis. Na VM foram 31 a 34 chaves, todas da própria prova: painéis, ordem e tamanhos.

**O que não se perde:**
- A preferência de vidro.
- O tema.
- O tamanho do texto.
- O que fica fora do `plasma-org.kde.plasma.desktop-appletsrc` e do `plasmashellrc`.

## 3. Dock: indicadores × blocos (seção 3)

### 3.1 Como foi feito

Um estilo do Plasma **separado**, `serraos-dock-indicadores`, só com `widgets/tasks.svg`:
- `plasmarc` com `[Settings] FallbackTheme=<estilo em uso>` (`default` no claro, `breeze-dark` no escuro). A herança está na documentação de detalhes de estilo do KDE.
- `metadata.json` com `Version`, para o cache do Plasma.

O arquivo parte do `tasks.svg` do Breeze:
- Mantém sem mudança as bordas norte, leste e oeste, o progresso e as margens (4 px).
- Troca só os estados da borda inferior: `normal`, `focus`, `minimized`, `attention`, as variantes `*-hover` e `launcher-hover`.

**Comandos:**
- `serraos-prova-06 tarefas indicadores` aplica o estilo e guarda o estilo anterior.
- `serraos-prova-06 tarefas blocos` devolve o estilo anterior.

O gerenciador de tarefas é o **nativo**, sem fork e sem tocar no tema do sistema.

### 3.2 Como os estados aparecem

| Estado | Indicador | Como apareceu na VM |
|---|---|---|
| Favorito sem janela e lançador | nenhum | sem indicador permanente ✅ |
| Aberto em segundo plano | ponto de 4 px | ✅ |
| Janela ativa | traço 14×4 | ✅ |
| Minimizado | anel de 6 px | ✅ |
| Pedindo atenção | losango laranja de 6 px | ✅, com o estado nativo |
| Ponteiro | realce suave de cantos arredondados, só na célula | ✅ |
| Teclado | ver abaixo | ⚠️ |
| Várias janelas do mesmo app (Konsole ×2) | a insígnia "+" nativa de grupo, em cima | ✅, mas cobre o ponto |

**Como as formas se encaixam:**
- Cada tarefa tem 70 px.
- Os cantos de baixo têm 35 px e levam meio indicador cada.
- A borda de baixo é uma fatia de 1 px do meio. Se a célula ficar mais larga, o indicador alonga em vez de se partir.

**Correção da 1ª versão (r8b → r8d):** o anel e o contorno do losango eram traços que passavam 0,75 px da borda do canto. O Plasma esticava o canto, e o anel saía partido. Na 0.3.2 as formas são preenchidas e ficam dentro dos cantos. O traço ativo passou para a cor de foco do sistema: na r8b, com a cor de destaque, ficou pouco visível no claro.

### 3.3 Medidas e capturas (r8d)

Mesmos apps nos dois estilos e nos dois temas:
- Konsole com 2 janelas, Dolphin ativo e Gwenview minimizado;
- uma janela de teste pedindo atenção;
- Firefox, Haruna, Elisa e Configurações como favoritos sem janela.

**Medidas a 100%, no escuro:**

| Estado | Desenho previsto | Medido |
|---|---|---|
| Ativa (Dolphin) | traço 14×4 | **16×4** (com a suavização das pontas), cor de foco do sistema |
| Em 2º plano (Dolphin, com o foco no painel) | ponto de 4 px | **~6×4** (com suavização) |
| Minimizado (Gwenview) | anel de 6 px | **8×6**, anel inteiro (na r8b saía partido) |
| Pedindo atenção (janela de teste) | losango de 6 px | ~8 px, laranja; no claro, com a borda clara de fundo |
| Ponteiro sobre o Dolphin | realce suave | retângulo arredondado só na célula ✅; os blocos não voltam |
| Sem desfoque | — | os indicadores continuam iguais sobre a Dock sólida ✅ |

**As células têm 72 px, não 70.** Por isso o anel e o losango saíram 2 px mais largos: a fatia do meio fez o trabalho dela e alongou a forma, sem partir. **Ajuste simples:** cantos de 36 px, para não alongar.

**Antes × depois (mesma cena):** os blocos retangulares com a linha superior somem em repouso. Ficam só a superfície de vidro contínua e as formas.

**Cor do traço ativo:** é a cor de foco do esquema de cores.
- No escuro: azul.
- No claro: oliva, a cor de destaque do esquema atual.

Fica visível nos dois, mas o contraste do oliva sobre a Dock clara é moderado. Vale escolher a cor de forma explícita quando isso virar produto.

**Teclado (Meta+Alt+P duas vezes e Tab):** o foco foi para a área das tarefas. A tarefa ativa passou para "em 2º plano" e o traço virou ponto. Mas o anel de foco do teclado não ficou claro nas capturas. **Não demonstrado.**

**Várias janelas do mesmo app:** a insígnia "+" de grupo, nativa, fica por cima do ponto. A informação de grupo é preservada, mas o ponto do Konsole não aparece.

### 3.4 Outros componentes com o estilo

Comparação pixel a pixel, mesmo tema, blocos × indicadores:
- **Central de Aplicativos:** idêntica, 0 px diferentes no meio da tela.
- **Calendário:** idêntico no escuro. No claro, diferenças mínimas de suavização, sem mudança visível.
- **Topo:** só o minuto do relógio mudou.

O estilo não mexeu em outros painéis nem em componentes.

### 3.5 Limitação importante: troca de tema

A **Central de Aparência troca o estilo do Plasma junto com o tema** (`default` ↔ `breeze-dark`). Com os indicadores ativos, trocar o tema **substituiu o estilo**, e os blocos voltaram. Isso foi conferido na VM: depois da troca, o estilo em uso era `default`.

Para virar produto, o Pure Glass precisaria de duas variantes do estilo (clara e escura, cada uma herdando a sua) e de a Central de Aparência aplicar a variante certa. Na prova, o estilo é reaplicado depois de cada troca de tema.

### 3.6 Custo incremental

Indicadores 463 MB × prova normal 464 MB, na mesma sessão e nas mesmas condições: **sem diferença mensurável**.

## 4. Limitações

- **Memória:** +39 a +61 MB ao iniciar e ~+21 MB no patamar depois do uso. O Plasma sozinho também sobe para 630–650 MB com calendário e bandeja.
- **Medidas não feitas:** a parcela da memória de vídeo no PC e o KWin.
- **Borda de 1 px:** mediana acima de 4,5, com pontas abaixo. É usada só nos casos difíceis, como o roteiro pede.
- **Indicadores:**
  - dependem da largura de 70 px (altura da Dock + margens do Breeze);
  - outra espessura de Dock alonga as formas;
  - a insígnia "+" de grupo cobre o ponto;
  - o foco do teclado na Dock ficou pouco distinguível nas capturas.
- **Estilo × troca de tema:** ver a seção 3.5.
- **Canto ativo, bandeja pessoal, 165 Hz, RX 7600 e jogo real:** só no PC.

## 5. Próximo passo proposto

O custo é estável e a reversão é confiável. A proposta é um **teste físico controlado** no PC secundário, em ordem:
1. Pure Glass 0.5.12, como está hoje: medir o PSS e o custo parado.
2. Ativar a prova: mesmas medidas.
3. Um jogo real, com e sem a prova: FPS, tempos de quadro e piores 1%.
4. Canto ativo, bandeja pessoal e 165 Hz.
5. `desativar` e conferir a volta.

Os indicadores podem entrar no teste, com a ressalva da troca de tema.

## 6. Evidências (zip)
- `VM/capturas/`: 93 capturas das rodadas r8, r8b, r8c e r8d em 2560×1440.
- `VM/recortes/`: Dock pareada blocos × indicadores (100% e 3×) nos dois temas, ponteiro, teclado e sem desfoque; o estado "sem leitura"; o calendário.
- `PC/`: vazia nesta rodada.

## 7. Correção sobre as capturas (21/12, na r9)

As capturas **`r8-dock-indicadores-*.png` e `r8-estilo-indicadores-*.png` do zip mostram blocos, não indicadores.** Nessa rodada, a troca de tema substituiu o estilo antes da foto, e o nome do arquivo ficou errado. O relatório original não avisou. Para comparar os estilos, valem só as `r8d-*` (e as `r8b-*`, com o anel partido). As medidas e os recortes pareados do relatório usaram a r8d.
