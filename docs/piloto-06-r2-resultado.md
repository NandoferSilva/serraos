# SerraOS · Piloto 06 · R2 · Proposta B em Telas e Discos

**Resultado: a proposta B está implementada e a bateria completa foi rodada na VM. Uma mudança em relação à prévia precisa do seu parecer: os números 1 e 2 saíram dos desenhos das telas.** Nada foi publicado e nada mudou no PC.

- **Candidata:** `serraos-pure-glass 0.7.17-1`, revisão `7ede952`, ramo `candidata-0717`
- **SHA-256 do pacote ensaiado:** `7b40093fd8d2a7766b190319727477e6b87ccf29a763f75bb3b8202688861204`
- **Bateria final:** 35 VMs com o mesmo pacote, 409 de 415 conferências aprovadas. As 6 restantes estão explicadas em "Bateria"
- **Voltar atrás:** `serraos-pure-glass aparelhos voltar`
- **Tempo:** 3 h 50 min, das 20h56 às 0h45, quase tudo em espera de VM

## A exceção: os números nos desenhos

O roteiro pedia para conferir se cada desenho corresponde ao comando real. A ação corresponde. A identidade do monitor, não:

- O KScreen chama de "integrada" a tela de um notebook. Num computador de mesa, sem tela embutida, ele usa a primeira que registrou.
- Essa ordem não é fixa. Na VM, **o mesmo botão "Usar apenas a tela integrada" deixou ligado um monitor antes de o Plasma recomeçar e o outro depois.**
- Nas Configurações do Sistema, o KDE já usa os números 1 e 2, com outro sentido: 1 é a tela principal.

"Só a 1" poderia, portanto, desligar a tela principal. Mantive a família de desenhos da proposta B e troquei os números por paisagem, seta e ×, que já dizem o que o comando faz.

| Comando do Plasma | Desenho aplicado | Legenda na prévia | Legenda aplicada |
|---|---|---|---|
| Usar apenas tela externa | × e paisagem | Só a 2 | Só externa |
| Usar apenas a tela integrada | paisagem e × | Só a 1 | Só integrada |
| Espelhar telas | duas paisagens, como na prévia | Espelhar | Espelhar |
| Estender para a esquerda | seta à esquerda e paisagem | À esquerda | À esquerda |
| Estender para a direita | paisagem e seta à direita | À direita | À direita |

A ambiguidade de "integrada" é do próprio KScreen e continua nos dois comandos "Só". O painel não tem dado para resolvê-la. Com um monitor só, como no PC de Fernando, ela não aparece.

O desenho só entra quando o código do comando e o símbolo do Plasma concordam. Fora disso, fica o símbolo nativo.

## O que mudou

**Telas** (`1-telas.png`)

- **Uma tela:** monitor ilustrado e orientação no lugar dos cinco botões apagados. A condição é a mesma do Plasma. "Uma tela conectada" só aparece quando o KScreen informa exatamente uma; senão, entra o texto nativo
- **Duas telas:** cinco comandos na ordem original, com dicas e nomes acessíveis nativos. Em 150%, a legenda usa duas linhas
- **Ligar e retirar a segunda tela com o painel aberto:** ele não fecha, a altura se ajusta e o foco do teclado passa para a chave do modo de apresentação

**Discos** (`2-discos.png`)

- **Nome que cabe numa linha:** ação ao lado, como antes
- **Nome que seria cortado:** ele ganha a largura, e a ação desce
- **Remoção recusada:** o motivo ocupa a largura toda, e a ação fica embaixo dele
- **Durante o clique, a montagem e a remoção,** nada muda de lugar
- Ícones de armazenamento, textos e unidades continuam nativos

**Energia:** sem mudança de desenho.

## Conferências dirigidas

- **Comandos das telas:** os cinco foram acionados e conferidos no sistema, um deles pelo teclado
- **Discos:** nome curto, nome longo, recusa com arquivo aberto e remoção segura depois. A outra unidade não mudou
- **Leitura:** 396 medidas nos dois temas e nos quatro níveis de vidro, inclusive sob o ponteiro. Menor valor de texto: 4,65. Menor valor de desenho: 4,76
- **Isolamento:** os outros sete painéis continuam iguais aos da 0.7.16-1. Preferências preservadas
- **Parado:** nenhum custo a mais que o do Plasma

Diferença visual: na prévia, o comando sob o ponteiro mudava de cor. Essa cor chegou a 3,5 de contraste, e troquei por um contorno.

## Bateria

As 6 conferências que falharam na bateria final:

| Caso | O que houve | Situação |
|---|---|---|
| Um som já tocando fica sem a linha de atividade (2 VMs) | O Plasma não informou em que saída o som estava | Causa do caso isolado encontrada. A linha depende desse dado. **Apareceu em 3 de 18 VMs desse ensaio** |
| `aparelhos voltar` não valeu na hora | O aviso de preferência do KDE se perdeu | Raro: 1 em 1.200 trocas num ensaio só para isso |
| Cliques em Silenciar sem efeito | Aconteceu também com os controles nativos | Passou ao repetir |
| Uma leitura de som a mais ao abrir | Durou um instante | Passou ao repetir |
| Bluetooth diferente depois da volta | O item estava realçado sob o ponteiro, já na 0.7.16-1 | Passou ao repetir |

A repetição usou o mesmo código, em um pacote recompilado. Nas baterias anteriores desta rodada, uma conexão Wi-Fi com senha não terminou a tempo e passou depois.

Dois desses casos ficam para a fila, porque já existem na 0.7.16-1:

1. **Linha de atividade:** ver se dá para recuperar a saída do som quando o Plasma não a informa.
2. **Aviso de preferência:** vigiar também o arquivo. Se ocorrer hoje, repetir o comando ou entrar de novo na sessão resolve.

## Limites

- Segunda tela, pendrives, perfis e bateria são virtuais ou simulados. Não houve teste com dois monitores físicos
- Leitor de tela e escala fracionada seguem sem ensaio

## Recomendação

Aprovar a candidata com os desenhos sem números. Depois da autorização de Fernando no chat, publicar este mesmo pacote. No PC, bastam um pendrive de verdade, a troca de perfil de energia e a abertura do painel de telas.
