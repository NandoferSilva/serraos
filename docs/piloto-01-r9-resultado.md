# SerraOS · Piloto 01 · Rodada 9 — 0.7.7-1 publicada e conferida no PC

29/12/2026 · **Publicada, instalada e aprovada no funcionamento.** Fernando pede um ajuste na miniatura: **tirar o controle de volume**. Por isso, ainda não registrar como consolidada.

## Publicação

- Autorizada por Fernando em 29/12, às 6h34. Ramo `candidata-077`, revisão `45f0ce3`, **o mesmo pacote da rodada 8**, só assinado pela fábrica.
- SHA-256 completo, igual no ensaio, no índice do canal, no arquivo baixado e no PC: `3a38fcc6b5e74b0806c25af0938ab6be609b4c28f7553e1439ab0de484c8efb0`.
- Assinaturas do pacote e do índice válidas. O teste automático de instalação passou.

## No PC

| Conferência | Resultado |
|---|---|
| Versão | 0.7.7-1, 231 arquivos, nenhum alterado. Plasma 6.8.4, KWin 6.8.4-3 |
| Bandeja | Continuou ligada depois da atualização. O roteiro não pediu nova ativação |
| Quedas do Plasma, KWin ou KRunner em 29/12 | Nenhuma |
| Diário | Nenhum erro da bandeja, da Dock ou das miniaturas nas últimas 60 linhas do SerraOS. A Central de Aplicativos registrou "Invalid path data" ao abrir, e abriu normalmente. A causa não foi investigada |
| Estilo do Plasma e efeitos do KWin | Iguais aos de antes |
| Transparência | Estava em Média. Ficou em **Alta** no fim do teste |
| Cor de destaque | Passou de `#A5892C` para `#A98A29`. Ela é gravada pelo KDE, a partir do papel de parede |

| Item | Resposta de Fernando |
|---|---|
| 1a · Miniatura, pausar, retomar e volume | "O tamanho ficou ótimo". **Ressalva no volume**, abaixo |
| 1b · Duas janelas, passagem entre imagens e volta dos controles | OK |
| 2a · Botão redondo nos dois estados | OK |
| 2b · Repetir ou Aleatório, ligado e desligado | OK |
| 3a · Conectar no escuro, em Alta, sobre janela branca | OK |
| 3b · Dia atual no calendário | OK |
| 3c · Volta às preferências | OK |

"Quanto ao funcionamento, tudo funcionou perfeitamente." Nada pede reversão, e o PC fica na 0.7.7-1.

Os prints mostram Anterior e Próximo no YouTube. Na outra captura havia só a pausa, e não verifiquei o que o Firefox ofereceu ali.

## O pedido: miniatura sem volume

> "Não gostei do volume tomando conta de boa parte da janela, pois ele é algo que uso muito pouco. (…) Sugiro removermos o controle de volume."

A medida nos prints dele confirma (PC/01). O volume é a peça mais larga da linha:

| Controles disponíveis | Parte da linha ocupada pelo volume |
|---|---|
| Anterior, pausa e próximo | Cerca de 60% |
| Só pausa | Cerca de 85% |

Duas formas de fazer, em **simulação** sobre os prints (Simulacao/01). Nas duas, o cartão continua com 302 × 249 e a imagem com 272 × 153, e o botão de reproduzir fica no centro.

- **A · Sem volume nem silenciar.** Só anterior, reproduzir ou pausar e próximo. **É a que eu recomendo:** responde ao pedido e deixa a linha limpa.
- **B · Sem a barra, com o botão de silenciar à direita.** Mantém o mudo a um clique, mas deixa a linha assimétrica.

**O que muda com A**

- O volume por aplicativo continua no painel Volume da bandeja. Silenciar continua também no menu do botão direito da Dock.
- Um programa que só ofereça som, sem reproduzir ou pausar, passa a ter a miniatura compacta.
- A miniatura deixa de mostrar que o programa está mudo. Fernando já tinha aceitado isso no ícone da Dock.
- Com 9 janelas ou mais, sobra uma linha de controles em vez de duas, e o cartão fica mais baixo.
- A dúvida sobre a precisão da trilha de 99 px deixa de existir.

## O que ficou sem teste no PC

Volta à 0.7.6-1, virada automática de tema com painel aberto, grupos de 9 janelas ou mais, segundo monitor, leitor de tela e toque.

## Recomendação

Manter a 0.7.7-1 em uso e preparar a **0.7.8** na VM só com essa mudança, na forma que Fernando escolher. O ensaio pode ser curto: a bateria de mídia da Dock, a forma larga, a volta à 0.7.7-1 e as baterias de publicação da Dock. Cor, Mídia e bandeja não são tocadas. Os indicadores de volume, brilho e microfone podem vir em seguida.

## Imagens

`PC/01`: a linha de controles nos dois casos, em tamanho real. `Simulacao/01`: hoje, A e B. O conteúdo das páginas foi borrado e o título, trocado.
