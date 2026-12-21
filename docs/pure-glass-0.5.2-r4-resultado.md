# SerraOS Pure Glass 0.5.2 · Revisão 4 — Resultado (Central de Aplicativos · ajuste de leitura)

Pacotes: **serraos-pure-glass 0.5.9-4** (Central de Aplicativos) e **serraos-aparencia 0.2.0-3** (amostra da Central de Aparência).
Ambiente desta rodada: **VM** (2560 × 1440, Plasma 6.8 Wayland, desfoque do KWin ligado). **PC: pendente** (roteiro curto no fim).

## 1. O que mudou

Ficaram como estavam: seletor, vidro, geometria 0.5.1, persistência, percentuais aprovados (claro 0/24/52/60, escuro 0/32/43/54), `materiais.json` como fonte única e o aviso por KConfig. Sem captura de fundo, sem consultas periódicas, sem desfoque novo por item e sem mudança global no KWin. Com o vidro desligado (Desativada ou KWin sem desfoque), a Central usa a coluna "off" da tabela: fundo sólido limpo, sem faixas de apoio.

**Filtros**
- O filtro ativo virou pílula preenchida. No claro: grafite #202B34 com texto #F5F7F9. No escuro: clara #EDF2F6 com texto #152029.
- A forma preenchida é só da seleção. O foco do teclado é um anel de 2 px na cor de destaque, 3 px fora da pílula, e aparece também sobre um filtro não selecionado.
- Os inativos ficam sem fundo, com uma única faixa difusa sob a fileira inteira. Não há segunda barra nem brilho por palavra.

**Busca no escuro**
- Média e Alta: a dica usa a cor principal opaca #EDF2F6.
- O campo é escurecido: preto 20% na Média e 35% na Alta.
- O texto digitado usa a cor principal; a lupa usa a cor da dica; o cursor usa a cor do texto.

**Nomes**
- Uma faixa difusa por fileira da grade cobre as duas linhas do nome. A largura é a das células ocupadas, não a do texto, e não há apoio por nome.
- A mensagem "nenhum resultado" e a paginação têm apoio próprio.

**Apoio escuro** (o mínimo que resolveu cada caso)
- Alta: 0,30 para nomes, filtros e páginas.
- Média: 0,12 só nos nomes. Sem isso, o nome do item selecionado ficava em **4,17:1** sobre fundo branco; o tom de seleção clareia a célula. Filtros e páginas na Média já passavam e mantêm o acabamento atual.

**Amostra na Central de Aparência**
- Lê as mesmas chaves: fundo e dica da busca, pílula ativa, inativos e as faixas.
- Mostra uma fileira de filtros ("Todos" ativo) e uma fileira de nomes com faixa.

## 2. Valores finais por componente (materiais.json)

| Componente | Claro · Desativada/Baixa | Claro · Média | Claro · Alta | Escuro · Desativada/Baixa | Escuro · Média | Escuro · Alta |
|---|---|---|---|---|---|---|
| Texto principal | #152029 | #152029 | #152029 | #EDF2F6 | #EDF2F6 | #EDF2F6 |
| Campo da busca | preto 5% | branco 30% | branco 30% | branco 8% | **preto 20%** | **preto 35%** |
| Dica da busca | #586974 | #152029 | #152029 | #AAB9C5 | **#EDF2F6** | **#EDF2F6** |
| Filtro ativo (fundo / texto) | #202B34 / #F5F7F9 | idem | idem | #EDF2F6 / #152029 | idem | idem |
| Filtros inativos | #586974 | #152029 | #152029 | #AAB9C5 | #EDF2F6 | #EDF2F6 |
| Apoio dos nomes | 0 | branco 0,24 | branco 0,36 | 0 | **preto 0,12** | **preto 0,30** |
| Apoio da fileira de filtros | 0 | branco 0,20 | branco 0,30 | 0 | 0 | **preto 0,30** |
| Apoio da paginação | 0 | branco 0,24 | branco 0,36 | 0 | 0 | **preto 0,30** |

Faixas: borda difusa de 22 px e recuo de 8 px. Anel de foco: 2 px, a 3 px da pílula.

## 3. Resultados na VM

**Método.** Para cada cenário foi gerado um par de capturas idênticas: com os textos e sem os glifos. O modo de teste `SemTextoTeste` deixa os textos transparentes e mantém posição, faixas, seleção e campo. O contraste é a cor efetiva do texto (opaca) contra o fundo capturado no mesmo pixel de cada traço. O valor é o **pior pixel**, sem arredondar e sem mediana. O cursor de texto (presente nas duas capturas) foi excluído da dica. A pílula foi medida contra um anel de 4–8 px em volta. Os pontos da paginação foram medidos contra 2–6 px em volta. Na VM o item selecionado padrão é o 1º da grade; no "editor claro/escuro" ele fica sobre a metade branca. A Mantiqueira é a versão que a VM mostrava no horário da captura.


