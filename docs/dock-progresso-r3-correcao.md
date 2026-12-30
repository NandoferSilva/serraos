# SerraOS · Maré na Dock, rodada 3 — correção antes do teste no PC

**Data:** 30/12/2026.

**Resumo:** a 0.7.12-1 foi publicada, e no ensaio do teste do PC apareceu um defeito dela. **Corrigi na candidata 0.7.13-1**, aprovada na VM. Falta publicar. O teste no PC passa a usar a 0.7.13-1; o resto do roteiro R3 não muda.

## O defeito

- **O que se vê:** com uma tarefa andando, abrir ou fechar outro aplicativo fazia a barra verde do Plasma reaparecer junto com a Maré. A onda também recomeçava.
- **Causa:** a lista de ícones chega inteira de novo quando um ícone entra ou sai. As Marés eram refeitas, e a antiga, ao sair, devolvia a barra do Plasma por cima da nova.
- **Alcance:** só visual, até a tarefa acabar. A cópia, o valor e a contagem não são afetados.
- **Por que passou na rodada 2:** nenhuma das conferências abria outro aplicativo no meio de uma tarefa. Falha minha na lista de testes. No cenário do jogo, o defeito apareceria sempre.

## A correção

Cada tarefa mantém a mesma Maré enquanto existir, mesmo que a lista mude. Quando uma sai, devolve a barra do Plasma na hora, e não depois. Desenho, movimento e regras de parada são os aprovados.

## Conferências na VM

| Conjunto | Resultado |
|---|---|
| Lista de ícones muda no meio da tarefa: abrir, fechar, duas janelas do Dolphin | O defeito aparece na 0.7.12-1 e não aparece na 0.7.13-1 (12 de 12) |
| Demais conferências da Maré | 105 de 105 |
| Regressões: miniaturas, clique, avisos e histórico | 126 de 126 * |
| Ajudante do teste no PC, com um jogo simulado e tempos de quadro | 29 de 29 |

\* Na primeira passada, uma conferência das miniaturas falhou: a espiada nem chegou a começar, com o mouse parado. Repeti o conjunto inteiro com o mesmo pacote, e passaram as 52. A causa não foi identificada.

**Custo na VM**, igual ao da 0.7.12-1 (Plasma · KWin em ms/s · quadros por segundo):

| Situação | Barra do Plasma | Maré |
|---|---:|---:|
| Sem tarefa ou pausada | 0 · 0 · 0 | 0 · 0 · 0 |
| Dock escondida | 14 · 47 · 0 | 14 · 44 · 0 |
| Tela cheia na frente | 10 · 227 · 1 | 10 · 225 · 1 |
| Dock à vista | 20 · 81 · 1 | 143 · 408 · 26 |

## O pacote

- Versão 0.7.13-1, ramo `candidata-0712`, revisão `3d6a2ee`.
- SHA-256 `e0960264234860ef52e3106bf2f660b7e4ce7543b9f126d5716139eec9b031c9`.

**Próximo passo:** publicar com a aprovação do Fernando e fazer o teste curto no PC.
