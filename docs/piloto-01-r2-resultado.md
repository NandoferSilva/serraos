# SerraOS · Piloto 01 · Rodada 2 — resultado

28/12/2026 · Só na VM (2560×1440, Plasma 6.8.4) · Base 0.7.5-1 · Ramo `piloto-01`, prova 0.2.1 · Nada publicado, nada instalado no PC, nada incorporado à versão estável.

## Em uma linha

Os **quatro níveis** da Central de Aparência agora valem também fora da bandeja, com a mesma força dela. **Desativado é sólido desde a primeira abertura, com o desfoque ligado.** Não foi preciso manter Médio provisório em nenhuma das cinco janelas pedidas.

## A solução

**Como estava.** KRunner é um processo à parte; área pelo atalho, aviso, volume e Tempo são do Plasma. Nenhum lê a nossa preferência: todos leem o *estilo do Plasma*, que só tem duas versões (com e sem desfoque). Por isso ficavam em Médio.

**O que mudou.** Há um estilo por nível: `serraos-dock-escuro` (Médio), `-off`, `-low` e `-high`; o mesmo no claro. O estilo `-off` não tem vidro, só o fundo sólido. Um componente pequeno ouve a preferência que já existe e troca o nome do estilo em uso. Todos os processos do Plasma já recarregam o estilo quando o nome muda, pois é o mesmo caminho da troca claro/escuro.

- Uma preferência só: o nome do estilo é sempre derivado do nível e do tema.
- Sem consulta periódica, sem reiniciar a sessão a cada troca, sem alterar arquivo do KDE nem o efeito do KWin.
- Sem desfoque, o Plasma usa a pasta sólida de cada estilo, como já fazia. A escolha não é reescrita.
- Um estilo escolhido pelo usuário fora do SerraOS é respeitado: nesse caso o componente não mexe. (Está no código; não foi ensaiado.)

**Alternativas descartadas.** Trocar os seletores de imagem dentro do Plasma não alcança o KRunner. Trocar os arquivos dentro do mesmo estilo não avisa os processos abertos. Desligar o desfoque do KWin estava vetado.

## Tabela por superfície

Força do fundo medida na mesma região, longe de texto, borda e sombra, sobre papel branco e preto (1 = sólido).

| Superfície | Processo | Escuro: Des. · Baixo · Médio · Alto | Claro: Des. · Baixo · Médio · Alto | Troca com ela aberta | Primeira abertura após a troca |
|---|---|---|---|---|---|
| KRunner | próprio | 1 · 0,84 · 0,79 · 0,74 | 1 · 0,84 · 0,75 · 0,71 | certa | certa |
| Área pelo atalho | Plasma | 1 · 0,84 · 0,79 · 0,74 | 1 · 0,84 · 0,75 · 0,71 | não se aplica | certa |
| Aviso | Plasma | 1 · 0,84 · 0,79 · 0,74 | 1 · 0,84 · 0,75 · 0,71 | certa | certa |
| Volume na tela | Plasma | 1 · 0,84 · 0,79 · 0,74 | 1 · 0,84 · 0,75 · 0,71 | não se aplica | certa |
| Tempo | Plasma | 1 · 0,84 · 0,79 · 0,74 | 1 · 0,84 · 0,75 · 0,71 | certa | certa |
| Bandeja (referência) | Plasma | 1 · 0,84 · 0,79 · 0,74 | igual ao calendário (rodada 1) | certa | certa |

Em Desativado a cor lida é exatamente a sólida: `#26333F` no escuro, `#F0F4F7` no claro.

**Também acompanha:** o Alt+Tab, que é do KWin. Em Desativado, a cor sólida exata nos dois temas.
**Exceção:** a *dica* dos símbolos do topo usa outra peça do estilo, que a prova não substitui. Continua a do Breeze, com 0,92 de força em qualquer nível.

## Conferências

| Ensaio | Resultado |
|---|---|
| Médio → Desativado → Alto | Certo nas cinco. Com o aviso aberto, a troca aparece cerca de 0,4 s depois do comando, contando a partida do programa que grava a escolha |
| Entrar na sessão com Desativado salvo | Primeira abertura sólida nas cinco e na bandeja. Com Alto salvo, vidro |
| Desfoque some e volta | Sem ele, tudo sólido. Ao voltar: vidro em Alto, sólido em Desativado. Preferência igual nos três momentos |
| Troca claro ↔ escuro com Desativado | O nível continua valendo nos dois sentidos (ver pendência 1) |
| **Ação do aviso** | Um clique em **Abrir**: uma ativação, na pasta de teste certa. Fechar pelo **X**: nenhuma. Com dois avisos, só o clicado abre. Resultado idêntico sem a prova |
| Mídia → Bluetooth → Área → Volume → grade → Mídia | 452 · 276 · 219 · 286 · 175 px, canto parado, desfoque do tamanho da janela em todos os quadros |
| Dois tocadores | Cada ordem chegou só à fonte escolhida |
| Calendário, Central, Dock | Sem mudança; miniaturas em 377 ms (espera de 350 ms mais o desenho); Dock volta com o vidro em 3 de 3 |

