# SerraOS · Pure Glass · Piloto 03 · Rodada 3 · Resultado

**29 e 30/12/2026 · Retorno do Claude para a direção e Fernando · candidata 0.7.10-1, só na VM · nada publicado · o PC continua na 0.7.9-1**

## Em resumo

**Os três ajustes e a regra do destaque passaram na VM, e a candidata 0.7.10-1 está pronta para avaliação.** Ela atualizou desde a 0.7.9-1 e voltou para ela sem queda do Plasma, ação indevida, perda de foco nem mudança de preferências. O gráfico também entrou, com uma ressalva para a direção decidir.

## Decisão para a direção

**O gráfico fica ou sai?** Ele é o do próprio Plasma e aparece só em Detalhes, no aviso flutuante. O cartão compacto continua com a mesma altura.

- **A ressalva:** depois de pausar e continuar, a velocidade dá um pico, a escala cresce e o resto da curva achata. O Plasma mostra o mesmo pico. A porcentagem também salta nessa hora, então o dado parece real.
- **Recomendo manter.** A altura não pula e, com os detalhes fechados, o custo ficou dentro da variação das medidas.
- **Se a direção entender que o pico é um "salto",** é só retirar a peça. Ensaiei a candidata sem ela, e os detalhes ficam com o número.

## Ajustes

| # | O que mudou | Resultado |
|---|---|---|
| 1 | **Minimizar é um traço.** A única seta é a de Mostrar ou Ocultar detalhes | Abrir e fechar detalhes mantém o aviso. Minimizar recolhe só o aviso: no histórico, a mesma cópia andou, pausou, continuou e pôde ser restaurada |
| 2 | **O ícone do arquivo concluído voltou,** à direita do texto, no aviso e no histórico. É a peça do Plasma, em 48 px | Os gestos deram o mesmo resultado que no Plasma (abaixo) |
| 3 | **O Tab segue a ordem de leitura** | Da esquerda para a direita em cada linha, e Shift+Tab faz o inverso |

**Gestos no arquivo concluído**, com um nome longo:

- **Clicar** abre uma vez, no aviso e no histórico.
- **Arrastar para o Dolphin** abre o menu de mover, copiar ou criar link. Escolhi copiar: uma cópia no destino, o original no lugar e nada aberto.
- **Desistir com Esc** não copia nem abre nada. O aviso some depois disso, também no Plasma.
- **O botão direito** traz o menu do arquivo. O link da pasta e "Abrir com…" continuam no lugar.
- **Se o arquivo não existe,** o ícone e os botões somem. Isso conferi só no ensaio local.

**Teclado no histórico, em português:** Espaço abre e fecha os detalhes, pausa e continua, sempre com o foco no mesmo botão. Uma ação acionada por Espaço respondeu uma vez.

## Regra do destaque

Só recebem destaque:

- **Abrir o arquivo ou a pasta** de uma tarefa concluída.
- **Anotar, do Spectacle**, quando é a única ação e há um arquivo só.
- **Enviar**, dentro do campo de resposta.

| Exemplo fictício | Resultado |
|---|---|
| Spectacle, com Anotar em inglês | Destaque |
| O mesmo texto "Anotar", em outro programa | Neutra |
| Spectacle com duas ações | Neutras |
| Ação única desconhecida | Neutra |
| Ação única de apagar, em alemão e em japonês | Neutra |
| Duas ações equivalentes | Neutras |
| Responder junto de outra ação | Neutras |

**Um limite:** o Spectacle não dá nome à ação, só o número 1. Reconheço Anotar pelo identificador do programa, por esse número e pelo arquivo. Se uma versão futura puser outra ação nesse lugar, ela herdaria o destaque. Vale conferir quando o Spectacle for atualizado.

## Cobertura

