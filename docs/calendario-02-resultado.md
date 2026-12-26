# SerraOS Pure Glass · Calendário · Rodada 2 · Resultado na VM

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**O calendário está integrado ao Pure Glass e funcionou na VM, sem a cópia de prova.** O pacote de ensaio é o 0.7.2. Ele não foi publicado, e o PC continua na 0.7.1.

## 1 · A janela foi compartilhada?

**O código da janela, o material e as cores são um só para os dois painéis.** Cada painel abre a sua própria janela, e abrir um fecha o outro.

Não usei uma única janela que troca de conteúdo, e não cheguei a testá-la. Foi uma escolha de projeto, por três motivos:

- a Central precisa ficar pronta para o aviso de saída, mesmo com o calendário em uso;
- a Central pode ser retirada do topo, e o calendário precisa continuar funcionando;
- trocar conteúdo, tamanho e posição na mesma janela arrisca justamente o salto e o quadro antigo que o roteiro quer evitar.

## 2 · Verificações

A última passada completa teve 61 verificações, e 60 passaram. A outra comparava pixels e acusou só o tipo de suavização das letras, que já varia entre aberturas do Plasma na própria 0.7.1. Um complemento sobre o cancelamento passou nas 7 verificações.

| Área | Resultado |
|---|---|
| **Posição** | Centro do cartão a no máximo 0,5 px do centro medido da hora, a 44 px do alto. Conferido a 100%, com a tela a 125% e com texto a 150% |
| **Troca com um clique** | Quatro trocas filmadas quadro a quadro, nos dois sentidos. Nenhum quadro mostrou os dois painéis, conteúdo anterior ou salto |
| **Reabertura e Esc** | Reabre em hoje mesmo depois de ter ficado nos anos. Esc recua anos, meses e dias antes de fechar |
| **Clique externo** | Chega uma única vez à janela de destino |
| **Foco** | Ao fechar com Esc, volta para a janela anterior, também quando o calendário foi aberto pelo teclado |
| **Aparência** | Central e Energia iguais às da 0.7.1 nos dois temas, com vidro e sólido |
| **Fuso e retomada** | A hora e o dia acompanham o fuso. A hora estava certa segundos depois da suspensão |
| **Painéis fechados** | Só a atualização da hora, uma vez por minuto |
| **Volta à 0.7.1** | Configuração, topo, popup do Plasma e Central como no começo, sem sobras |

### Saída pendente (simulada)

Um processo de teste imitou o pedido e o aviso do KDE. **Nenhuma saída real foi pedida.**

- O pedido atravessou quatro trocas de painel. O ponto âmbar apareceu com o aviso recolhido (`VM/04`), e "Cancelar saída" funcionou depois delas.
- Com Não perturbe, o aviso apareceu uma vez e não tirou o foco da janela em uso.
- Tela cheia e bloqueio adiaram o aviso, que apareceu uma vez na volta.
- **Aviso chegando com o calendário aberto:** os dois ficam visíveis, sem se cobrir, e o teclado continua no calendário (`VM/05`). Fechar o calendário tiraria o foco de quem o usa. Se faltasse espaço, o calendário fecharia; esse caso está no código, mas não foi testado.

## 3 · Diferenças em relação à prova

- **A hora agora responde ao apontar.** Na 0.7.1 e na prova isso não acontecia, porque a área da dica retinha o ponteiro. O roteiro pede essa resposta, então a corrigi (`VM/06`). O realce some ao abrir e não fica preso. **É a única mudança visível que peço para confirmar.**
- **A dica some na hora.** Antes, ela ficava cerca de 0,2 s por cima do painel ao clicar. Corrigi na hora e no botão da Central.
- **Hora sempre no mesmo pixel.** Em um dos logins, ela apareceu 1 px à esquerda. Corrigi, e ela ficou igual em três reinícios do Plasma.
- **Nitidez ao mudar a escala da tela.** Sem reiniciar o Plasma, o calendário ficava levemente borrado depois da mudança. A janela agora é refeita a cada abertura.

O desenho, as cores e as medidas do calendário não mudaram.

## 4 · Dependência do relógio do Plasma

`org.kde.plasma.clock` está em um único arquivo, `MinutoDoPlasma.qml`, com a explicação do que conferir a cada atualização. **Há também uma reserva:** se esse módulo faltar, a hora passa sozinha para o cronômetro da 0.7.1. Testei na VM retirando o módulo, e a hora e o calendário continuaram funcionando. Na reserva, a hora pode levar até um minuto para se acertar após a suspensão.

## 5 · Como reverter

Reinstalar o pacote 0.7.1 e sair e entrar na sessão. Nenhuma configuração do usuário é alterada, então não há mais nada a desfazer.

## 6 · Pendente

- **No PC, com autorização do Fernando:** vidro com a placa de vídeo real, nitidez no monitor e retomada de uma suspensão real.
- **Sem teste:** dois monitores, leitor de tela e atalho global.

## 7 · Recortes (`VM/`)

- **01 e 02:** calendário com a hora visível, em claro e escuro.
- **03:** seis semanas com texto a 150%.
- **04 e 05:** saída pendente, simulada.
- **06:** a hora sem e com o ponteiro.

**Parei aqui para a revisão.** Se estiver aprovado, o próximo passo é pedir ao Fernando a autorização para publicar a 0.7.2 e conferir no PC.
