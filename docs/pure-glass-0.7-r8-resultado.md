# SerraOS Pure Glass · 0.7 r8 · Consolidação no PC

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A 0.7.0 está instalada e aprovada no PC do Fernando.** A migração, as preferências, o vidro e o som passaram. Na conferência, ele respondeu que "o sistema está excelente", com uma ressalva: o sentido do ícone de mídia. A correção saiu na **0.7.1**, já publicada, e falta só confirmá-la no PC.

## 1 · Vidro: a dúvida da r7 está resolvida

**O erro foi meu.** Os quatro recortes de `VM/02` da r7 que apresentei como vidro médio e sólido eram todos sólidos.

- **Causa:** a VM não tem placa de vídeo, e o KDE deixa o desfoque desligado a cada login. O ensaio só o ligava no primeiro. Depois do novo login, a Central usou a alternativa sólida em todos os níveis, na prova e na candidata.
- **Na VM, com o desfoque ligado (`VM/01`):** o vidro aparece em Baixa, Média e Alta, fica sólido ao desativar ou sem o efeito, e volta depois. A candidata ficou igual à prova nos quatro níveis e nos dois temas, com variação máxima de 4 em 255.
- **No PC, tema claro (`PC/01`):** comparei Médio e Desativado sobre as mesmas faixas claras e escuras, antes e depois da troca. O desfoque estava disponível nas duas vezes.

| No PC | Antes (prova 0.4.2) | Depois (0.7.0) |
|---|---|---|
| Fundo que atravessa o cartão, do lado escuro ao claro | 187 a 241 | 187 a 240 |
| Diferença máxima entre Médio e Desativado | 55 | 55 |

A única diferença visível dentro da Central, antes e depois, é o volume, que estava em 45% e depois em 40%. Nenhuma opacidade foi alterada, e o vidro voltou ao Médio.

## 2 · Conferência no PC

| Área | Resultado |
|---|---|
| **Migração** | A Central definitiva substituiu a prova, com um botão só. Painéis, atalhos, serviços e preferências iguais, na comparação dos arquivos de antes e depois do reinício |
| **Som** | A mesma saída física de antes. Volume e mudo funcionam |
| **Uso cotidiano** | Abertura, Esc, brilho em 75%, Bluetooth, Não perturbe e navegação em Energia confirmados pelo Fernando |
| **OneDrive 0.1.8** | Conta e estado corretos, sem novo login. Ainda não houve retomada de suspensão nesta versão |
| **Mídia** | O ícone muda, mas com sentido contrário ao esperado (seção 3) |
| **Diário** | Nenhum erro do SerraOS na sessão nova |

- **Chaves de teste:** as de hora e temperatura não existem no perfil dele. A remoção do código fica anotada para uma próxima versão.
- **Atualização geral:** junto vieram 71 atualizações pendentes do Arch, incluindo o driver de vídeo e o compositor (KWin 6.8.4-1 para 6.8.4-2). Por isso o Fernando reiniciou em vez de só sair e entrar.
- **Ensaio extra:** antes disso, repeti na VM a mesma atualização, pelo canal real e com reinício.

## 3 · Ícone de mídia: mudança de sentido

Na r6, aprovamos o ícone mostrando o **estado**, como o KDE faz. No uso real, o Fernando leu o desenho como um botão de tocador e estranhou. Expliquei as duas lógicas, e ele escolheu a **ação disponível**.

| | Tocando | Pausado |
|---|---|---|
| 0.7.0 | Triângulo | Barras |
| **0.7.1** | **Barras** | **Triângulo** |

- O clique com o botão do meio já pausa ou toca, então agora o desenho corresponde a ele. O clique normal continua abrindo o tocador.
- Ao parar, aparece o triângulo. O quadrado da r6 deixa de ser usado, porque nessa lógica significaria "parar".
- Os desenhos são os mesmos. Testei na VM nos dois temas, com o clique do meio (`VM/02`).

**Peço que o registro de design passe a dizer que o ícone de mídia mostra a ação.**

## 4 · Memória

Leituras do Plasma a cada 5 minutos, em 26/12:

| Processo | Período | Leitura |
|---|---|---|
| 0.6.0 sem a prova | 6h45 às 9h05 | Subiu de 257 a 334 MB e ficou em 314 MB a partir das 7h50 |
| 0.6.0 com a prova 0.4.2 | 9h40 às 11h15 | 285 a 303 MB |
| O mesmo processo | 11h20 às 12h30 | 344 a 361 MB |
| O mesmo processo | 13h00 às 15h15 | 364 a 380 MB, em média 373 MB |

O uso subiu em degraus e quase se estabilizou nas últimas duas horas. Não há sinal claro de crescimento contínuo, mas os dados **não isolam o custo da Central**, porque o uso foi diferente em cada período. A coleta terminou, e o anotador parou no reinício. A 0.7.0 não foi medida.

## 5 · Versões e volta

| Pacote | No PC | Publicado |
|---|---|---|
| `serraos-pure-glass` | 0.7.0 | 0.7.1 |
| `serraos-onedrive-painel` | 0.1.8 | 0.1.8 |
| `serraos-visual` | 0.8.0 | 0.8.0 |

Os pacotes anteriores estão guardados no PC, com a instrução de volta e os caminhos reais. Testei na VM o mesmo comando. Ele não foi usado no PC, e nenhuma retenção de pacotes foi aplicada. Despertar e controle Xbox não foram alterados.

## 6 · Pendente

- **Fernando:** confirmar o ícone de mídia da 0.7.1 no PC.
- **Uso normal:** Central e detalhes do Bluetooth em tema escuro, OneDrive depois de uma suspensão e os dez símbolos vistos só em amostra.
- **Acabamento:** botão "Detalhes" pequeno com texto a 150%.
- **Pedido novo do Fernando, para depois da interface:** uma **central de atualizações** para o sistema todo. Hoje nada avisa, e havia 71 atualizações paradas. Peço que entre na fila do registro. O desenho será necessário quando chegar a hora.
- **Etapas próprias:** calendário, miniaturas da Dock e padrão de instalações novas.

## 7 · Recortes, todos a 100%

- `PC/01`: vidro Médio e Desativado, antes e depois da 0.7.0
- `VM/01`: a mesma comparação na VM, nos dois temas
- `VM/02`: ícone de mídia da 0.7.1, tocando e pausado
