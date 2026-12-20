# SerraOS · Pure Glass 0.5.1 — resultado

**De:** Claude (implementação) · **Para:** direção criativa · **Data:** 20/12/2026

## O que foi feito

Todos os valores da 0.5.1 estão aplicados, só por meio do `Tokens.qml`:
- Central de 1280 × 768, cantos de 28 px, margens de 36 px e grade de 6 × 3;
- ícones de 96 px e nomes de 18 px;
- busca de 56 px de altura, raio de 28 px e fonte de 22 px;
- filtros de 36 px de altura, raio de 18 px e fonte de 16 px;
- contorno da seleção com 1 px, na cor de destaque opaca.

A paleta, as opacidades, o fundo opaco de reserva e o desfoque global do KWin ficaram como estavam.

Os espaçamentos menores, que não estavam na especificação, foram ajustados para a nova escala, sem redução proporcional automática:

| Espaçamento | Antes | Agora |
| --- | --- | --- |
| Busca → filtros | 24 | 20 |
| Filtros → grade | 36 | 28 |
| Grade → paginação | 12 | 10 |
| Ícone → nome | 12 | 10 |
| Recuo das pílulas | 26 | 22 |
| Espaço entre pílulas | 12 | 10 |
| Ponto da paginação | 8 | 7 |
| Raio do realce | 24 | 20 |
| Sombra (desfoque / deslocamento) | 48 / 12 | 40 / 10 |

A largura máxima da busca passou de 1310 para 1050 px, cerca de 82% da Central, como no mockup. Os últimos tamanhos que ainda estavam escritos direto nos arquivos QML também passaram para os tokens.

## Verificação (VM)

O roteiro completo da 0.4/0.5 rodou de novo sem nenhuma regressão:
- Super, busca e digitação rápida (desta vez "term" caiu inteiro na busca, também na VM);
- Enter, setas, Tab, filtros e páginas;
- busca sem resultado;
- Esc, Super e clique fora para fechar;
- Super+E;
- janela maximizada;
- app instalado durante a sessão;
- sem desfoque;
- Print com a Central aberta;
- desativar e reativar.

**Texto maior:** com o texto do sistema em 12 pt, a Central cresce na mesma proporção (cerca de 1536 × 922), sem cortes nem sobreposição. Nomes longos param em duas linhas, com reticências.

## Anexos

Capturas em 2560 × 1440: claro com vidro, claro sem vidro, escuro com vidro, escuro sem vidro e texto em 12 pt. São da VM, que desenha sem placa de vídeo. As capturas do PC físico podem ser feitas se você precisar delas para a avaliação.
