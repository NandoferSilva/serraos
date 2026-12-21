# SerraOS Pure Glass 0.5.2 · Revisão 5 — Resultado (Central de Aplicativos com vidro uniforme)

Pacotes: **serraos-pure-glass 0.5.12-1** e **serraos-aparencia 0.2.1-1**. A r5 entrou como 0.5.10. A 0.5.11 e a 0.5.12 são só o comportamento da seleção pedido pelo Fernando (seção 5).
Ambientes: VM (2560 × 1440, desfoque do KWin ligado) e PC do Fernando (21/12, manhã). Os prints estão no zip: pasta `VM` e pasta `PC`.

## 1. O que mudou

- **Sem apoios de leitura.** Nomes, filtros, paginação e mensagem vazia não têm mais faixas. A amostra da Central de Aparência também não. O componente das faixas foi apagado (`Apoio.qml`) e não é mais instanciado. A chave antiga `ApoioLeitura` deixou de ser lida: na VM ela ficou gravada como `true` durante toda a rodada e nada voltou. A configuração do usuário não foi alterada.
- **Vidro uniforme.** O alfa é aplicado uma vez ao preenchimento do cartão inteiro, com #F0F4F7 no claro e #182832 no escuro. Sem vidro (Desativada ou sem desfoque) valem os sólidos #F5F7F9 e #202B34. Ícones e textos ficam opacos.
- **Textos.** #152029 no claro e #EDF2F6 no escuro para nomes, filtros inativos, mensagem vazia e dica, em todos os níveis com vidro, inclusive Baixa. Na Desativada ficam os secundários (#586974 e #AAB9C5).
- **Campo da busca.** Média e Alta: branco 30% no claro e preto 20% no escuro (a Alta escura era 35%). Desativada e Baixa sem mudança.
- **Seleção na grade.** Sem preenchimento tingido. Só um contorno opaco de 2 px por dentro da célula, sem deslocar o conteúdo.
- **Foco.** Traço único, opaco, de 2 px, a 3 px da pílula: #08433D no claro e #8FE3D8 no escuro. A solução bicolor não foi necessária.
- **Paginação.** A página atual continua mais larga.
- **Tabela.** Todas as cores e percentuais continuam em `materiais.json`; foco e seleção também foram para lá.

## 2. Tabela final proposta (sem ajustes: todos os cenários passaram)

| Nível | Claro | Escuro |
|---|---|---|
| Desativada | 0% | 0% |
| Baixa | 24% | 24% |
| Média (padrão) | 38% | 32% |
| Alta | 44% | 40% |

Nenhum valor precisou ser reduzido, então não houve testes adicionais em passos de 2 pontos.

## 3. VM

**Método.** O mesmo da r4: pares idênticos com e sem os glifos (modo de teste `SemTextoTeste`). O contraste é a cor efetiva do texto contra o fundo no pixel de cada traço, e o valor registrado é sempre o **pior pixel**, sem arredondar. O anel de foco e o contorno da seleção foram medidos contra o que fica de 2 a 5 px para fora e contra o vão interno, e a tabela mostra o pior dos dois lados. Na VM o item selecionado é o 1º da grade; no editor dividido ele fica sobre a metade branca.

**Tema claro** — pior pixel (texto 4,5:1; indicadores 3:1)

| Elemento | branco · Média | branco · Alta | preto · Média | preto · Alta | Mantiqueira · Média | Mantiqueira · Alta | editor dividido · Média | editor dividido · Alta | preto · Baixa | preto · Desativada |
|---|---|---|---|---|---|---|---|---|---|---|
| Dica da busca | 13,86 | 13,69 | 8,14 | 7,33 | 10,63 | 10,63 | 13,86 | 13,69 | 7,58 | 4,73 |
| Filtro ativo (texto) | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 | 13,43 |
| Filtros inativos | 12,85 | 12,45 | 5,64 | 4,69 | 7,67 | 6,76 | 6,15 | 5,21 | 8,39 | 5,30 |
| Nomes | 12,85 | 12,45 | 5,64 | 4,69 | 6,87 | 5,93 | 5,73 | 4,82 | 8,39 | 15,39 |
| Nome do item selecionado | 12,85 | 12,45 | 5,64 | 4,69 | 8,52 | 7,70 | 12,85 | 12,45 | 8,39 | 15,39 |
| Pílula ativa × vizinhança | 11,20 | 10,86 | 4,92 | 4,09 | 7,93 | 7,25 | 11,20 | 10,86 | 7,32 | 13,43 |
| Anel de foco (pior lado) | 8,68 | 8,41 | 3,81 | 3,17 | 5,07 | 4,46 | 4,41 | 3,80 | 5,67 | 10,40 |
| Contorno da seleção (pior lado) | 8,68 | 8,41 | 3,81 | 3,17 | 5,39 | 4,79 | 8,68 | 8,41 | 5,67 | 10,40 |

