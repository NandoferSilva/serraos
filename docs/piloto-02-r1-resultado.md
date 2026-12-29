# SerraOS · Pure Glass · Piloto 02 · Rodada 1 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · prova local e na VM, sobre a 0.7.8-1 publicada · nada publicado, nada alterado no PC**

## Em resumo

**A prova funciona.** Volume, brilho, microfone e os demais avisos usam a janela nativa do Plasma, com o desenho do estudo. Zero e mudo ficam distintos, com o estado real do som.

| | |
|---|---|
| Pacote da prova | `serraos-prova-indicadores 0.1.0`, separado. A 0.7.8-1 fica intacta (232 arquivos íntegros) |
| Revisão | ramo `indicadores-01`, código em `bf9178b` |
| SHA-256 | `b5b84485c76ec56d646f465181264013213d297ca2bd2b0190471a2ad80e1683` |
| Ensaio local | 69 de 69 |
| VM | 143 de 144, em 10 máquinas. A que falta é esperada: o Plasma anota no diário que falta o módulo, no teste que o retira |

## O que a prancha mostra

| Evento | Como ficou |
|---|---|
| Volume | Nível real, 296 × 46 px, raio 17, símbolo em 20 px |
| 0% sem mudo | Alto-falante sem ondas e "0%" |
| Mudo | Símbolo cortado, "Mudo" e o nível guardado atenuado |
| Acima de 100% | Número real e limite do Plasma. Símbolo e número no laranja e no vermelho do Plasma, ajustados para leitura. A amplificação foi ligada só no perfil da VM |
| Brilho | Sol, barra e percentual. Com nome de monitor, o nome vai sobre a barra. Com dois, uma linha para cada, sem percentual único |
| Microfone | Nível real. "Microfone silenciado" e "Microfone ativado" com símbolo |
| Outros | Mensagem e ícone do Plasma. Barra só quando o Plasma manda um valor |

## Decisões para a direção

1. **Símbolo do microfone.** Não existia na família. Desenhei um com o mesmo traço, normal e cortado. Aprovar ou redesenhar.
2. **Descer até zero pela tecla mostra "Mudo".** O próprio KDE silencia o som quando a tecla chega a zero, então é o estado real. "0%" aparece quando o zero vem de outro lugar, sem silenciar. Recomendo manter.
3. **Destaque adaptativo na barra.** Funcionou com o dourado e com o azul. No tema escuro com vidro, os dois clareiam bastante para manter o contraste, como já acontece na Central. Recomendo manter, pela consistência.

## Leitura

| Medido na tela | Pior caso | Meta |
|---|---|---|
| Texto e símbolos | 4,98∶1 (escuro, Alto, sobre branco) | 4,5 |
| Barra contra o trilho | 3,14∶1 (claro, Desativado) | 3 |

- **Casos medidos:** claro e escuro em Médio, Alto e Médio sobre fundo oposto, Baixo, Desativado e sem desfoque.
- **Números de alerta:** 7,2∶1 no escuro Médio. Por conta, o pior caso é 4,6 em fundos comuns e 3,86 com preto ou branco puros atrás, a mesma regra já usada no texto em destaque.
- **Nível atenuado no Mudo:** 2,21∶1 no escuro e 1,94∶1 no claro. Fica abaixo de 3 de propósito, como no estudo. "Mudo" e o símbolo dizem o estado.
- **Texto a 150%:** 100% e as mensagens cabem inteiros.

## Comportamento conferido na VM

- **Sequência rápida:** 29 mensagens alternadas, uma logo após a outra, numa janela só. Nenhum quadro misturou estados. Os estados mais curtos passaram entre dois quadros, mas estão no registro.
- **Tecla segurada:** de 25% a 100%, o número nunca voltou atrás.
- **Foco e clique:** em janela e em tela cheia, o clique no meio do indicador chegou à janela de baixo. O teclado continuou nela.
- **Posição e duração:** as do Plasma. O centro é o mesmo do nativo.
- **Preferência de ocultar:** respeitada, a geral e a só do volume.
- **Troca de aparelho:** o mudo guarda o nível da saída em uso, não o da anterior.
- **Repouso:** 3 e 4 despertares em 30 s com a prova, 4 sem ela. Sem consulta contínua.
- **Falta de peça:** sem o serviço, a janela, o fundo ou o módulo inteiro, o indicador nativo continua. Sem o módulo de som, só zero e mudo voltam ao texto do Plasma.
- **Tela de bloqueio, kernel e modo de jogo:** a prova não instala nada neles.

## De onde vem cada resultado

| Real na VM | Simulado | Depende do PC |
|---|---|---|
| Teclas de volume e mudo, atalhos do microfone e um ajuste de brilho pelo atalho do Plasma. Saídas e microfones virtuais | Nome do monitor, dois monitores, teclado, energia, Bluetooth e tocador: mensagens mandadas direto ao Plasma. O brilho da prancha também | Brilho do Dell e se o nome dele aparece, microfone real, teclas do teclado, RX 7600 a 165 Hz, um jogo em tela cheia |

## Exceções

- **Uma sessão nova sem indicador.** Numa máquina, depois de sair e entrar, as teclas não mostraram nada. Também não mostraram com a prova retirada, no nativo puro. Repeti em três máquinas e passou nas três. A causa não foi confirmada. Vale conferir após reiniciar o PC.
- **Microfone em rajada.** Ao reativar logo depois de um ajuste, em décimos de segundo, pode aparecer o nível no lugar de "Microfone ativado".
- **Suavização das letras.** Às vezes muda entre uma exibição e outra na VM. O nativo faz o mesmo.

## Como desfazer

`serraos-prova-indicadores voltar` devolve o nativo na hora, sem reiniciar o Plasma. Depois, `sudo pacman -R serraos-prova-indicadores`. Na VM, preferências e topo ficaram iguais aos de antes.

## Tempos

| Etapa | Duração |
|---|---|
| Leitura do código do KDE, prova e ensaio local | cerca de 18 min |
| Montagem do pacote | 4 min 37 s |
| Bateria final, 7 máquinas em paralelo | 22 min |
| Primeira bateria, que orientou os ajustes | 16 min |
| Repetição da sessão nova e fotos da prancha | 10 min |

**Por que houve duas baterias:** a primeira media 30 px abaixo do indicador, erro do meu ensaio. Ela também revelou ícones nativos miúdos e uma sobra de 1 px no desfoque, já corrigidos.

## Próximo passo

Aguardo a avaliação antes de seguir para o PC.

## Imagens (pasta `VM`)

01: prancha comparativa em tamanho real · 02: casos e leitura · 03: sequência rápida.
