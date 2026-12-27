# Miniaturas da Dock · Rodada 2 · resultado

27 de dezembro de 2026 · só na VM · nada publicado, PC intocado · base: Pure Glass 0.7.2

## Recomendação

**Aprovar os controles por janela do Estudo 03, com uma regra: eles só aparecem quando o aplicativo dá certeza de qual janela está tocando.** Funcionaram na Dock real, com o visual aprovado: 441 × 249 px com mídia e 441 × 174 px sem.

**O que Fernando vai perceber:** com **uma** janela do Firefox, os controles ficam embaixo dela. Com **duas janelas do mesmo Firefox**, não: o navegador expõe uma sessão só, a mais recente, e o Plasma não informa de que janela ela é. Na prova, esse grupo ficou com o conteúdo do Plasma dentro da nossa moldura, como o roteiro autoriza. **Fernando já escolheu outra saída: o visual B, sem controles** (ver o fim do relatório).

**Limite importante desse caso:** com duas janelas do Firefox, o próprio Plasma muitas vezes não mostra controle nenhum. Isso já é assim hoje, na 0.7.2 (detalhes em "O que o Plasma faz sozinho").

## Por aplicativo

| App e cenário | Plasma original | Pausa e retomada | Anterior e próximo | Volume e mudo | Solução demonstrada e limite |
|---|---|---|---|---|---|
| Firefox · uma janela | Controles na janela | Por janela | Por janela | Por janela | Estudo 03. Com duas abas tocando, a pausa atinge a aba mais recente, e o volume, as duas |
| Firefox · uma mídia em duas janelas | Controles só se a página envia capa e a janela dela é a primeira | Compartilhado | Compartilhado | Compartilhado | Conteúdo do Plasma na moldura |
| Firefox · duas mídias simultâneas | Igual à linha acima; seguem a sessão mais recente | Compartilhado: só a sessão mais recente | Compartilhado | Compartilhado: mudar um lado mudou os dois | Conteúdo do Plasma na moldura |
| Firefox em dois perfis · duas mídias | Não verificado com clique | Por janela | Por janela (ver ressalva) | Por janela | Estudo 03 completo. É a prova da separação, não o uso comum |
| Haruna · uma janela, com lista | Controles na janela | Por janela | Por janela, conferido na lista | Por janela | Estudo 03 |
| Haruna · duas janelas | Não verificado com clique | Só a primeira | Só a primeira | Por janela | A segunda janela não expõe sessão: mostra só volume e mudo |
| Dolphin · sem mídia | Sem controles | Indisponível | Indisponível | Indisponível | Seletor da rodada 1, sem mudança |

Não extrapolar para Chrome, Edge ou aplicativos da web: não foram testados.

## Como o vínculo é decidido

O sistema informa o **processo** dono de cada sessão e de cada som, nunca a janela. A regra da prova:

1. O processo tem **uma única janela** e **no máximo uma sessão**: o vínculo é certo. Controles embaixo dela.
2. O processo tem mais de uma janela: ambíguo. O grupo inteiro usa o conteúdo do Plasma.
3. Som ou sessão sem janela conhecida: também usa o Plasma.

Título, nome do aplicativo, foco e ordem não entram na decisão. Dois títulos iguais ("Poente" e "Poente") não confundiram os controles. A contagem considera janelas de outras áreas de trabalho.

Cada botão fica preso à sessão dele. Se a sessão acaba, o botão some com ela; o comando não passa para outra janela. O grupo é reavaliado quando algo abre ou fecha, sem consulta periódica.

**Consequência a conhecer:** uma segunda janela do mesmo processo, como a de vídeo flutuante do Firefox, deve levar o grupo ao conteúdo do Plasma. É o que a regra prevê; não testei esse caso.

## O que o Plasma faz sozinho (0.7.2, sem a prova)

Com duas janelas do mesmo Firefox:

- **Vídeo sem capa:** nenhum controle aparece (print 01).
- **Vídeo com capa, na primeira janela:** os controles aparecem, e a capa cobre a miniatura (print 02).
- **Vídeo com capa, na segunda janela:** a área é cortada, e os controles ficam fora dela (print 03).
- **Volume:** é do aplicativo inteiro. Mudar embaixo de "Oceano" levou "Oceano" e "Poente" a 48%.

São limitações herdadas. A moldura não as corrige nem piora.

## Pendências da rodada 1, resolvidas

