# SerraOS · Piloto 01 · Rodada 5 — cor de destaque e bandeja no PC

28/12/2026 · Pure Glass 0.7.5.1 de ensaio com a bandeja 0.3.0, sobre a base 0.7.5-1 · Tom A · **Os oito itens aprovados por Fernando** · Prova já removida · Nada publicado

## Resultado

A cor de destaque funcionou no PC, inclusive na primeira troca pelas Configurações do Sistema, que a VM não tinha exercitado. O tom A foi aprovado nos dois temas. O PC voltou à 0.7.5-1 com os arquivos idênticos. Fica um ponto: **as janelas que ainda são do KDE usam a cor sem o nosso ajuste**, e Fernando percebeu a diferença.

## Teste de Fernando

| Item | Resultado |
|---|---|
| 1a · Tema claro: Central, Mídia e calendário coerentes; dourado | OK |
| 1b · Tema escuro: os três de novo | OK |
| 1c · Calendário: hoje e data escolhida se distinguem | OK |
| 2a · Trocar a cor pelas Configurações: aparece na primeira abertura | OK |
| 2b · Miniatura com vídeo segue a cor; indicadores da Dock iguais | OK |
| 2c · Voltar à origem anterior | OK |
| 3a · Vidro Alto com janela clara atrás: ler e ajustar | OK |
| 3b · Vidro Alto com janela escura atrás | OK |

> "Tudo funcionou bem e as cores alteraram em todo o sistema. Porém eu notei que somente nas janelas que você pediu a cor estava "otimizada", em outras janelas estava diferente, mas acho que é porque elas ainda não estão totalmente customizadas, como a tela de redes e a de brilho do monitor. Esse é meu único ponto."

(Citação com a grafia corrigida.) Nenhum print foi enviado; o roteiro só os pedia em caso de dúvida.

## O ponto de Fernando

A leitura dele está certa. Redes e Brilho são miniaplicativos nativos: recebem a mesma cor, mas a desenham do jeito do KDE, sem o ajuste de luminosidade. O mesmo vale para Volume e Bluetooth.

Contas para as duas cores que passaram pelo PC, com vidro Médio (não são medidas de tela):

| Cor do sistema | Tema | Pura, contra o vidro | Tom dos nossos painéis | Contra o vidro |
|---|---|---|---|---|
| `#A98A29`, do papel de parede | claro | 1,89∶1 | `#745F1C` | 3,53∶1 |
| `#A98A29` | escuro | 1,94∶1 | `#DFC77B` | 3,85∶1 |
| `#00D3B8`, a do teste | claro | 1,09∶1 | `#006D5F` | 3,57∶1 |
| `#00D3B8` | escuro | 3,37∶1 | `#00E1C4` | 3,85∶1 |

Pior caso na faixa comum de fundos. Com uma cor viva no tema claro a distância é grande, por isso a diferença salta aos olhos. É o que a etapa de controles compartilhados (opção C) precisa resolver. **Sugestão:** pôr Redes, Brilho, Volume e Bluetooth como os quatro alvos dela. Ainda não sei se dá para levar o nosso tom aos controles nativos sem substituí-los; essa seria a primeira pergunta técnica da etapa.

## Volta à base

| Conferência | Resultado |
|---|---|
| Pure Glass 0.7.5-1 | De volta, arquivo por arquivo |
| Tema, troca automática, vidro, origem da cor e estilo | Iguais aos do começo |
| Tamanho da bandeja | 432 × 432 antes e depois |
| Sobras, quedas e avisos no diário | Nenhum |
| Configurações | Uma linha nova: `LastUsedCustomAccentColor=0,211,184` |

Essa linha é do KDE: ele guarda a última cor escolhida à mão, para oferecê-la de novo. Não muda nada na tela e pode ficar.

**Ambiente:** Plasma 6.8.4, KWin 6.8.4-2, Qt 6.12.1, Firefox 162.0.1, Wayland, 2560 × 1440 a 165 Hz, escala 1. Prova feita entre 18h07 e 18h16.

## Antes do PC, na VM