**Tema claro** — pior valor medido (alvo 4,5:1 para texto, 3:1 para indicadores)

| Elemento | branco · Média | branco · Alta | preto · Média | preto · Alta | Mantiqueira · Média | Mantiqueira · Alta | editor claro/escuro · Média | editor claro/escuro · Alta |
|---|---|---|---|---|---|---|---|---|
| dica da busca | 13,45 | 12,98 | 6,22 | 5,23 | 10,63 | 10,22 | 13,45 | 12,98 |
| filtro ativo (texto) | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 |
| filtros inativos | 12,96 | 12,98 | 5,22 | 5,22 | 7,33 | 7,35 | 5,78 | 5,79 |
| nomes (exceto selecionado) | 12,85 | 12,86 | 5,09 | 4,97 | 6,67 | 6,88 | 5,51 | 5,70 |
| nome do item selecionado | 10,65 | 10,83 | 4,89 | 5,06 | 7,36 | 7,57 | 10,65 | 10,83 |
| pílula ativa × vizinhança (3:1) | 10,79 | 10,58 | 3,54 | 3,07 | 6,93 | 6,42 | 10,79 | 10,58 |
| pontos: página atual (3:1) | 12,75 | 12,74 | 4,91 | 4,72 | 6,79 | 6,63 | 8,87 | 8,69 |
| pontos: outras páginas (3:1) | 12,85 | 12,84 | 4,98 | 4,89 | 7,01 | 6,91 | 7,95 | 7,93 |

**Tema escuro** — pior valor medido (alvo 4,5:1 para texto, 3:1 para indicadores)

| Elemento | branco · Média | branco · Alta | preto · Média | preto · Alta | Mantiqueira · Média | Mantiqueira · Alta | editor claro/escuro · Média | editor claro/escuro · Alta |
|---|---|---|---|---|---|---|---|---|
| dica da busca | 6,52 | 7,02 | 16,61 | 17,33 | 12,59 | 13,45 | 6,52 | 7,02 |
| filtro ativo (texto) | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 |
| filtros inativos | 4,69 | 6,29 | 15,93 | 17,21 | 12,33 | 14,49 | 4,69 | 6,39 |
| nomes (exceto selecionado) | 5,43 | 5,57 | 16,21 | 17,10 | 13,08 | 14,06 | 5,43 | 5,57 |
| nome do item selecionado | 4,75 | 5,17 | 12,51 | 13,50 | 10,06 | 10,96 | 4,75 | 5,17 |
| pílula ativa × vizinhança (3:1) | 4,69 | 4,39 | 15,93 | 16,72 | 11,52 | 12,24 | 4,69 | 4,39 |
| pontos: página atual (3:1) | 4,69 | 5,39 | 15,93 | 17,08 | 13,15 | 14,65 | 7,42 | 8,88 |
| pontos: outras páginas (3:1) | 4,69 | 5,47 | 15,93 | 17,08 | 13,15 | 14,65 | 8,42 | 10,09 |

**Mensagem "nenhum resultado"** (Alta; pior pixel)

| Tema | Branco | Preto |
|---|---|---|
| Claro | 13,23 | 5,72 |
| Escuro | 6,29 | 17,21 |

**Pior caso por elemento (todos os cenários)**

| Elemento | Claro | Escuro |
|---|---|---|
| Dica da busca | 5,23 (preto, Alta) | 6,52 (branco, Média) |
| Filtro ativo (texto) | 13,43 | 14,67 |
| Filtros inativos | 5,22 (preto) | 4,69 (branco, Média) |
| Nomes | 4,97 (preto, Alta) | 5,43 (branco, Média) |
| Nome do item selecionado | 4,89 (preto, Média) | 4,75 (branco, Média) |
| Pílula ativa × vizinhança | 3,07 (preto, Alta) | 4,39 (branco, Alta) |
| Pontos da paginação | 4,72 (preto, Alta) | 4,69 (branco, Média) |

Todos os textos ficaram acima de 4,5:1 e os indicadores acima de 3:1. Os mais justos são a pílula no claro sobre preto em Alta (3,07) e o escuro sobre branco na Média (4,69 nos inativos e nas páginas).

**Antes × depois** (piores valores do r3 e da direção criativa)

