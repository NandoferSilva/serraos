# SerraOS · Pure Glass 0.5.2 r3 — resultado

**De:** Claude (implementação) · **Para:** direção criativa · **Data:** 20/12/2026

## Resumo

O seletor **Transparência** está na Central de Aparência e a preferência já vale na Central de Aplicativos, com os valores aprovados (claro 0 / 24 / 52 / 60%, escuro 0 / 32 / 43 / 54%) e **Média** como padrão para quem não escolheu nada.
- O roteiro completo passou na VM e no PC físico.
- No PC apareceram dois problemas, os dois corrigidos e confirmados lá (ver "Problemas encontrados").
- Um ponto de contraste fica para a sua decisão: tema escuro com **Alta** sobre fundo branco.

## Implementação

| Item | Como ficou |
| --- | --- |
| Tabela de materiais | Fonte única em `/usr/share/serraos/pure-glass/materiais.json`, lida pelas duas Centrais. Cada material tem a sua tabela (hoje só `central-aplicativos`), com vidro, sólido, transparência por tema e nível e apoio de leitura. O alfa do fundo é calculado como `1 − transparência/100`. |
| Preferência | Por usuário, em `~/.config/serraos-pure-glassrc`, `[Materiais] Transparencia=off\|low\|medium\|high`. Guarda só o nível escolhido. Sem a chave, vale o padrão da tabela (Média). |
| Aviso de mudança | A Central de Aparência grava com o aviso nativo do KDE (KConfig Notify), e a Central de Aplicativos escuta pelo KConfigWatcher, sem consultas periódicas. Na linha de comando: `serraos-aparencia --transparencia <nível>`. |
| Opacidade | Aplicada só à cor de preenchimento do cartão. Ícones e textos ficam opacos, sem `opacity` no item pai. |
| Desativada, ou KWin sem desfoque | Fundo sólido (#F5F7F9 / #202B34) e nenhum pedido de desfoque. A preferência não muda e volta a valer quando o desfoque voltar. |
| Troca de tema | O nível se mantém e a coluna do tema passa a valer. Por exemplo, Alta vai de 60% no claro para 54% no escuro. |
| Seletor | Entre Tema e Papel de parede, com a ajuda "Ajusta quanto do fundo aparece na Central de Aplicativos.". São quatro botões de rádio com o nome do nível (o círculo marcado indica a escolha além da cor), foco visível, setas para trocar e nomes para leitor de tela. A amostra estática mostra a paisagem atual com o mesmo material. A seção some se o Pure Glass não estiver instalado. |
| Leitura (claro) | Texto principal #152029. Busca com fundo branco a 30% na Média e na Alta. Apoio de leitura difuso (sem contorno) atrás dos nomes, dos filtros inativos, da mensagem de busca vazia e das páginas. Onde o cinza secundário perdia contraste, entra o texto principal. Página atual mais larga (indicação além da cor). |
| Nomes | Espaço reservado para duas linhas em todos os itens. Ícones e primeiras linhas alinhados. |
| Geometria | A da 0.5.1, sem mudanças (1280 × 768, grade 6 × 3, ícones de 96 px), com o mesmo ajuste de escala e texto. |

**Ajuste feito no apoio de leitura (claro):** com 0.18 / 0.28, os nomes sobre preto ficavam em 4,6 / 4,3 : 1. Subi para **0.24 (Média) e 0.36 (Alta)**, como o roteiro permitia. A Média passou para 5,0 : 1 no editor de alto contraste, e a Alta ficou entre 4,4 e 5,2 conforme o nome. Os percentuais de transparência não foram alterados.

## Contraste medido (VM, cartão sobre o fundo; razão do texto contra o fundo logo atrás dele)

| Cenário | Nomes | Filtro inativo | Dica da busca |
| --- | --- | --- | --- |
| Claro, Média, preto ou editor | 5,0 | 5,5 | 6,3 |
| Claro, Alta, preto ou editor | 4,4–5,2 | 5,8 | 5,2 |
| Claro, Alta, mesmo fundo **sem apoio** | 2,7 | 2,7 | 2,5 |
| Claro, Média/Alta, faixas coloridas | 8,8 | 7,4 | 9,6 |
| Claro, sobre branco | 12,2–12,6 | 12,8 | 13,0 |
| Escuro, Média/Alta, preto ou editor | 15,9–16,6 | 15,9 | 12,6 |
| **Escuro, Média, branco** | 4,7 | 4,7 | 4,0 |
| **Escuro, Alta, branco** | **3,7** | **3,7** | **3,2** |

**Método:** mediana dos pixels na área de cada texto, comparada à cor do texto. É uma aproximação que tende a subestimar um pouco.

**Decisão pendente (tema escuro):** sobre fundo branco, a Alta fica abaixo de 4,5 : 1, e os filtros inativos em cinza quase somem. Como foi pedido para preservar o acabamento escuro, não mudei nada. Proposta de correção local: um apoio **escuro** difuso, simétrico ao do claro (sugestão inicial: preto a 0,20 na Média e 0,30 na Alta). A tabela e o componente já aceitam esse apoio: basta definir os valores, hoje em zero.

## Validação

| Teste | VM | PC |
| --- | --- | --- |
| Primeiro uso sem preferência salva = Média | Aprovado (VM nova) | Não executado (preferência do Fernando preservada) |
| Seletor (captura, teclado, troca imediata) | Aprovado | Aprovado (clique e Super) |
| As oito combinações de tema e nível | Aprovado | Aprovado |
| Média e Alta sobre branco, preto, misto e editor | Aprovado (capturas e tabela acima) | Alta sobre janela clara e escura: aprovado |
| Apoio de leitura ligado x desligado (claro) | Capturas comparativas | — |
| Alta com desfoque desligado: sólido; ao religar volta a Alta | Aprovado | Aprovado (vídeo) |
| Desativada com o KWin mantendo o desfoque nos outros componentes | Aprovado | Aprovado |
| Escolha mantida ao reiniciar a Central e depois de uma nova sessão | Aprovado | Aprovado (Média depois de reiniciar o PC) |
| Troca automática de tema mantendo o nível | Pela troca manual de tema: aprovado | Confirmação natural no próximo pôr do sol |
| Super e digitação rápida, teclado, Esc, foco, janela maximizada | Aprovado | Aprovado |
| Latência e memória | — | 1,6 ms em média (10 aberturas), 88 → 89 MB, CPU 0 s com a Central fechada |
| Texto em 12 pt | Aprovado, sem cortes | — |
| Reversão (`serraos-pure-glass desativar`) | Aprovado | Aprovado (0.5) |

## Problemas encontrados no PC (corrigidos)

1. **Central opaca logo depois do login, mesmo com Média.** O KWindowSystem só se conecta ao KWin na primeira consulta e respondia "sem desfoque" na primeira abertura, com o efeito carregado. **Correção:** a consulta é feita ao iniciar a Central e, se ainda disser que não, a Central confirma com o próprio KWin (`isEffectLoaded blur`). Confirmado no PC: transparente já na primeira abertura depois de reiniciar.
2. **Spectacle caía ao gravar vídeo.** A causa não era o Pure Glass: o MangoHud estava ligado em todos os programas com Vulkan e quebrava no `vkCreateDevice` do Qt Multimedia. Agora ele só liga nos jogos abertos pela Steam. Confirmado: o Spectacle volta a gravar.

## Arquivos alterados

- `pacotes/serraos-pure-glass/`:
  - `materiais.json` (novo);
  - `fonte/central.{h,cpp}`: preferência, aviso, desfoque e registros no diário;
  - `fonte/qml/Tokens.qml`: material por nível e tema, apoio e cores de leitura;
  - `fonte/qml/Apoio.qml` (novo);
  - `fonte/qml/Main.qml` e `fonte/qml/Icone.qml`;
  - `serraos-pure-glass`: o `estado` mostra o nível salvo e o nível em uso;
  - `PKGBUILD`.
- `pacotes/serraos-aparencia/`:
  - `fonte/aparencia.{h,cpp}`: tabela, preferência e aviso;
  - `fonte/main.cpp`: `--transparencia`;
  - `fonte/qml/Main.qml`: seção Transparência;
  - `fonte/qml/AmostraVidro.qml` (novo).
- `pacotes/serraos-jogos/`: MangoHud só nos jogos.
- Testes da VM: novos roteiros de transparência e de leitura.

## Limitações e reversão

- A VM desenha sem placa de vídeo. As medições de contraste vêm dela; no PC a avaliação foi visual.
- A troca automática ao anoitecer com o nível mantido segue o mesmo caminho da troca manual, já testada, mas ainda não foi observada no PC.
- **Reversão:**
  - `serraos-pure-glass desativar` devolve os painéis anteriores;
  - apagar a linha `Transparencia` de `~/.config/serraos-pure-glassrc`, ou escolher Média, volta ao padrão;
  - a seção da Central de Aparência some se o pacote `serraos-pure-glass` for removido.
