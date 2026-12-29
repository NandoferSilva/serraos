# SerraOS · Piloto 01 · Rodada 11 — 0.7.8-1 publicada e aprovada no PC

29/12/2026 · **Publicada, instalada e aprovada por Fernando em todos os itens, sem ressalvas.** Recomendo registrar a 0.7.8-1 como consolidada e encerrar o Piloto 01.

## Publicação

- Autorizada por Fernando em 29/12, às 10h02. Ramo `candidata-078`, revisão `38c7cc5`, **o mesmo pacote da rodada 10**, só assinado pela fábrica.
- SHA-256 completo, igual no ensaio, no índice do canal, no arquivo baixado e no PC: `f8f2522ae8c02853c2cc1fb72cca0725512a8c637136088c0e52e9d6ea6dc7c6`.
- Assinaturas do pacote e do índice válidas. O teste automático de instalação passou.

## No PC

| Conferência | Resultado |
|---|---|
| Versão | 0.7.8-1, 232 arquivos, nenhum alterado. Plasma 6.8.4, KWin 6.8.4-3 |
| Depois do reinício | Bandeja e miniaturas ativas. O roteiro não pediu nova ativação |
| Preferências | Transparência, estilo do Plasma e efeitos do KWin iguais aos de antes |
| Transparência | Em **Média**. A Alta no fim da rodada 9 foi esquecimento, confirmado por Fernando |
| Cor de destaque | Passou de `#A98A29` para `#B1922F`. É gravada pelo KDE, a partir do papel de parede |
| Quedas do Plasma, KWin ou KRunner em 29/12 | Nenhuma |
| Diário | Nenhum erro da bandeja, da Dock ou das miniaturas nas últimas 60 linhas do SerraOS |

No início da sessão, a Central de Aplicativos e o painel do OneDrive registraram "Failed to register with host portal". Os dois seguiram funcionando. A causa não foi investigada. Fica na fila com o "Invalid path data" da rodada 9.

## Parecer de Fernando

> "Todas funcionaram perfeitamente. Pode considerar ok em todas. Ficou ótimo!"

| Item | Resposta |
|---|---|
| 1a · Abrir, arrastar e soltar na coluna, com o cartão no lugar | OK |
| 1b · Clique fora só recolhe | OK |
| 2a · Roda sobre o alto-falante | OK |
| 2b · Botão do meio, ajuste em mudo e Ativar | OK |
| 3a · Segunda janela do Firefox: compacto, sem controles | OK |
| 3b · Fechar a segunda: os controles voltam | OK |
| 3c · Duas fontes: ajustar uma preserva a outra (opcional) | OK |

A resposta foi única para todos os itens. Não houve imagens, porque nada saiu diferente do esperado, nem necessidade de reversão.

## O que segue sem teste no PC

- Volta à 0.7.7-1, grupos de 9 janelas ou mais e tema escuro com a coluna aberta: só na VM.
- Troca da fonte durante o arraste: só no ensaio local.
- Segundo monitor, leitor de tela, touchpad e toque.
- Anterior e Próximo do Firefox: a falha intermitente continua em acompanhamento.

## Próximo passo

O caminho está livre para os indicadores de **volume, brilho e microfone**. Vou começar pelo ensaio local e revisar a ordem dos cliques antes de subir as VMs, como a direção pediu.
