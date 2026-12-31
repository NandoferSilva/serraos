# SerraOS · Ajustes de Volume e bandeja · R1 · Candidata 0.7.15-1 na VM

> **Correção de 31/12 (Piloto 05):** parte das comparações de imagem desta rodada recortava fora da foto e dava sempre zero. Refeitas com as fotos guardadas, a volta e a atualização se confirmam; `controles voltar` deixava o título 7 px mais estreito até a próxima sessão. Detalhes em `docs/piloto-05-r1-resultado.md`.

**Resultado: os dois ajustes funcionam. Recomendo levar ambos ao PC.** Cada um tem o próprio comando de volta. Nada foi publicado nem instalado no PC.

- **Revisão:** ramo `candidata-0715`, código em `b31e83d`
- **Pacote:** `serraos-pure-glass-0.7.15-1`, SHA-256 `5c5fd7d4546243a24f823e73c579ec447bd8707e521ad1e29a47613e9dca529b`
- **Evidências:** `1-linha-do-som.mp4` (11 s, sem áudio) e `2-troca-de-painel.png`

| Ajuste | Recomendação | Volta |
|---|---|---|
| Linha do som | Aprovar | `serraos-pure-glass linha voltar` |
| Dicas da bandeja | Aprovar | `serraos-pure-glass dicas voltar` |

## 1 · Linha do som

**A unidade muda conforme a barra.** O Plasma entrega sempre amplitude linear, de 0 a 1, mas o volume nem sempre já está nela:

| Barra | Volume já aplicado? | Conta |
|---|---|---|
| Aplicativo e saída virtual | Sim | raiz cúbica do nível |
| Saída física | Não | raiz cúbica do nível × volume da barra |

A diferença importa: a raiz cúbica sozinha deixaria a linha colada ao botão nas saídas físicas. Com a conta certa, a mesma música desenha a mesma linha nas saídas virtual e física. O limite do botão entra só no fim.

**Correção da R3.** Eu disse que, na barra do aparelho a 40%, a linha ia de 2 a 5 pontos. Isso vale só para a saída virtual em que medi. Na placa de som emulada pela VM, a leitura chega sem o volume, e o PC deve se comportar igual. O problema de Fernando estava na aba Aplicativos.

**Medidas a 40%, com 116 pontos preenchidos:**

| Som | Antes | Agora |
|---|---|---|
| Forte | 3,5 pontos | **89** (de 78 a 106) |
| Fraco | 2 | **36** (de 31 a 44) |
| Pausa, zero, mudo ou fonte em silêncio | sem linha | sem linha |

- **Movimento:** legível nos dois temas, com os mesmos valores. No trecho forte, a linha encosta no limite em cerca de 11% do tempo e para 2 pontos antes do botão.
- **55%:** a linha chega a 147 dos 157 pontos preenchidos. Mudo de A com B tocando, zero e retorno funcionam, e o valor fica guardado.
- **Até 150%:** a marca de 100% fica a dois terços da barra. A linha acompanha a 40%, 100% e 150%, e some no repouso. A 150%, a linha de um aplicativo chega só até a marca de 100%, porque a leitura do Plasma vai até ali.
- **Chiado:** sinal abaixo de −60 dB não desenha linha; entre −60 e −48 dB, ela surge aos poucos.
- **Leituras:** as mesmas do Plasma, na mesma cadência. Fechar o painel encerra todas.

**Uma falha do Plasma, corrigida junto.** Se um som começava com o painel já aberto, a leitura muitas vezes não se ligava, e a fonte tocava sem linha até reabrir o painel. Agora a mesma leitura é religada quando a saída do som fica conhecida. Em 24 tentativas, a linha apareceu em 10 antes e em **24** agora, sempre com uma leitura só. Acompanha o comando `linha`.

## 2 · Dicas da bandeja

Com o painel ou a grade aberta, inclusive fixada, os ícones da faixa e a seta não mostram dica. Foi possível limitar a esta bandeja, sem ajuste global nem região invisível.

**Trocas com o sino à vista**, conferido na imagem do topo: Volume → Redes → sino → seta → grade → Volume, em passagem rápida e com espera de 1,3 s.

| Cena | Antes | Agora |
|---|---|---|
| Primeiro clique no ícone certo | 24 de 24 | 24 de 24 |
| Dicas sobre o painel aberto | 8 | **0** |
| Primeiro clique na aba encoberta | perdido | **funciona** |
| Dica pendente ao abrir | aparecia | não aparece |
| Painel fixado | dica por cima | sem dica |
| Fechar com Esc sobre um ícone | dica continuava | nenhuma; volta no próximo repouso |

- **Preservados:** navegação por teclado, nomes acessíveis, dicas de dentro dos painéis, miniatura da Dock com o painel fixado e dicas de uma segunda bandeja.
- **Seta com um painel aberto:** o primeiro clique fecha e o segundo abre a grade, como já era.
- **Fora do alcance:** o botão da Central, ao lado, não pertence à bandeja e mantém a própria dica.

## Integração

- **Atualização e volta:** da 0.7.14-1 para a candidata e de volta, com sessão nova e sino à vista. Preferências iguais. Sem som tocando, painéis, Central e grade têm imagem idêntica à da base.
- **Bateria final:** 207 verificações em 14 VMs, 205 aprovadas na primeira passada.
- **As duas restantes:** o indicador de volume no meio da tela não apareceu duas vezes, numa única VM. Repeti o ensaio com o mesmo pacote em outras quatro VMs, sem falha. O código do indicador não mudou, e a causa não foi identificada.
- **Diário:** nenhum erro nem queda. Uma versão intermediária gerava avisos repetidos no diário; foi corrigida antes do pacote final.

## Limitações

- O som é sintético, com trechos forte e fraco. Falta ver música e voz reais.
- A placa de som é emulada. Falta confirmar no PC a saída analógica, o monitor e os fones Bluetooth.
- Seguem sem ensaio: escala fracionada, segundo monitor e leitor de tela.

## Se aprovar, no PC

1. Volume em Aplicativos e Dispositivos, a 40% e 55%, com música e vídeo reais.
2. Dar play com o painel de Volume já aberto.
3. Alternar entre Volume, Redes e sino, com calma e depressa.

## Tempo

Cerca de 2 h 10 min, das 08:07 às 10:16. Foram três baterias, porque a falha do som com o painel aberto apareceu na revisão do clipe e a correção pediu um pacote novo.

Aguarda a avaliação e a autorização de Fernando antes de publicar.
