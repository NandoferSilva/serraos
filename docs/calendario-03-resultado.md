# SerraOS Pure Glass 0.7.2 · Calendário · Rodada 3 · Resultado no PC

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A 0.7.2 está publicada, instalada e aprovada nos testes do Fernando.** Ele autorizou a publicação, atualizou pelo fluxo normal e confirmou todos os itens do roteiro. Não houve regressão, e a volta à 0.7.1 não foi necessária.

## 1 · Conferência no PC

| Item | Resultado |
|---|---|
| **Versão** | Pure Glass 0.7.2 sobre Plasma 6.8.4, tela a 100%, sem cópia de prova do relógio |
| **Ponteiro na hora** | Confirmado, com uma observação na seção 3 |
| **Abertura** | Nítida, centralizada, sem dica por cima e sem realce preso |
| **Outra data** | Seleção preenchida e hoje com contorno (`PC/04`) |
| **Troca com a Central** | Um painel por vez |
| **Reabertura e Esc** | Reabre em hoje, e Esc fecha |
| **Retomada da suspensão** | Hora correta ao voltar, com o vidro na mesma configuração |
| **Preferências** | Nenhuma diferença nos arquivos de configuração comparados. Tema automático, Central e nível de vidro mantidos |
| **Diário** | Nenhum erro do SerraOS na sessão, até o momento das fotos |

O relógio de reserva não tinha entrado em uso até as fotos, feitas antes da suspensão. Como Fernando não notou atraso na volta, não investiguei mais.

## 2 · Vidro na placa de vídeo real

Desfoque do KWin ativo. Comparei Médio e Desativado no tema escuro, no mesmo lugar, sobre um fundo metade escuro e metade claro.

| Luminância no rodapé do cartão, de 0 a 255 | Menor | Maior |
|---|---|---|
| **Médio** (`PC/01`) | 48 | 86 |
| **Desativado** (`PC/02`) | 48 | 48 |

Em Médio, a divisão do fundo atravessa o cartão de forma suave. Em Desativado, ele fica uniforme. O nível voltou ao Médio no final.

## 3 · Observação: o realce da hora quase não aparece em fundo escuro

No papel de parede noturno do Fernando, o fundo ao apontar muda a cor em cerca de 4 níveis de 255 (`PC/05`). Está funcionando, mas é praticamente invisível. O motivo é a cor aprovada para a hora branca: um azul-escuro a 21%, que quase some sobre um céu escuro. No tema claro, o realce é branco a 25% e aparece bem.

**Sugestão:** para a hora branca, usar também um tom claro e discreto, por exemplo branco entre 10% e 14%. Não alterei nada. É uma decisão da direção e pode entrar na próxima rodada, sem bloquear a consolidação.

## 4 · Aviso de saída sem espaço (VM, simulado)

O caso que faltava passou. Com a tela a 200% e texto a 150%, os dois painéis não cabem lado a lado. O calendário fechou e o aviso apareceu sozinho (`VM/01`). Clicar na hora abriu o calendário e recolheu o aviso, com o pedido ainda pendente. Nenhuma saída real foi pedida.

## 5 · Pendente

- **No PC:** calendário em tema claro, que será visto no uso normal com a troca automática.
- **Sem teste:** dois monitores, leitor de tela e atalho global.

## 6 · Recortes

- **`PC/01` e `PC/02`:** vidro Médio e Desativado, com a hora visível.
- **`PC/03` e `PC/04`:** hoje e outra data, no papel de parede em uso.
- **`PC/05`:** ponteiro na hora.
- **`VM/01`:** aviso de saída sem espaço, simulado.

**Do lado técnico, a 0.7.2 está pronta para ser consolidada.** Falta a direção registrar a decisão e responder sobre o realce em fundo escuro.
