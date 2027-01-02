# SerraOS · Piloto 07 · R2 no PC · Pure Glass 0.7.18-1 e clima 0.1.2-1

**Resultado: as três cenas passaram no PC de Fernando. Recomendo fechar o Piloto 07 e consolidar o par.** Fernando autorizou a publicação no chat em 02/01/2027, às 7h24. Sobre o resultado: "Ficou ótimo! Tudo funcionou perfeitamente", com uma observação sobre o contorno, que ele não considera impeditiva.

## Observação de Fernando: o contorno no alto do painel

Dentro da lista, o contorno some ao mexer o mouse. Nos botões do alto do painel, ele continua à vista.

- **Causa, lida no código:** o contorno desses botões também é do SerraOS, mas segue o foco do Qt, que não muda quando o mouse só se move. A regra nova desta versão vale para as listas
- **Alcance:** a mesma regra antiga está nos botões, chaves, barras, abas e opções de todos os painéis da bandeja
- **Proposta:** usar nesses controles a regra que já funciona nas listas. Ainda não foi testada na VM. Pode entrar na próxima manutenção do Tempo, sem esperar a revisão dos ícones do cabeçalho

## Identidade dos pacotes

| Pacote | SHA-256 |
|---|---|
| `serraos-pure-glass 0.7.18-1` | `6f734a73e4f320a38e77336caf3c01cf61f310624dd78c281a4c12a71294ee9c` |
| `serraos-clima 0.1.2-1` | `430fd02df6ffc6a8a98d6cbb79db88cdc4fb2c1d0ce982d07705b8791f7b4cec` |

- Publicação `f6eaa6b`, com os arquivos da execução 53278288272. Os hashes são os mesmos na R1, no canal, no índice e nos arquivos baixados pelo PC
- Assinaturas válidas nos dois pacotes e no índice. A verificação automática do repositório passou de primeira
- No PC, 327 e 7 arquivos, nenhum alterado. Foram os únicos pacotes trocados
- A 0.7.17-1 e o clima 0.1.1-1 continuam no canal para a volta

## As três cenas

| Cena | O que foi conferido | Resultado |
|---|---|---|
| Tempo | Cidade, serra, horário e crédito. Temperatura igual à do topo | Passou |
| | Às 8h09: Agora, 09h, 10h, 11h e 12h | Passou |
| | Clique fora e Esc fecham. Ao reabrir, o mesmo horário de atualização | Passou |
| Cidade e bandeja | Saiu só a nuvem da previsão. Sino, OneDrive e os outros ficaram | Passou |
| | Previsão do Plasma na lista da seta, com a mesma cidade | Passou |
| | Busca "sao jose", setas e Esc. Cidade, dia e noite e tema iguais antes e depois | Passou |
| Teclado | Ponteiro sem contorno e nada marcado ao sair | Passou |
| | Primeiro Tab em Cofres, setas, e o mouse apaga | Passou na lista |
| | Esc e clique fora fecham | Passou |

Os dados chegaram 2 segundos depois de o Plasma abrir. A demora vista na VM não se repetiu.

O print `PC/tempo.png` mostra o painel com dados reais, no tema claro e com vidro Médio. Não vi diferença em relação à VM.

## Estado do PC

- Tema claro com troca automática, vidro Médio, sino sempre à vista, 2560 × 1440 a 165 Hz
- **Mudaram só as duas preferências previstas:** a previsão entrou na lista de escondidos, ao lado do Contatos, que já estava lá, e a marca de que isso já foi feito uma vez
- Cidade, nascer e pôr do sol, som, brilho, energia e tela iguais antes e depois
- Nenhuma queda e nenhum erro no diário

## Só na VM

- Tema escuro, outros níveis de vidro e texto a 150%
- Sem rede, leitura antiga, horas faltando e erro do serviço
- Troca de cidade de verdade e o efeito dela na bandeja
- `tempo voltar` e a volta dos pacotes

Sem prova: recálculo do nascer e do pôr do sol ao trocar de cidade, dois monitores, escala fracionada e leitor de tela.

## Fila da próxima manutenção do Tempo

1. Contorno dos controles ao mexer o mouse
2. Cor do subtítulo da busca, 4,47∶1 no pior fundo
3. Texto do código 45: é nevoeiro e aparece como "névoa seca"

**Tempo:** cerca de 40 min de publicação, conferência do canal e dois ensaios do ajudante na VM, e 15 min no PC.
