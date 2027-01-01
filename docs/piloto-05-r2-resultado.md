# SerraOS · Piloto 05 · R2 no PC · Pure Glass 0.7.16-1

**Resultado: as três cenas passaram no PC de Fernando. Recomendo fechar o Piloto 05 e consolidar a 0.7.16-1.** Fernando aprovou o visual e autorizou a publicação em 01/01/2027.

## Identidade do pacote

- `serraos-pure-glass 0.7.16-1`, código da revisão `ae2de36`, publicado no commit `ef2ccd0`
- SHA-256 `6c084bdd6b1ce07cccf455cffb2f8ee59015b1f23f3f945b9e640b579ee0f9fe`, igual no pacote ensaiado, no arquivo do canal, no índice e no arquivo baixado pelo PC
- Assinatura válida da Fábrica SerraOS. No PC, 316 arquivos e nenhum alterado. A 0.7.15-1 continua no canal para a volta

## As três cenas

| Cena | O que foi conferido | Resultado |
|---|---|---|
| Área de transferência | Marca lateral, fundo do ponteiro, anel nas setas | Passou |
| | Buscar, Enter e colar num editor | Passou |
| | Editar e salvar; editar e cancelar; botões inteiros | Passou, na segunda conferência |
| | Janela do atalho, com foco correto | Passou |
| Notificações e status | Leitura dos ícones e nomes, sino sem repetição | Passou |
| | Setas até a última linha, entrar e voltar | Passou |
| | Ícones do topo sem dica com a grade aberta | Passou |
| Volume e pausa | Elisa já tocando ao abrir: linha presente, chave de volume máximo inteira | Passou |
| | Pausar e retomar no Elisa e no Firefox | Passou: a linha some e volta com o som |
| | Elisa em pausa com o Firefox tocando | Passou: as linhas do Firefox e da saída continuam |
| | Tecla de volume: 50% → 45% → 50%, com o indicador nas duas vezes | Passou, na segunda conferência |

**Comportamento na pausa:** nem o Elisa nem o Firefox retiraram o fluxo. Os dois só o marcaram como pausado, que é o sinal usado pela correção.

**Nenhum nome da grade apareceu cortado**, então a dica com o nome inteiro segue conferida só na VM.

## Por que houve uma segunda conferência

- **Edição:** na primeira vez, o ajudante não achou o texto editado. Ele exigia uma frase exata e não registrava o que encontrou. Repeti mostrando o texto: Salvar guardou e Cancelar não mudou nada. A causa da primeira resposta não ficou registrada; o mais provável é que o texto digitado fosse diferente do esperado.
- **Tecla de volume:** a cena foi interrompida antes do fim, com 30% antes da tecla e 50% depois. Repetida, cada toque mudou 5% e mostrou o indicador.

## Estado do PC

- Diário sem avisos dos painéis, nenhuma queda, nenhuma configuração alterada
- Tema, vidro, sino e limite de volume iguais aos do começo
- **Única diferença:** a saída analógica começou em 45% e terminou em 50%. Fernando foi avisado
- Os textos do teste saíram do histórico, e nada pessoal foi registrado

## Não verificado no PC

- Tema escuro: o PC estava no claro. Na VM, os dois temas passaram
- Fones Philips e saída do monitor nesta versão. As três saídas passaram na 0.7.15-1
- `listas voltar` e `linha voltar`, conferidos só na VM
- Leitor de tela, escala fracionada e segundo monitor

## Para revisão posterior, como registrado pelo Chat

- Contraste do nome sobre a miniatura de arquivo no claro
- Espaço da prévia com cinco ações a 150%
- Rolagem pela tecla End
- Ícones iguais na grade e no topo, com o Serra Icons

Da R1, sigo de olho na leitura de som que faltou uma vez numa VM. No PC, a linha apareceu na única abertura testada com o Elisa já tocando.
