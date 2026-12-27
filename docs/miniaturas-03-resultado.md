# Miniaturas da Dock · Rodada 3 · resultado

27 de dezembro de 2026 · só na VM · nada publicado, PC intocado · base: Pure Glass 0.7.2 · Firefox 162.0.2

## Recomendação

**A decisão de design está aplicada e funcionou. Recomendo passar ao teste curto e reversível no PC.**

Com duas janelas do mesmo Firefox, o seletor fica compacto (441 × 174 px), sem comandos, sem capa e sem espaço reservado. Ao voltar a uma janela, os controles reaparecem (225 × 249 px) e comandam a janela que ficou.

**42 de 42** verificações passaram no ensaio principal. Um complemento, com o ajuste final do Tab, passou em **5 de 5**. O ensaio completo não foi repetido depois desse ajuste, que só atua quando o Tab sai do seletor.

## Uma janela, duas e de volta

| Situação no mesmo Firefox | Sem capa | Com capa |
|---|---|---|
| Uma janela com vídeo | Controles, print 01 | Controles, print 05 |
| Vídeo e página comum | Compacto, print 02 | Compacto, print 06 |
| Dois vídeos | Compacto, print 03 | Compacto, print 07 |
| Segunda fechada | Controles de volta, print 04 | Controles de volta, print 08 |

- **Com o seletor aberto:** abrir a segunda janela o torna compacto na hora; fechar traz os controles de volta (prints 09 e 10).
- **Reprodução:** abrir e fechar o seletor não mudou reprodução nem volume.
- **Outra área de trabalho:** a segunda janela continua contando. O seletor mostra uma miniatura só, sem comandos (print 13).
- **Vídeo flutuante:** o Plasma o conta como segunda janela, do mesmo processo. O grupo fica compacto enquanto ele estiver aberto (print 14). É o caso em que Fernando mais pode notar a falta dos controles usando um vídeo só.

## Uso com duas janelas ambíguas

- **Clique e ×:** a imagem traz a janela certa; o × fecha só a dela. Os controles voltam com o seletor ainda aberto (print 11).
- **Tab:** agora percorre as janelas em qualquer seletor, com ou sem mídia, e nunca para num botão escondido. Passando da última, o seletor fecha e o foco segue pela Dock.
- **Esc:** o primeiro fecha; o segundo devolve o teclado ao aplicativo.
- **Pelo topo:** o clique do meio no ícone de mídia retomou o vídeo, e o clique normal abre o tocador (print 20). Ele segue a sessão mais recente.

## Gestos interrompidos

Abri a segunda janela com o botão do mouse ainda apertado:

- **Arraste do volume:** parou em 61%, o valor daquele instante. Continuar arrastando não mudou nenhuma das duas janelas.
- **Botão de pausa:** soltar não pausou ninguém.

## Destino conhecido, sem mudança

- **Haruna:** controles completos na primeira janela; só volume e mudo na segunda (print 16).
- **Dois perfis do Firefox:** controles só sob a janela do vídeo.
- **Grupo misto:** com duas janelas ambíguas e uma conhecida, só a conhecida tem comandos (print 15).
- **Dolphin:** igual.

Não há lista por aplicativo. A regra é uma só: o processo precisa ter uma única janela. Sessão e som são conferidos cada um por si.

## Anterior e próximo que não aparecem

**Acontece na 0.7.2 sem a prova.** Abri o Firefox várias vezes com uma página que oferece os dois comandos:

| | Aberturas válidas | Sem os botões |
|---|---|---|
| 0.7.2, seletor do Plasma | 25 | 2 |
| Com a prova | 19 | 1 |

A amostra é pequena; serve para mostrar que ocorre nos dois, não para comparar taxas. Também ocorreu na abertura dos prints 01 a 04, que não está na tabela.

**A causa tem evidência agora.** O Plasma pergunta ao Firefox o que ele oferece, e a resposta é "nada ainda". O aviso de que os comandos surgiram chega logo depois. Nas três falhas da tabela, ele chegou até 1 ms após a resposta, antes de o Plasma começar a ouvir avisos. O código do Plasma mostra essa ordem. Nas demais aberturas, quase todas com intervalo maior, funcionou. Pausar, tocar e reabrir o seletor não recupera os botões. No seletor do Plasma eles ficam apagados; no nosso, somem (print 21).

**Não apliquei correção.** Uma saída possível, sem temporizador nem mudança global, seria reler esses dois valores uma vez ao abrir o seletor. Fica para decisão da direção.

*Seis aberturas com a prova foram descartadas: o Firefox não abriu na VM. Não descobri a causa; repeti a série, e ela foi completa.*

## Simplificações na prova (0.3.0)

- **Saiu a correção do ícone não fixado.** O ensaio não precisou dela.
- **Saiu o conteúdo do Plasma dentro da nossa moldura.** Há um desenho só, com menos peças internas para acompanhar.
- **Nativo completo** só se faltar uma peça de que B depende. Provoquei de duas formas, e ele assumiu sozinho.
- **Faltando só os módulos de mídia,** B continua, sem comandos. Interpretei assim o roteiro, porque o seletor em si não falhou.

## Limites e observações

- **Não verificado:** desfoque real, sites reais, leitor de tela, outros navegadores e a extensão do KDE para navegadores.
- **Anel de foco na Dock:** passando do seletor, o Tab para no pequeno alto-falante do ícone, e o anel fica estreito e deformado (print 19). O desenho do anel é da 0.7.2; não conferi esse ponto sem a prova. Sugiro anotar para um ajuste futuro da Dock.
- **Tela cheia, 125%, claro e sólido:** conferidos.
- **Repouso:** 0 ms do Plasma e do KWin em 15 s, igual à base. Com o seletor fechado, nenhum fluxo de imagem.

## Volta

Prova removida. Seletor nativo, configuração, fixados, ordem, topo e Dock iguais aos do começo. A VM foi descartada na 0.7.2.

## Menor próximo passo

Teste reversível no PC, com o Firefox de Fernando: uma janela com um site de vídeo, abrir a segunda, fechar, e olhar o desfoque real. Preparo o roteiro com ativação e volta quando a direção liberar.

**Parado aqui para revisão.**

## Imagens (pasta VM, 100%, capturas reais, dados de teste)

01 a 04 sem capa: antes, vídeo e página, dois vídeos, depois · 05 a 08 com capa, na mesma ordem · 09 e 10 seletor aberto enquanto a segunda abre e fecha · 11 depois do × · 12 teclado · 13 outra área de trabalho · 14 vídeo flutuante · 15 grupo misto · 16 Haruna · 17 claro · 18 sólido · 19 Tab depois da última janela · 20 tocador do topo · 21 anterior e próximo ausentes, na base e na prova (montagem)