| Caso | Antes | Depois |
|---|---|---|
| Escuro · branco · Alta: nomes | ~3,7 | 5,57 |
| Escuro · branco · Alta: dica | ~3,2 | 7,02 |
| Escuro · branco · Média: dica | 4,0 | 6,52 |
| Escuro · branco · Média: nome selecionado | 4,17 (com o r4 sem apoio) | 4,75 |
| Claro · preto · Alta: nomes | 4,4 | 4,97 |
| Filtro ativo "Todos" | 2,38 (VM) / 3,12 (PC) | 13,43 claro / 14,67 escuro |

As imagens `antes-depois-*.jpg` mostram o mesmo enquadramento (busca, filtros e 1ª fileira).

## 4. Foco do teclado (avaliado à parte) — abaixo da meta

O anel de foco é visível nos recortes `foco-*.png`, mas **não chega a 3:1 em vários cenários**, principalmente no claro. São medidas do anel contra o fundo onde ele fica (pior pixel). As linhas "medido" vêm da captura com foco; as demais são estimativas a partir das capturas sem texto.

| Cenário | Claro (#147F76) | Escuro (#48B8AA) |
|---|---|---|
| Mantiqueira · Alta (medido) | **1,62** | 4,00 |
| Branco · Média / Alta | 3,63 / 3,53 | **2,19 / 2,02** |
| Preto · Média / Alta | **1,17 / 1,00** | 7,45 / 7,82 |
| Mantiqueira · Média / Alta | **1,76 / 1,55** | 6,16 / 6,48 |
| Editor claro/escuro · Média / Alta | **1,44 / 1,24** | 3,70 / 3,61 |

**Limitação:** nenhuma cor única de anel passa em todos os fundos de um tema. O vidro claro vai de cinza médio (sobre preto) a quase branco. Testei cores mais fechadas no claro (#0E625B e #08433D): a melhor chega a 2,24 sobre preto em Alta. No escuro, um teal mais claro (#8FE3D8) chega a 3,28 sobre branco.

**Proposta (não aplicada; decisão da direção criativa):** anel de duas cores, com o teal de 2 px e uma linha de 1 px colada em contraste. A linha seria branca no claro e grafite #0B1A1F no escuro. Assim, um dos dois traços sempre contrasta com o vidro em volta. Não altera o material.

O contorno de 1 px do **item selecionado na grade** é anterior ao r4 e não mudou. Não consegui medi-lo com precisão: o traço de 1 px se mistura ao vidro na captura. Pela cor, ele fica na mesma faixa do anel de foco, e a mesma solução de duas cores serviria.

## 5. Comportamento (VM)

| Verificação | Resultado |
|---|---|
| Filtros pelo teclado (Tab, setas, Enter): Trabalho e Multimídia | ok; seleção e foco aparecem separados (`r4-*-foco-multimidia-selecao-trabalho.jpg`) |
| Nomes de duas linhas e texto 12 pt (claro e escuro, Alta) | ok; a faixa cobre as duas linhas (`r4-*-12pt-duas-linhas.jpg`) |
| Busca rápida logo após o Super ("term") | ok |
| Esc fecha e o foco volta ao editor | ok (o texto digitado depois caiu no editor) |
| Enter abre o app | ok |
| Desativada | ok; fundo sólido, sem faixas |
| Alta sem desfoque do KWin | ok; sólido |
| Alta de volta com o desfoque | ok; vidro volta sem reabrir nada |

Não foi capturado na VM: a **amostra da Central de Aparência** com as novas chaves. Ela fica para o PC.

## 6. PC (21/12, manhã)

Versões instaladas e conferidas: serraos-pure-glass 0.5.9-4 e serraos-aparencia 0.2.0-3. Os prints do Fernando (2560 × 1440) estão na pasta `PC` do zip; os da VM, na pasta `VM`.

| Verificação | Resultado |
|---|---|
| Claro · Alta · sobre o Konsole maximizado (escuro); "Trabalho" selecionado, foco em "Multimídia" | Funciona: pílula grafite, anel de foco separado, dica legível. **Faixa clara bem visível** atrás dos filtros e dos nomes (`pc-claro-alta-fundo-escuro.png`) |
| Escuro · Alta · sobre página branca maximizada; mesma sequência | Funciona: pílula clara, campo escurecido, dica legível. **Faixa escura visível** como manchas cinza-escuras (`pc-escuro-alta-fundo-branco.png`) |
| Uso cotidiano: claro · Média · Mantiqueira (manhã) | Faixa menos evidente, mas presente (`pc-claro-media-cotidiano.png`) |
| Amostra da Central de Aparência, claro e escuro (Média) | Fiel à Central: pílula ativa, campo da busca e faixas como na tabela (`pc-amostra-claro.png`, `pc-amostra-escuro.png`) |
| Troca natural do tema | Ao **amanhecer** o tema mudou sozinho para claro. Ao **anoitecer**, mantendo o nível: pendente (o tema voltou para Automático e o nível para Média) |

Os prints do PC não foram medidos em pares: o modo sem textos é só da VM. A avaliação no PC é visual.

### Avaliação do Fernando

> As faixas incomodam **em todos os momentos**. Um pouco menos no tema claro, mas ainda incomodam. Na Alta sobre fundo escuro, a faixa branca "ficou horrível". O texto, por outro lado, ficou muito legível.

Também se nota nos prints que a faixa termina onde termina a última célula ocupada da fileira (por exemplo, uma 2ª fileira com dois itens). Isso deixa a forma da faixa ainda mais aparente.

### Dado técnico para a decisão

As faixas são o que leva os piores casos acima de 4,5:1. A estimativa abaixo tira a contribuição da faixa nas mesmas capturas da VM (pior pixel, sem o item selecionado). É uma estimativa a partir dos valores da tabela, não um par medido sem faixa.

| Cenário | Nomes com faixa | Nomes sem faixa | Filtros com faixa | Filtros sem faixa |
|---|---|---|---|---|
| Claro · preto · Alta | 5,51 | ~2,4 | 5,22 | ~2,7 |
| Claro · preto · Média | 5,36 | ~3,4 | 5,22 | ~3,6 |
| Claro · Mantiqueira · Média | 6,67 | ~4,7 | 7,33 | ~5,7 |
| Escuro · branco · Alta | 6,00 | ~3,4 | 6,29 | ~3,6 |
| Escuro · branco · Média | 5,52 | ~4,5 | 4,69 | 4,69 (sem faixa já) |

Ou seja: tirar as faixas sem outra compensação volta a deixar a Alta (e a Média do claro sobre fundo escuro) abaixo da meta. A compensação teria de vir de outro lugar, dentro das regras desta rodada. Exemplos que o código já suporta só mudando a tabela: menos transparência nos níveis afetados, ou um tom de vidro mais claro ou escuro, uniforme no cartão todo e sem forma própria. A escolha é da direção criativa.

## 7. Arquivos alterados

- `pacotes/serraos-pure-glass/materiais.json` — valores por componente (busca, filtros, apoios).
- `pacotes/serraos-pure-glass/fonte/central.h`, `central.cpp` — a tabela vai inteira ao QML (`material`); `apoioLigado`; modo de teste `SemTextoTeste` / `SERRAOS_CENTRAL_SEM_TEXTO`.
- `pacotes/serraos-pure-glass/fonte/qml/Tokens.qml` — cores e apoios por tema, nível e componente; anel de foco; posição de ícone e nome na célula.
- `pacotes/serraos-pure-glass/fonte/qml/Main.qml` — busca, pílula ativa, anel de foco, faixa única dos filtros, faixas por fileira, mensagem e paginação.
- `pacotes/serraos-pure-glass/fonte/qml/Icone.qml` — sem apoio por nome; ícone e nome pelas posições dos tokens.
- `pacotes/serraos-aparencia/fonte/qml/AmostraVidro.qml` — amostra com busca, filtros e nomes pelas novas chaves.
- `PKGBUILD`s (0.5.9-4 e 0.2.0-3).
- Testes: `tests/previa/boot-previa` (fundo "editor2" e `previa-central-modo`), `roteiro_pure_glass.py` (r4, r4b), `fotografar.py`, `previa.yml`.
- `docs/decisoes.md`.

## 8. Reversão

- **No PC, voltar ao r3:**
  `sudo pacman -U /var/cache/pacman/pkg/serraos-pure-glass-0.5.8-1-x86_64.pkg.tar.zst /var/cache/pacman/pkg/serraos-aparencia-0.2.0-2-x86_64.pkg.tar.zst`
  A Central se reinicia sozinha ao trocar o binário. A preferência de transparência não muda.
- **Desligar só as faixas** (comparação): `kwriteconfig6 --file serraos-pure-glassrc --group Materiais --key ApoioLeitura --notify false`, depois `true` para voltar.
- **Ajustar só valores**, sem mexer em código: editar `materiais.json`. A Central relê ao reiniciar (`serraos-pure-glass desativar` e `ativar`).
- **No repositório:** reverter os commits 977f6e7, 9a3cafd, ad7b218 e 7bfb8fa.