**Tema escuro** — pior pixel (texto 4,5:1; indicadores 3:1)

| Elemento | branco · Média | branco · Alta | preto · Média | preto · Alta | Mantiqueira · Média | Mantiqueira · Alta | editor dividido · Média | editor dividido · Alta | branco · Baixa | branco · Desativada |
|---|---|---|---|---|---|---|---|---|---|---|
| Dica da busca | 8,17 | 6,96 | 16,09 | 16,49 | 13,03 | 12,66 | 8,17 | 6,96 | 6,09 | 5,62 |
| Filtro ativo (texto) | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 | 14,67 |
| Filtros inativos | 6,18 | 5,06 | 15,35 | 15,80 | 12,62 | 12,40 | 6,18 | 5,06 | 7,59 | 7,18 |
| Nomes | 6,18 | 5,06 | 15,35 | 15,80 | 12,47 | 12,14 | 6,18 | 5,06 | 7,59 | 12,79 |
| Nome do item selecionado | 6,18 | 5,06 | 15,35 | 15,80 | 12,80 | 12,63 | 6,18 | 5,06 | 7,59 | 12,79 |
| Pílula ativa × vizinhança | 6,18 | 5,06 | 15,35 | 15,80 | 12,06 | 11,69 | 6,18 | 5,06 | 7,59 | 12,79 |
| Anel de foco (pior lado) | 4,69 | 3,84 | 11,65 | 12,00 | 10,09 | 10,05 | 7,05 | 6,31 | 5,76 | 9,71 |
| Contorno da seleção (pior lado) | 4,69 | 3,84 | 11,65 | 12,00 | 8,61 | 8,21 | 4,69 | 3,84 | 5,76 | 9,71 |

**Mensagem vazia (Alta e Média, fundo oposto):** claro sobre preto 5,64 (Média) e 4,69 (Alta); escuro sobre branco 6,18 (Média) e 5,06 (Alta).

**Paginação (pontos × vidro em volta):** o pior caso com vidro é 4,69 (claro, preto, Alta). Na Desativada, o ponto secundário fica em 5,30 no claro e 7,18 no escuro. Nesses dois casos o fundo é sólido e liso, então o valor é exatamente a cor do ponto contra o sólido. A rotina automática registrou 1,09 e 1,05 porque o anel de medição encostou no ponto vizinho; não é um valor real.

**Vidro igual em toda a área.** Nos fundos lisos, a área atrás dos nomes e a parte vazia de baixo da grade têm a mesma cor (diferença máxima igual nas duas). Sobre branco há uma variação de até 8/255 em direção à borda do cartão, igual nas duas áreas; deve vir do desfoque perto das bordas. A troca de filtro e a busca não mudam o vidro.

**Pior caso de cada tema**

| | Claro | Escuro |
|---|---|---|
| Textos | 4,69 (preto, Alta: nomes, inativos, selecionado, mensagem) | 5,06 (branco, Alta) |
| Indicadores | 3,17 (anel e contorno, preto, Alta) | 3,84 (anel e contorno, branco, Alta) |

A Alta clara sobre preto bate com a previsão da direção criativa (4,69 a 44%). A Alta escura sobre branco ficou melhor do que a estimativa de 3,7: mediu 5,06.

**Comportamento (VM):** todos funcionaram, com prints na pasta `VM`:
- busca rápida logo após o Super ("term");
- Esc devolve o foco ao editor (o texto digitado depois caiu no editor);
- Tab até a grade;
- Enter abre o app;
- Desativada (sólido);
- Alta sem desfoque (sólido) e de volta (vidro);
- troca de tema claro → escuro com o mesmo nível;
- nomes de duas linhas e texto de 12 pt nos dois temas;
- filtro com a última linha incompleta ("Trabalho");
- um resultado ("dolphin");
- nenhum resultado.

A primeira rodada passou do limite de tempo da VM (25 min) no meio das verificações de comportamento. As medições já estavam completas. O limite subiu para 60 min e as verificações foram repetidas numa rodada curta (r5b).

**Antes × depois:** as imagens `antes-depois-*.jpg` mostram a r4 (com faixas) e a r5 (vidro uniforme) no mesmo enquadramento.

## 4. PC (21/12, manhã)

Versões conferidas: 0.5.10-1 e 0.2.1-1. Depois atualizado para 0.5.12-1. Os prints não têm par sem texto. Nos dois extremos da Alta, o contraste foi estimado contra o vidro ao lado dos textos; com vidro uniforme ele é o mesmo que fica atrás deles. Os demais prints são inspeção visual.