As baterias dirigidas terminaram sem falha da prova. As reprovações que restaram eram dos próprios ensaios (clique no símbolo errado, trecho sem a etapa anterior) e estão no registro. A força por nível e a ação do aviso foram medidas na 0.2.0; a 0.2.1 só mudou a altura da grade, abaixo.

## Defeito da rodada 1, encontrado e corrigido

A **grade aberta com a bandeja fechada**, logo depois de outro painel, ficava com a altura desse painel e sobrava espaço vazio (342 px no lugar de 229, a 150%). A rodada 1 só abria a grade vindo de um painel aberto e não viu isso. Agora, a 100%, ela tem 175 px venha de onde vier, inclusive pelo clique na seta; a 150%, 229 px ao abrir depois do Bluetooth.

## Reversão

`serraos-prova-bandeja estado | ativar | voltar` **continuam válidos.**

- `estado` mostra também o estilo em uso.
- `ativar` repetido não muda nada nem troca a cópia do original.
- `voltar` devolveu o tamanho arrastado à mão (432×573), o nome do estilo e o painel nativo. A preferência de transparência fica como o usuário deixou. O KRunner, que não reinicia, também voltou ao nativo.
- **Perfil sem tamanho salvo:** a prova retira os valores, e o arquivo foi lido *antes* de o Plasma iniciar: ausentes. Depois, o próprio Plasma grava 432×432. O controle sem a prova fez o mesmo.

## Texto a 150%

| Rótulo cortado | Conteúdo completo |
|---|---|
| Bluetooth: "Fone de ouvido com mi…" | Inteiro na dica ao passar o mouse e na descrição acessível |
| Grade: "Configurar a previsão do tem…" | Inteiro no nome acessível. A dica mostra a descrição ("Clique para escolher o local…"), **não o nome cortado** |

Para a etapa de controles: a grade nativa não oferece o nome inteiro a quem usa só o mouse.

## Pendências

1. **Troca claro/escuro com uma janela aberta.** O KDE grava primeiro o nome-base (Médio) e o nível volta em seguida. Com um aviso aberto e Desativado escolhido, o vidro Médio apareceu por 0,1 a 0,2 s em três de quatro trocas. Nenhuma abertura posterior foi afetada. Dá para inverter (nome-base sólido), mas aí o breve instante sólido passaria a quem usa Médio. Recomendo aceitar.
2. **Lista "Estilo do Plasma"** das Configurações: deve mostrar um item por nível (oito no total). Na versão definitiva convém dar nomes claros.
3. **Dica dos símbolos** sempre no Breeze: decidir na etapa dos controles compartilhados.
4. **Tempo:** numa única abertura, com a prova já desligada, o painel pediu a cidade, embora a gravação estivesse intacta nas verificações seguintes. Não se repetiu em dez reinícios, cinco sem e cinco com a prova. Fica em observação.
5. **Clique calendário → bandeja:** o clique a mais apareceu de novo, desta vez só *sem* a prova. Comportamento anterior, sem mudança. Fernando informou em 28/12 que isso nunca aconteceu no PC dele: por ora, só foi visto na VM.
6. Gesto de toque: diferença conhecida. Para o PC: fluidez a 165 Hz, controle e fone reais.

## Recomendação

Aprovar a rodada na VM. Na versão definitiva, os oito estilos entram no pacote do sistema e o componente passa a fazer parte do Pure Glass, com a mesma preferência. O próximo passo, se a direção e Fernando concordarem, é decidir se a prova vai ao PC para um teste curto. Avisos, volume na tela e histórico continuam nas suas próprias etapas: aqui mudou só o fundo deles.

## Imagens (pasta `VM`)

01 e 02: Desativado × Médio, escuro e claro · 03: quatro níveis · 04: sem desfoque · 05: ação do aviso · 06: grade corrigida e texto a 150% · 07: regressão · 08: Alt+Tab e dica · 09: depois de `voltar`.