- **Falta de uma peça interna:** provocada de duas formas, uma propriedade ausente e uma janela de dicas diferente. O seletor nativo assumiu sozinho, um só, sem moldura, igual ao original (print 16). Sem os módulos de mídia, o Dolphin fica igual, e o Haruna usa os controles do Plasma.
- **Imagem ao vivo:** três instantes, com B em 84,5, 87,1 e 88,8 s, sem cruzar o fim do clipe. A imagem de B mudou a cada um; a de A, pausada de propósito, ficou igual (print 17).

## Ensaio

Último ensaio: **44 de 45** verificações passaram.

- **A que falhou:** numa das aberturas do Firefox, "anterior" e "próximo" não apareceram, embora o navegador os oferecesse (print 18). Os mesmos comandos passaram nos dois ensaios anteriores. A leitura do código do Plasma aponta a causa: ele só começa a ouvir mudanças do tocador depois da primeira leitura, e o que muda nesse intervalo se perde. É anterior à prova. Pausa e volume não foram afetados.
- **Independência:** com B em foco, pausar A parou só A, e o inverso também. Volumes de 30% e 70% ao mesmo tempo; mudo só em B, com o volume restaurado ao tirar.
- **Outro aplicativo tocando:** o Haruna seguiu tocando enquanto eu pausava o Firefox.
- **Minimizar e fechar:** pausar uma janela minimizada não a restaura. O × fecha só aquela, e a que sobra mantém os próprios controles.
- **Seletor aberto:** clicar ou arrastar nos controles não ativa a janela nem fecha o seletor, mesmo com o ponteiro saindo do cartão durante o arraste.
- **Teclado:** Tab percorre janela e controles, Enter aciona, e as setas mudam só o volume escolhido. Esc fecha.
- **Escala e tela cheia:** a 125% continua centralizado, com os controles. Em tela cheia nada aparece por cima.
- **Repouso:** 0 ms de processamento do Plasma e do KWin em 15 s, como na base. Ao fechar, os fluxos de imagem vão a zero, e o som continua.

**Não verificado:** leitor de tela, desfoque real (depende da placa de vídeo), Bluetooth, sites reais e a extensão do KDE para navegadores.

## Dependências internas a mais

Além das da rodada 1, B passa a usar módulos **privados** do Plasma: o de tocadores (`org.kde.plasma.private.mpris`) e o componente de som do próprio gerenciador de tarefas. Ficam num arquivo separado. Se faltarem, só os controles por janela deixam de existir.

A correção do ícone recém-aberto na Dock ainda está na prova B, separada desta mudança. O defeito não aconteceu no PC de Fernando.

## Volta

Prova removida. Seletor nativo, configuração, fixados, ordem, topo e Dock iguais aos do começo. A VM foi descartada na 0.7.2.

## Respostas de Fernando (27/12) e menor próximo passo

**1. Duas janelas do mesmo Firefox: visual B, sem controles.** Fernando prefere o nosso visual uniforme ao conteúdo do Plasma na moldura. O que se perde é a pausa nos casos em que o Plasma a mostraria ali; ela continua no indicador de mídia do topo. **Esta mudança ainda não foi feita nem ensaiada:** os prints 11 e 12 mostram o comportamento anterior à decisão. Peço o parecer da direção, porque o roteiro da rodada 2 preferia o conteúdo nativo quando houvesse perda de comandos.

**2. Ícone recém-aberto na Dock: não acontece no PC.** Fernando testou todos os cantos do ícone: o realce e a miniatura apareceram normalmente. O defeito fica registrado como visto só na VM. Retiro a proposta de levar a correção à próxima atualização e sugiro tirá-la também da prova.

**Próximo passo, se aprovado:** ajustar a prova conforme a resposta 1, ensaiar esse caso na VM e só então fazer um teste curto e reversível no PC, com o Firefox em uma e em duas janelas, para ver o desfoque real e sites de verdade.

**Parado aqui para revisão.**

## Imagens (pasta VM, 100%, capturas reais da Dock, dados de teste)

01 a 03 Plasma original · 04 a 10 B, com dois perfis do Firefox · 11 e 12 um Firefox com duas janelas, conteúdo do Plasma na moldura (na 11, o recorte tira uns 13 px do alto) · 13 e 14 Haruna · 15 teclado · 16 falta interna simulada · 17 três instantes (montagem) · 18 duas aberturas do Firefox, com e sem anterior e próximo (montagem)