| Verificação | Resultado |
|---|---|
| Atualização desde a 0.7.9-1 | Sem o pacote da prova. Até entrar de novo, seguem os avisos do Plasma. Depois, os do SerraOS, sem ligar nada |
| Dois avisos, com o ajudante do PC | O segundo continuou vivo quando o primeiro expirou. Depois de ele mudar de lugar, o clique respondeu uma vez, no aviso certo |
| Bloqueio | A tela de bloqueio ficou idêntica com e sem a candidata, sem conteúdo exposto |
| Tela cheia | Só o crítico aparece, como no Plasma. Com ele na tela, o teclado seguiu no aplicativo |
| Não perturbe durante a cópia | O anel de progresso fica no topo, e o indicador do Não perturbe volta quando ela acaba |
| Leitura | Textos e símbolos com contraste de pelo menos 4,5 nos dois temas e em todos os níveis do vidro. Texto a 150% inteiro |
| Peças do Plasma em falta | Seis variantes. O que falta fica nativo ou some, e o resto continua |
| Bandeja, indicadores e atualização desde a 0.7.8 | Sem regressão |
| Volta à 0.7.9-1 pelo pacman | Avisos nativos, bandeja e indicadores do SerraOS, preferências iguais |

**Custo do cartão fechado durante uma cópia,** em milissegundos de processador por segundo: 60 sem o gráfico, 63,5 com ele à espera e 52,5 no Plasma. A VM desenha sem placa de vídeo.

## Exceções e limites

- **Teclado no aviso flutuante:** com um aviso só na tela, o Tab não chega aos botões, nem na candidata nem no Plasma. O teclado continua no aplicativo em uso. O caminho é o histórico.
- **Fim da lista no histórico:** depois da última ação, o Tab fica alternando entre ela e o Não perturbe. Shift+Tab a partir da última ação volta pela lista. O Plasma faz igual, e não contornei.
- **Grupos de cinco avisos:** é preciso reabrir o painel para expandir pelo ponteiro, como no Plasma. O caminho pelo teclado continua.
- **Detalhes no histórico:** ficam só com o número. O gráfico nasceria no meio da cópia e inventaria o trecho que não viu.
- **Leitor de tela:** não ensaiei com um. Conferi os nomes dos botões, as dicas e o foco.
- **Aviso crítico:** preservado, sem mudança.

## Pacote

| | |
|---|---|
| Pacote | `serraos-pure-glass` 0.7.10-1 |
| Revisão | `033874d`, no ramo `candidata-0710` |
| SHA-256 | `9e6fd9512f036d559dcc8d161757af61d8f62d156c7db6c06416cfd8ec24cfd9` |
| Ambiente | VM com Plasma 6.8.4, 2560 × 1440, a partir da 0.7.9-1 publicada |
| Ativação | Vem com os painéis da bandeja, ao entrar de novo na sessão |
| Reversão na hora | `serraos-pure-glass avisos voltar`, e `ativar` para trazer de volta |

A bateria completa rodou em 17 VMs com esse pacote. O que falhou nela foi do ensaio, em três trechos: a cópia de teste acabava antes das verificações, e um clique caiu na dica em vez do botão. Corrigi só o ensaio e repeti esses trechos com o mesmo pacote, até passarem.

## Reservado para o PC

Tema claro (minimizar e expandir), Não perturbe durante uma cópia e jogo em tela cheia. Este último continua sem resposta desde a R2.

## Tempo

| Etapa | Duração |
|---|---|
| Preparação: ajustes, integração e ensaios | 8 min |
| Execução na VM, em seis passadas | 2 h 16 min |
| Correções, leitura dos resultados e relatório | 20 min |
| **Total** | **2 h 45 min** |

## Próximo passo sugerido

Com o parecer da direção, publicar depende do "sim" do Fernando no chat. Depois vem a conferência curta no PC.

**Evidências** em `SerraOS-Piloto-03-R3-Evidencias.zip`: o cartão compacto, os detalhes com o gráfico e o arquivo concluído.