| Cenário | Resultado |
|---|---|
| Claro · Alta · sobre o Konsole; "Trabalho" selecionado, foco em "Multimídia" (`pc-04`) | Textos ≥ 5,54 contra o vidro da grade; anel de foco 3,74. O Konsole é cinza-escuro, não preto, por isso a margem é maior que na VM |
| Escuro · Alta · sobre página branca; mesma sequência (`pc-06`) | Textos 5,06 contra o vidro atrás de nomes e filtros; anel de foco 3,84 (igual à VM). Perto da borda superior do cartão o vidro fica mais claro: 4,3 na faixa acima da busca, onde não há texto, e 4,77 rente à borda direita, fora dos nomes |
| Claro · Alta · Mantiqueira, com foco e grade completa (`pc-02`, `pc-03`) | Visual: legível, sem faixas |
| Média · Mantiqueira · escuro e claro (`pc-07`, `pc-08`) | Visual: legível, sem faixas |
| Amostra da Central de Aparência, claro e escuro (`pc-09`, `pc-10`) | Sem faixas, acompanha o vidro novo |
| Troca natural de tema | Amanhecer: trocou sozinho para claro (visto na r4). Anoitecer: pendente |

## 5. Mudança pedida pelo Fernando (fora da r5, para aprovação)

1. Ao abrir, o contorno de 2 px no primeiro app chamava atenção (`pc-02`, `pc-03`). Na r4 ele passava despercebido, com o fundo claro e a borda fina. Fernando pediu que a seleção **só apareça quando ele navegar com Tab ou setas** (0.5.11).
2. Na 0.5.11 os dois indicadores apareciam juntos: o anel do filtro e o contorno do app (`pc-11`). Fernando quis um só. Ficou assim (0.5.12): **um indicador por vez, onde o teclado está.**
   - Com o foco nos filtros, só o anel do filtro.
   - Na grade (Tab até ela, ou setas a partir da busca), só o contorno do app.
   - Ao abrir e enquanto digita, nenhum.

   Fernando confirmou no PC: "Agora sim! Está perfeito".

Consequência: digitando na busca, o primeiro resultado continua sendo o que abre com Enter, mas não fica marcado. O contorno aparece quando ele usa as setas.

## 6. Pendências

- Troca natural do tema ao anoitecer mantendo o nível (desde a r3).
- A Central de Aparência não lembra o tamanho da janela que o Fernando ajusta. Ele quer que lembre. Fica para a próxima etapa.

## 7. Arquivos alterados

- `pacotes/serraos-pure-glass/materiais.json` — novos percentuais; sem `apoio`; primária na Baixa; campo escuro 20% na Alta; `foco` e `selecao`.
- `pacotes/serraos-pure-glass/fonte/central.h`, `central.cpp` — sem `apoioLigado` e sem leitura de `ApoioLeitura`.
- `pacotes/serraos-pure-glass/fonte/CMakeLists.txt` e `qml/Apoio.qml` (apagado).
- `pacotes/serraos-pure-glass/fonte/qml/Tokens.qml` — sem apoios; `foco`, `selecao`, `selecaoBorda` de 2 px.
- `pacotes/serraos-pure-glass/fonte/qml/Main.qml` — sem faixas; anel na cor de foco; seleção visível só com o teclado nos apps (0.5.11 e 0.5.12).
- `pacotes/serraos-pure-glass/fonte/qml/Icone.qml` — seleção só com contorno, sem preenchimento.
- `pacotes/serraos-aparencia/fonte/qml/AmostraVidro.qml` — sem faixas.
- `PKGBUILD`s, `tests/previa/roteiro_pure_glass.py` (r5 e r5b), `tests/previa/fotografar.py`, `.github/workflows/previa.yml` (VM gráfica com até 60 min).

## 8. Reversão

- **No PC, voltar à r4:**
  `sudo pacman -U /var/cache/pacman/pkg/serraos-pure-glass-0.5.9-4-x86_64.pkg.tar.zst /var/cache/pacman/pkg/serraos-aparencia-0.2.0-3-x86_64.pkg.tar.zst`
  A Central reinicia sozinha. A preferência de transparência continua a mesma.
- **Só o comportamento da seleção**, voltando à r5 pura: instalar `serraos-pure-glass-0.5.10-1` do cache da mesma forma.
- **Ajustar só valores:** editar `materiais.json`; depois `serraos-pure-glass desativar` e `ativar`.
- **No repositório:** reverter os commits da 0.5.10, 0.5.11 e 0.5.12.
