# SerraOS · Maré na Dock, rodada 3 — resultado no PC

**Data:** 30/12/2026, no PC de testes do Fernando.

**Resumo:** a Maré passou no PC, na versão **0.7.13-1**. No jogo, custou o mesmo que a barra do Plasma e não mudou os tempos de quadro. Na área de trabalho, o custo extra é pequeno. **Recomendo consolidar.**

O roteiro pedia a 0.7.12-1. Ela foi publicada, mas tinha um defeito visual, corrigido na 0.7.13-1 antes deste teste (ver `SerraOS-Dock-Progresso-R3-correcao.md`). O Fernando aprovou a publicação das duas.

## Pacote e condições

- **0.7.13-1**, revisão testada `3d6a2ee`, SHA-256 `e0960264234860ef52e3106bf2f660b7e4ce7543b9f126d5716139eec9b031c9`. Conteúdo, assinatura e índice do canal conferidos. No PC, 280 arquivos e nenhum alterado, sem pacote de prova.
- Atualizado direto da 0.7.11-1, com sessão nova. A Maré veio ligada sozinha.
- Ryzen 5 5600GT, RX 7600, 2560×1440 a 165 Hz, escala 1, VRR desligado, Plasma e KWin 6.8.4, tema claro, vidro médio, animações no padrão, Dock sempre à vista.
- Ordem das medidas: Plasma, Maré, Maré, Plasma. A troca e os 5 s seguintes ficaram fora da conta.

## Cenário A: Dock à vista, cópia andando (4 trechos de 15 s)

| Trecho | Modo | Plasma (ms/s) | KWin (ms/s) | Placa de vídeo |
|---|---|---:|---:|---:|
| 1 | Barra do Plasma | 17,9 | 80,4 | 5% |
| 2 | Maré | 46,5 | 99,7 | 11% |
| 3 | Maré | 35,9 | 96,4 | 9% |
| 4 | Barra do Plasma | 13,3 | 80,4 | 5% |
| **Média** | **Barra do Plasma** | **15,6** | **80,4** | **5%** |
| **Média** | **Maré** | **41,2** | **98,0** | **10%** |

- **Diferença:** 43 ms de processador por segundo, somando Plasma e KWin. É cerca de 4% de um núcleo, só enquanto há uma tarefa andando com a Dock à vista.
- **Ressalva:** o Fernando mexeu no sistema por engano durante esta parte. Os dois trechos da Maré ficaram acima dos dois do Plasma, então o sentido da diferença se mantém, mas o valor exato é aproximado.

## Cenário B: jogo em tela cheia, a mesma cópia (4 trechos de 20 s)

Jogo: The Division.

| Trecho | Modo | Plasma (ms/s) | KWin (ms/s) | Mediana (ms) | p99 (ms) | Maior (ms) | FPS | Placa |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Barra do Plasma | 45,0 | 91,9 | 6,06 | 6,74 | 8,1 | 165,1 | 79% |
| 2 | Maré | 46,5 | 96,5 | 6,06 | 6,66 | 10,9 | 165,0 | 79% |
| 3 | Maré | 45,0 | 95,5 | 6,07 | 6,81 | 9,2 | 165,0 | 79% |
| 4 | Barra do Plasma | 43,5 | 96,5 | 6,07 | 6,93 | 10,1 | 165,0 | 79% |
| **Média** | **Barra do Plasma** | **44,2** | **94,2** | **6,06** | **6,85** | — | **165,0** | **79%** |
| **Média** | **Maré** | **45,7** | **96,0** | **6,06** | **6,77** | — | **165,0** | **79%** |

- **Leitura:** as diferenças entre os modos são menores que a variação entre trechos do mesmo modo. A Maré não se move por trás do jogo.
- **Limites:** o atalho da medida também abriu o menu da Ubisoft, e o jogo ficou pausado nos quatro trechos. A cena foi igual nos dois modos e a placa seguiu a 79%, mas não é uma medida em movimento. O jogo estava em 165 FPS, a frequência do monitor, com folga na placa.
- **Plasma mais ativo que na área de trabalho:** 44 contra 16 ms/s com a barra nativa. Acontece igual nos dois modos, então não vem da Maré. A causa não foi investigada.
- **De volta à área de trabalho:** só a Maré à vista, no ponto da porcentagem do aviso.

## O que o Fernando viu

| Item | Resultado |
|---|---|
| Água e reflexo fluidos | Sim |
| Pausar: a água para | Sim |
| Continuar: volta sem salto | Sim |
| Animações desligadas: onda e reflexo param | Sim |
| Animações de volta: a água anda de novo | Sim |
| Travada ou engasgo no jogo | Não |
| Controles do jogo | Normais |

**Animações desligadas:** com a Maré ativa, o custo caiu para 16 e 71 ms/s, no nível da barra do Plasma. A falha única da rodada 2 não se repetiu. O valor interno que o Plasma recebeu não foi lido no PC, porque isso depende da sonda da VM.

## Preferências e ocorrências

- Nenhuma mudança de configuração entre o começo e o fim do teste. A Maré ficou ativa, e as animações voltaram ao padrão.
- A comparação de antes e depois da atualização não foi feita no PC: ele já tinha atualizado quando o teste começou. Na VM, da 0.7.11-1 para a 0.7.13-1, nada mudou.
- Nenhuma queda e nenhum aviso da Maré no diário.

## Conclusão

- **Recomendo consolidar a 0.7.13-1 com a Maré ativa.** Não vejo motivo para repetir os testes.
- **Seguem em acompanhamento:** escala fracionada, segundo monitor e contraste medido.
- **Próxima etapa, depois do seu fechamento:** controles compartilhados.