Os pacotes foram os mesmos arquivos da rodada 4, sem nova montagem. Ensaiei só o que faltava: a entrada e a volta do par. Foram 32 conferências sem falha, com a volta normal, a de uma instalação interrompida (só a cor instalada) e a de emergência. Nas três, os arquivos da 0.7.5-1 voltaram idênticos.

## Ficou sem teste no PC

- Troca de tema com um aviso aberto em Desativado: continua a piscada de 0,2 a 0,3 s medida na VM.
- Aviso de saída com o símbolo reforçado: só simulado na VM.
- Troca automática de tema com a prova ligada: só na VM.

## Antes de consolidar

1. Rever o texto em destaque (3,57∶1, na conta) e a barra contra o trilho (2,69∶1, medida) com preto e branco puros atrás. Fernando leu tudo no teste 3, então é refinamento, não bloqueio.
2. Decidir se a cor e a bandeja são publicadas já ou só junto dos controles compartilhados. **Eu recomendo integrar e publicar as duas primeiro**, depois do item 1. Já estão provadas, e a etapa C fica menor e mais fácil de desfazer. O custo é conviver por um tempo com a diferença que Fernando apontou. A publicação continua dependendo do sim dele.

## Parecer sobre tempo e qualidade

**Medido** nos registros do GitHub: 133 ensaios em VM (miniaturas e Piloto 01).

| Rodada do piloto | Do primeiro ao último ensaio | Baterias |
|---|---|---|
| 1 | 3h04 | 9 |
| 2 | 1h05 | 3 |
| 3 (só o ajudante do PC) | 14 min | 1 |
| 4 | 2h58 | 5 |
| 5 (só a entrada e a volta do par) | 17 min | 1 |

Onde o tempo ficou na rodada 4, nos 175 min somados das baterias:

- **Leitura de contraste:** de 26 a 30 min, enquanto as outras cinco VMs terminam o ensaio em até 14. É ela que define a espera. São 4,7 min de preparo e 24,4 de leitura, metade em cada tema.
- **Baterias completas antes de a revisão estar firme:** as duas primeiras (25 e 34 min) mostraram defeitos visíveis já na primeira cena: a cor do ensaio não entrava e os preenchimentos saíam transparentes.
- **Refazer os estados:** 22 min.
- **Montar o pacote:** de 4 a 7 min por bateria.

**Correção ao relatório da rodada 4.** Eu escrevi que interrompi uma máquina lenta. A VM não era lenta: a instalação das ferramentas do servidor levou 36 min, contra 0,3 na mediana. O ensaio em si estava em 12 min, quando costuma levar 13. Interrompi quase no fim. Em 133 ensaios, essa etapa passou de 5 min cinco vezes.

**O que eu tentaria primeiro: dividir a leitura de contraste em duas VMs, uma por tema.** Ganho estimado de 12 min por bateria completa, de 37 para cerca de 25. As mesmas 74 cenas continuam medidas, então a cobertura não muda. Se funcionar, a segunda seria uma **entrada curta**: uma VM, uma cena por tema com pixels medidos, antes da bateria completa. Na rodada 4 ela teria pego os dois defeitos em uns 15 min (estimativa).

**Como manter a detecção.** A medição de pixels fica obrigatória e passa a vir primeiro. O diário continua, mas não substitui a tela.

**Como evitar a repetição.** Só interromper olhando a etapa e o último registro, nunca o relógio total. Se uma VM falhar, refazer só ela, com os mesmos pacotes. A instalação das ferramentas já ganhou limite de tempo e nova tentativa no ensaio desta rodada.

**Sobre os roteiros.** O da rodada 4 pediu frentes que valeram a pena, como o estilo externo e a troca automática. Dois ajustes ajudariam mais que encurtar:

1. **Decidir o visual antes da bateria.** A escolha entre os tons A e B veio depois dos ensaios completos. Uma prancha simulada no começo resolveria com menos risco de refazer tudo.
2. **Separar meta de limite aceitável.** 4,5∶1 sobre preto e branco puros apagava a cor. Dizer de saída o que pode ceder evita uma rodada de regra.

O formato da rodada 5, com o que observar por teste e o que reaproveitar, já vai nessa direção. **Não medido:** o meu tempo de escrita e análise entre ensaios e o tempo de Fernando nos testes.
