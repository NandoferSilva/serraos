# SerraOS · Pure Glass · Piloto 02 · Rodada 4 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · 0.7.9-1 publicada, instalada e aprovada no PC**

## Em resumo

**Os dois testes passaram, e Fernando aprovou os quatro itens: "Pra mim tá tudo certo".** Recomendo registrar a 0.7.9-1 como consolidada e encerrar o Piloto 02.

## Publicação

- Autorizada por Fernando em 29/12, às 16h53. Revisão `4837495`, **o mesmo pacote da R3**, só assinado pela fábrica.
- SHA-256 igual no ensaio, no índice do canal e no arquivo baixado: `1de2e7f339a5b34846215b3f30311b5e9b18ae31b8243a6a8c7f1d5f5f619b12`.
- Assinaturas do pacote e do índice válidas. O teste automático de instalação passou.
- Atualização no PC às 17h07, pelo `pacman`. Só este pacote mudou.

## Os dois testes

| Item | Fernando | Diário do PC |
|---|---|---|
| 1a · Indicador novo já na primeira tecla | OK | Às 17:09:01, 38 s depois de o Plasma iniciar, "65%" na primeira mensagem |
| 1b · Um só, sem o antigo junto | OK | Uma única janela em toda a sessão |
| 2a · "Mudo", alto-falante cortado, barra no nível de antes | OK | Firefox tocando. "Mudo" com 45% guardado, nas duas vezes |
| 2b · Som e nível de volta | OK | 45% ativo, igual ao estado real da saída, nas duas vezes |

A ausência do indicador vista uma vez na VM não apareceu no PC.

## Conferência

| | |
|---|---|
| Versão e integridade | 0.7.9-1, 245 arquivos, nenhum alterado |
| Bandeja, miniaturas e Central | Ativas, sem nova ativação |
| Preferências | Nenhuma diferença. Transparência Média, tema claro, troca automática ligada |
| Leitura do som | Carregada às 17:08:25, sem conflito de `GlobalConfig` |
| Avisos dos indicadores e quedas | Nenhum |

## Som: o aparelho mudou durante o teste

A saída era o receptor USB da Corsair, em 60%, antes da atualização. No fim, era a saída da placa-mãe, em 40%. **Não foi falha:** Fernando estava com o receptor conectado e sem o fone, notou que o som ia para lá e o desconectou.

- **Nível preservado:** a primeira tecla depois do reinício levou a 65%, um passo acima dos 60% de antes. O aparelho em uso naquele instante não foi anotado, então não dá para afirmar que a comparação é no mesmo.
- **Teste do mudo:** começou e terminou em 40%, ativo.
- **40 → 60% da R2:** segue sem causa. Naquela rodada, a Corsair era a saída no começo e no fim.

**Observação para a fila:** o diário não tem nenhum aviso de troca de aparelho. O Plasma não mandou essa mensagem aos indicadores. Pelo código do KDE, isso pode acontecer quando o aparelho é desconectado, porque a saída some por um instante. Não confirmei no PC. Na VM, trocando a saída sem desconectar nada, o nome do aparelho apareceu.

## Situação

- Não houve reversão nem captura, porque nada saiu diferente na tela.
- O registro extra do diário, usado só nesta conferência, já foi desligado.
- Continuam só com evidência da VM: o microfone e a volta à 0.7.8-1.

Aguardo o fechamento antes de avançar para notificações e histórico.
