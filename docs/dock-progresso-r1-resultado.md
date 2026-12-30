# SerraOS · Pure Glass · Progresso na Dock · Rodada 1 · Resultado

**30/12/2026 · Retorno do Claude para a direção e Fernando · Só na VM · Nada publicado nem instalado no PC**

## Em resumo

**B · Maré em jade é viável, com as ondas e o reflexo.** A alternativa A não foi necessária. Nenhum arquivo do Plasma ou da 0.7.11-1 foi alterado, e a prova sai sem deixar rastro.

- Na versão final, 58 de 58 verificações passaram em três VMs, sem quedas do Plasma ou do KWin.
- **O que falta decidir:** se Fernando aprova o movimento no vídeo. **O que falta medir:** o custo no PC, porque a VM desenha tudo pelo processador.

## Para Fernando avaliar

`SerraOS-Dock-Progresso-VM.mp4`, 46 segundos em tempo real, com uma cópia de verdade pelo Dolphin nos dois temas. Embaixo, a Dock em tamanho real. Em cima, o detalhe ampliado 5 vezes. Inclui começo, reflexos, pausa, retomada e fim.

## A solução

| | |
|---|---|
| Desenho | Um só, calculado pela placa de vídeo, no lugar da barra verde: sobre o fundo da Dock e atrás do ícone |
| Fidelidade | Cores, onda, linha d'água e reflexo usam as contas do HTML. Comparado com ele, ampliado 4 vezes, em cinco níveis e nos dois temas, sem diferença visível relevante |
| Medidas | 60 × 52 px, raio 13, a 3 px do alto. Os 9 px de baixo ficam livres para os indicadores. Acompanha o tamanho da Dock |
| Máscara SVG | Não foi necessária |
| Fonte do progresso | O valor que o Plasma já manda para a Dock, inclusive a média, a contagem e a hora de mostrar |
| Fonte da pausa e do fim | A lista de tarefas que o Plasma mantém para os avisos, lida só enquanto há progresso na tela, sem consulta periódica |
| Se faltar uma peça | Fica a barra do Plasma, com um aviso no diário |

**Sobre a pausa.** O vínculo é o identificador do aplicativo que o próprio Plasma usa para somar as tarefas. A pausa só é aceita quando todas estão paradas e a média calculada bate com a da Dock. Sem essa certeza, o movimento dura 4,5 s depois de cada avanço e repousa.

## O que foi ensaiado

| Situação | Resultado |
|---|---|
| Cópia do Dolphin, nos dois temas | Começo, metade, pausa pelo aviso, retomada e fim corretos |
| Pausa | Tudo parado, e nenhum redesenho da Dock |
| Duas tarefas | 60% e 20% deram 40%, e o nível desceu até lá |
| Pausa parcial | O movimento segue. Com as duas pausadas, repousa |
| Cancelamento | Uma: fica o valor da outra. A última: some de onde está, sem completar |
| Programa que informa o progresso por outra via | Mesma água, sem afirmar o estado, com repouso depois do último avanço |
| Não perturbe | A contagem some com ele ligado e volta sem ele, como no Plasma. A água continua |
| Ponteiro, miniaturas e clique | Funcionam como antes |
| Indicadores | Legíveis em segundo plano, com o aplicativo ativo e com o ponteiro, por inspeção das capturas |
| Dock escondida | Nenhum redesenho. Ao aparecer, volta com o valor certo |
| Animações desligadas | Só o nível, sem movimento |
| Desligar no meio de uma tarefa | A barra do Plasma volta na hora |
| Retirar o pacote | Dock idêntica à do começo, arquivos íntegros e nenhuma preferência alterada |

A pausa parcial, a média e o cancelamento usaram tarefas de teste enviadas pelo serviço do Plasma, para comandar cada valor com exatidão. Uma das cenas juntou uma delas com a cópia real.

## Custo na VM

Mesma tarefa, 1% por segundo, três medidas de 20 s para cada modo, fora da gravação. Os valores são as medianas.

| Modo | Plasma, ms/s | KWin, ms/s | Quadros da Dock por segundo |
|---|---|---|---|
| Barra do Plasma | 14 | 53 | 1 |
| Maré parada | 14 | 47 | 1 |
| **Maré, como na prova** | **113** | **285** | **25** |
| Maré, sempre a 30 quadros | 144 | 446 | 31 |
| Ligada, sem tarefa | 0 | 0 | 0 |

"ms/s" são milissegundos de processador por segundo.

- **O preenchimento não pesa. O que custa é o movimento,** e só durante a tarefa.
- **Já reduzi a frequência:** 30 quadros por segundo com o reflexo ou o nível em movimento, e 20 quando só a onda anda. A onda avança menos de 1 px por quadro.
- **O número da VM é alto porque ela não tem placa de vídeo.** Ele não prevê o PC nem um jogo a 165 Hz.
- **Se pesar no PC,** o próximo passo é encurtar o movimento, com pausas entre os períodos de onda.

## O que apareceu no caminho

1. **Tela cheia.** O KWin continua pedindo quadros à Dock mesmo coberta por uma janela em tela cheia, e a água se movia sem ninguém ver. Agora para. Restam os mesmos redesenhos da barra do Plasma.
2. **Desligar no meio de uma tarefa** deixava a Dock sem barra nenhuma. Corrigido.

## Observações de desenho

- **O reflexo aparece menos no tema claro.** Na faixa ao lado do ícone, a luz subiu de 176 para 194 no claro e de 111 para 146 no escuro, numa escala até 255. A força é a do HTML. Se Fernando achar discreto, dá para reforçar só no claro.
- **O ícone cobre o centro da água.** Ondas e reflexo se veem nas laterais, no alto e na borda de baixo.
- **A contagem do Plasma cobre o canto superior direito** da água quando está visível.

## Versão e volta

| | |
|---|---|
| Prova | `serraos-prova-mare` 0.1.3, ramo `mare-01`, revisão `7b5b5af` |
| SHA-256 | `66c83c74c5cf34f786aa621862f1e61a7eb0547af83a20cc4dc1fb3c04e7d08c` |
| Base | Pure Glass 0.7.11-1, Plasma 6.8.4, 2560 × 1440 a 100% |
| Volta | `serraos-prova-mare voltar` e a retirada do pacote |

O custo e o vídeo são da 0.1.2. A 0.1.3 só eliminou um redesenho repetido quando não há movimento.

## Ainda sem teste

Placa de vídeo real, jogo, escala fracionada, segundo monitor e contraste medido. A leitura dos indicadores foi conferida só pelas capturas.

## Recomendação

Se Fernando aprovar o vídeo, integrar a Maré na próxima candidata e medir o custo no PC, incluindo uma cópia com jogo em tela cheia. A integração é pequena: a Dock já localiza as mesmas tarefas para as miniaturas.

**Perguntas para a direção:** o reflexo do tema claro fica como está? A integração vem antes dos controles compartilhados ou junto deles?

## Tempo

| Etapa | Duração |
|---|---|
| Estudo, prova e ensaio local | 13 min |
| Quatro passadas na VM, com as correções | 1 h 34 min |

A primeira passada já mostrou a Maré funcionando. As outras corrigiram os dois pontos acima, o ensaio e a gravação.

**Evidências** em `SerraOS-Dock-Progresso-R1-Evidencias.zip`, pasta VM: 1 · uma passagem do reflexo nos dois temas · 2 · começo, pausa, ponteiro e Não perturbe.
