# SerraOS · Dock · Progresso com brilho em movimento · Sugestão de Fernando

**30/12/2026 · Verificação do Claude para a direção · Nada foi implementado**

## O pedido

Fernando gostou do progresso da cópia no ícone da Dock e quer melhorá-lo: "se pudesse até colocar uma barruinha correndo dentro dela igual era no windows 7 acho que daria um charme".

Ou seja, uma faixa de brilho que atravessa a parte já preenchida, enquanto a cópia anda. O acabamento da barra pode melhorar junto.

## Resposta curta

**Dá para fazer, sem copiar nem alterar arquivos do Plasma.** É o mesmo caminho das miniaturas da Dock: o Plasma continua informando o progresso, e só o desenho passa a ser nosso. Se faltar alguma peça numa versão nova do Plasma, fica o desenho nativo.

Isto vem da leitura do código e do print. O protótipo na VM ainda precisa confirmar.

## Como é hoje

- **Desenho:** retângulo verde de cantos retos, da altura inteira da Dock, com uma linha mais forte no topo. Ele cresce da esquerda para a direita, por trás do ícone.
- **Cor:** o verde "positivo" do KDE, bem transparente. Não é uma cor do Pure Glass.
- **Avanço:** de 1% em 1%, sem suavização.
- **Várias cópias no mesmo aplicativo:** uma barra só, com a média delas.
- **Número no ícone:** o Plasma também mostra quantas tarefas há. No print ele não aparece porque o Não perturbe estava ligado.

## O que dá para mudar

| Parte | Como | Dificuldade |
|---|---|---|
| Cor, transparência, linha do topo | No estilo da Dock que já é nosso | Baixa |
| Cantos arredondados e margens | Desenho próprio, para ficarem bons também no começo da cópia | Média |
| Brilho em movimento | Só com desenho próprio: o estilo da Dock não aceita animação | Média |
| Avanço suave entre um valor e outro | Junto com o desenho próprio | Baixa |
| Cópia pausada, com o brilho parado | O progresso da Dock não informa a pausa. Os nossos avisos têm acesso às tarefas, e falta confirmar a ligação entre os dois | A verificar |

## Pontos de atenção

1. **O ícone cobre boa parte da barra.** O brilho aparece principalmente em volta dele: na lateral, em cima e embaixo. Passar por cima do ícone chamaria mais atenção, mas atrapalharia a leitura dele.
2. **Custo.** Brilho contínuo faria a Dock ser redesenhada o tempo todo durante a cópia, a até 165 quadros por segundo no PC. Sugiro uma passada curta com pausa entre elas, só enquanto há progresso, e medir o consumo com e sem ela.
3. **Animações desligadas no Plasma:** sem brilho, só a barra.
4. **Começo da cópia:** com pouca largura preenchida, o brilho não tem onde correr. Pode começar a partir de uma largura mínima.
5. **Bolinha, traço e anel** do estado da janela precisam continuar legíveis sobre a barra, nos dois temas.

## Decisões para a direção

1. **Cor:** manter o verde ou usar a cor de destaque da barra de progresso dos avisos? Fernando gostou da barra como ela é e não falou em trocar a cor.
2. **Forma:** altura inteira, como hoje, ou recuada e arredondada, como na ilustração?
3. **Brilho:** duração da passada, pausa entre elas e intensidade.
4. **Pausa:** entra já na primeira versão ou fica para depois?
5. **Momento:** antes ou depois dos controles compartilhados?

## Recomendação

Um piloto pequeno, separado do Piloto 03, que pode ser encerrado como está. Na VM: barra arredondada, avanço suave e duas intensidades de brilho, em claro e escuro, com o custo medido. O brilho precisa ser visto em movimento, então Fernando escolhe por um vídeo curto antes do teste no PC.

## Ilustração

`ilustracao-do-pedido.png` mostra a barra de hoje e três momentos do brilho. Foi feita sobre o print de Fernando, só para explicar a ideia. **Não é captura nem proposta final:** cantos, margens e intensidade ficam com a direção.
