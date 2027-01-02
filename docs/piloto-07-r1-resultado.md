# SerraOS · Piloto 07 · Rodada 1 · Tempo com a serra · Só VM

**Resultado: a proposta B funciona na VM, com a faixa de horas e dados reais.** Recomendo a avaliação visual de Fernando e, se aprovada, a publicação da 0.7.18-1. Nada foi publicado nem instalado no PC.

## O que entrou

| Item | Origem | Situação |
|---|---|---|
| Painel do Tempo, B · Serra | Roteiro da R1 | Pronto, em janela própria |
| Faixa com Agora e mais quatro horas | Exigia novos campos. **Fernando autorizou no chat em 02/01** | Pronta, na mesma consulta |
| Uma cidade só para o sistema, sem a nuvem na barra | Pedido de Fernando em 02/01 | Pronto |
| Contorno da grade só com o teclado | Pedido de Fernando em 02/01 | Pronto |

O roteiro pedia para deixar a previsão nativa como está. O pedido direto de Fernando prevaleceu: ela saiu da barra, continua na lista da seta e recebe a cidade do topo.

## As horas

- **Campos novos:** `temperature_2m`, `weather_code` e `is_day` por hora, com `forecast_hours=8`
- **Custo medido:** de 1.258 para 1.580 bytes por consulta, ou de 563 para 650 comprimida. Continua uma consulta a cada 15 minutos. Abrir o painel não consulta nada
- Oito horas bastam para a faixa continuar completa até 2 h depois da consulta
- As horas seguem o fuso da cidade. Se faltar uma, ou se os dados não forem atuais, o cartão aparece sozinho

## Como cada situação aparece

| Situação | Painel | Topo |
|---|---|---|
| Consulta falhou ou sem rede, leitura de até 2 h | Última leitura, com "Sem conexão" ou "Não foi possível atualizar" no lugar das horas | Temperatura |
| Leitura com mais de 2 h | "Tempo indisponível" e a última leitura por escrito, com a data se for de outro dia | — |
| Cidade nova sem resposta | Nome certo e nenhum número | — |
| Sem cidade | Oferece escolher | — |

## A cidade no sistema

A cidade escolhida no topo passa para:

- **A previsão do Plasma na bandeja**, sempre
- **Outras previsões do Plasma**, se estiverem vazias ou com a mesma cidade de antes. Uma com cidade diferente fica como está
- **O nascer e o pôr do sol**, que comandam a troca claro/escuro. Horários fixos e localização automática são preservados

A previsão sai da barra uma vez só. Quem a colocar de volta nas configurações da bandeja não a perde de novo. No PC, a cidade já é São Paulo nos três lugares; a atualização só tira a nuvem.

## O contorno

O Plasma leva o foco junto com o ponteiro, e por isso o contorno aparecia quando ele saía do painel. Agora o contorno aparece com o Tab ou as setas e some quando o ponteiro anda. O primeiro Tab mostra onde se está, sem sair do item. Sem ponteiro nem teclado, a grade também não mostra mais o fundo suave num item. As listas dos outros painéis seguem a mesma regra.

## Defeitos antigos corrigidos

- Trocar de cidade com uma consulta em andamento podia mostrar os dados da cidade anterior como se fossem da nova
- Uma resposta de erro do serviço virava 0°
- "Nenhuma cidade encontrada" aparecia também quando a busca não tinha resposta

## Testes

Bateria final em 28 VMs com o mesmo pacote: **418 de 423 conferências aprovadas**, sem quedas do Plasma nas 24 VMs que fazem essa conferência. As cinco restantes:

| Quantas | O que foi | Conclusão |
|---|---|---|
| 1 | Subtítulo da busca com 4,47∶1, tema claro, vidro Alto e preto puro atrás | Abaixo da meta de 4,5. Único caso em 344 leituras |
| 2 | A previsão do Plasma mudou de nome e símbolo na grade | É a cidade que ela passou a ter |
| 1 | Preferências mudaram na atualização | São a cidade e a saída da barra |
| 1 | Realce suave num item do Bluetooth, comparando a versão antiga com ela mesma | Não envolve a candidata |

- **Outros painéis e Central:** iguais aos da 0.7.17-1. A volta pelo pacman também
- **Parado:** nenhum processamento medido em 10 s, com o painel aberto ou fechado
- **`serraos-pure-glass tempo voltar`** devolve o painel simples na hora. `tempo ativar` traz a serra de volta

**Real:** dados de São Paulo na placa 1 e no texto a 150% de São Paulo. **Simulado:** falhas, horas faltando, trocas de cidade e os tipos de céu, com um serviço local no lugar do Open-Meteo. Na VM, o serviço real às vezes demorou a responder logo após o login; o topo mostrou "—" até a nova tentativa, como já fazia.

## Diferenças da prévia

- O crédito é o texto do serviço, "Dados do Open-Meteo"
- No tema claro, "Mudar local" ficou um pouco mais escuro, para leitura com uma janela preta atrás
- Névoa e neve ganharam desenho, na mesma linguagem. A prévia não os tinha
- No topo, "parcialmente nublado" à noite continua sendo só a lua. No painel, é a lua com a nuvem. Não mexi no topo

## Não verificado

- PC de Fernando, com GPU e rede reais
- Se o KDE recalcula na hora o nascer e o pôr do sol. A cidade foi gravada com o aviso do sistema, mas a resposta não foi medida
- Dois monitores, escala fracionada e leitor de tela

Para a fila: o código 45 do serviço, que é nevoeiro, aparece como "névoa seca". Vem da tradução antiga.

## Pacotes

Ramo `candidata-0718`, revisão `5c8fdf4`, execução 53278288272.

- `serraos-pure-glass 0.7.18-1` · SHA-256 `6f734a73e4f320a38e77336caf3c01cf61f310624dd78c281a4c12a71294ee9c`
- `serraos-clima 0.1.2-1` · SHA-256 `430fd02df6ffc6a8a98d6cbb79db88cdc4fb2c1d0ce982d07705b8791f7b4cec`

Os dois devem ser publicados juntos. Com a fonte antiga, o painel funciona sem as horas.

**Tempo:** cerca de 2 h. Foram 17 min até o primeiro envio, 1 h em três passadas dirigidas com correções e 45 min na bateria final.

## Imagens

1. `1-tempo-antes-e-depois.png`
2. `2-situacoes.png`
3. `3-barra-e-contorno.png`
4. `4-texto-150.png`
5. `5-ceu.png`
