# SerraOS · Pure Glass 0.6 r9 — resultado do teste físico

**Data:** 22 e 23/12/2026, no PC de testes do Fernando.

**Resumo:** no jogo, a prova 0.3.2 não mostrou perda mensurável em relação à base. O uso normal passou em todos os itens conferidos, e a volta à base foi confirmada. A memória de vídeo ficou inconclusiva. **Recomendo avançar**, com uma medição de memória de vídeo a repetir na próxima ida ao PC.

## 1. O que mudou em relação ao roteiro

**O Fernando pediu uma versão mais curta.** Ele achou as cerca de 2 horas do roteiro cansativas demais para a finalidade e quis algo próximo do teste que fez na CachyOS. Ficou assim:

| Roteiro r9 | O que foi feito |
|---|---|
| Três blocos completos (A1, B, A2) | A1 e B completos; A2 só em repouso, **sem jogo** |
| Três passagens válidas por bloco | 1 de aquecimento e 2 válidas |
| 1% low, p99 e temperatura | **Não medidos**; usei a tela de resultado do próprio jogo |
| Mesmo início de sessão nos três blocos | Não: ver a coluna de contexto na seção 4 |
| Super dentro do jogo e foco por teclado na Dock | Não testados nesta rodada |
| Troca de tema com a prova ativa | Não repetida; a falha já é conhecida da r8 |
| Papel pessoal claro ou escuro e tema invertido | Não testados; tudo foi feito no escuro, com o papel do SerraOS |

## 2. Máquina e versões

- Ryzen 5 5600GT, RX 7600 de 8 GB (o jogo a identifica como "RX 7600 XT"), monitor de 2560×1440 a 165 Hz.
- Kernel 7.3.8-4-serraos, Plasma e KWin 6.8.4, Qt 6.12.1, Mesa 26.3.1.
- Base: Pure Glass 0.5.12-1 e Central de Aparência 0.2.1-1. Prova: 0.3.2 com `tarefas indicadores`.
- Tema escuro fixo nos três blocos. Antes do teste, estava no automático.

## 3. Jogo

Shadow of the Tomb Raider, benchmark integrado: Proton, DirectX 12, 2560×1440, predefinição Alta, TAA, V-Sync e FidelityFX desligados, tela cheia **não exclusiva** nos dois blocos.

| Passagem | FPS médio | Quadros | CPU jogo: média / 95% | CPU render: média / 95% | GPU: mín. / média / 95% | Limite da GPU |
|---|---:|---:|---:|---:|---:|---:|
| A1 · 2ª | 100 | 15.316 | 134 / 100 | 249 / 183 | 83 / 102 / 88 | 99% |
| A1 · 3ª | 100 | 15.230 | 133 / 97 | 250 / 183 | 82 / 102 / 87 | 99% |
| B · 2ª | 100 | 15.211 | 133 / 100 | 249 / 182 | 83 / 102 / 88 | 99% |
| B · 3ª | 100 | 15.136 | 131 / 97 | 248 / 183 | 83 / 102 / 88 | 99% |

Valores em FPS. "95%" é o número que o próprio jogo mostra; não equivale ao 1% low.

- **Total de quadros:** a média de B ficou 0,65% abaixo da de A1. As duas passagens de A1 já variam 0,56% entre si.
- **Leitura:** não há perda mensurável. Sem o jogo no A2, não dá para separar uma diferença real abaixo de 1% da variação normal.
- **Quadros lentos:** o mínimo e o "95%" da GPU não pioraram. Travadas isoladas não foram medidas, e o Fernando não relatou nenhuma.
- **Tela cheia:** a Dock e o topo não apareceram nem interferiram (relato dele).

## 4. Área de trabalho parada

75 s de estabilização e 45 s medidos, uma amostra por bloco. A Steam e o Firefox estavam fechados nas medições, segundo o Fernando.

| | A1 · base | B · prova | A2 · base restaurada |
|---|---:|---:|---:|
| plasmashell: PSS / privada | 302 / 255 MB | 252 / 211 MB | 242 / 195 MB |
| plasmashell: CPU em 45 s | 30 ms | 0 ms | 10 ms |
| plasmashell: memória de vídeo | 142 MB | 153 MB | 116 MB |
| kwin_wayland: PSS / privada | 190 / 159 MB | 186 / 159 MB | 203 / 170 MB |
| kwin_wayland: CPU em 45 s | 90 ms | 80 ms | **3.260 ms** |
| kwin_wayland: memória de vídeo | 242 MB | 299 MB | 188 MB |
| Memória de vídeo da placa inteira | 747 MB | 937 MB | 631 MB |
| Processador inteiro | 0,1% | 0,2% | 0,6% |
| Contexto | PC ligado há 161 min | Há 179 min, depois do jogo; Plasma recém-reiniciado | Há 10 min; Plasma recém-reiniciado |

- **Memória do Plasma:** a comparação mais justa é B × A2, porque nos dois o Plasma tinha acabado de reiniciar: **+10 MB de PSS e +16 MB privados**. O A1 é maior porque o Plasma estava aberto havia mais tempo; isso não significa que a prova economiza memória.
- **Clima:** já estava carregado em B. No ensaio da VM, o carregamento coincidiu com +46 MB (404 → 450 MB, uma amostra). No PC, a prova inteira ficou em +10 MB. O custo do clima continua sem uma medida isolada.
- **Memória de vídeo: inconclusiva.** B teve o maior valor, mas foi o único medido depois do jogo na mesma sessão. A própria base variou 116 MB entre A1 e A2.
- **CPU do KWin no A2:** os 3.260 ms apareceram com a prova **desligada**. É uma amostra só, e a causa não foi identificada.

**A repetir:** base e prova, cada uma logo após ligar o PC, sem abrir jogo. São cerca de 5 minutos por bloco.

## 5. Uso normal com a prova

| Item | Resultado | Captura |
|---|---|---|
| Calendário, clima e bandeja abrem e fecham | Ok | `r9-09`, `r9-10`, `r9-11` |
| Canto superior esquerdo abre a visão geral | Ok | `r9-12` (Firefox borrado por privacidade) |
| Mostrar área de trabalho, ida e volta | Ok | — |
| Indicadores da Dock distinguíveis | Ok | `r9-13` e recorte em 100% |
| Super, busca na Central e Esc | Ok | — |
| Topo legível com janela maximizada | Ok | — |

- **Dock:** uma captura mostra os cinco estados juntos: "+" (duas janelas do Dolphin), anel (Firefox minimizado), ponto (Konsole aberto), traço azul (Haruna em uso) e nada (fechados).
- **Persistência:** o PC foi desligado à noite com a prova ativa. De manhã, os painéis e os indicadores voltaram iguais.
- **Contraste no escuro, no PC:** traço ativo `#496FB6`, 3,26∶1; "+" `#4468AB`, 2,93∶1; ponto `#CDD0D1`, 10,4∶1. Medido em repouso, contra `#152328`, com a mesma ideia do seu método (mediana de 8 amostras). O "+" fica um pouco abaixo da meta de 3∶1.

## 6. Volta à base

- `desativar` restaurou o Pure Glass 0.5.12 e o estilo breeze-dark.
- A conferência deu **iguais a antes**: painéis, miniaplicativos, favoritos, papel de parede, estilo, transparência da Central, fonte, Super e canto superior esquerdo.
- A única diferença era o tema fixo, que o Fernando devolveu ao **Automático** em seguida.
- A cópia independente continuou íntegra e não precisou ser usada.
- **Tema automático, fora da prova:** às 05:58, já no Automático, a tela continuava escura, e isso estava correto. O Fernando tinha trocado o ciclo dia-noite do KDE para detectar a localização sozinho. O KDE não obteve a localização e usou os horários padrão (6h e 18h), com a troca às 6h15. A configuração do SerraOS, com São Paulo fixo, troca por volta das 05:05 nesta época. Não é falha da prova nem do SerraOS.

## 7. Correções ao relatório r8

1. **Capturas com nome errado:** `r8-dock-indicadores-*` e `r8-estilo-indicadores-*` mostram **blocos**, não indicadores. Para comparar os estilos, valem as `r8d-*`.
2. **KWin:** eu escrevi que o `pidof` não encontrou o processo, mas não tinha verificado. A causa provável é o sistema proteger a memória dele. Agora ele é medido com senha.
3. **Versão medida:** o custo da r8 foi medido na 0.3.0, não na 0.2.6 exata. A 0.3.0 também mudou o aviso de rede do clima e a borda do estado "sem leitura".

## 8. Próxima etapa sugerida (na VM)

1. **Troca de tema:** variantes clara e escura do estilo dos indicadores, escolhidas pela Central de Aparência. É o que mais impede a versão definitiva, porque hoje a troca automática desfaz os indicadores.
2. **Contraste:** testar as cores candidatas `#414C1B` (claro) e `#68A0D7` (escuro), incluindo o "+".
3. **Teclado:** confirmar o deslocamento do foco e qual item é acionado.
4. **Mostrar área de trabalho:** borda quando o fundo não puder ser lido.
5. **Pedido do Fernando:** prévia das janelas ao passar o mouse em apps agrupados, começando pela prévia nativa do Plasma.
6. **Cantos de 36 px:** só depois de confirmar a largura das células.

**Decisões para o ChatGPT:** as cores finais dos indicadores nos dois temas e o visual das prévias de janelas.

## 9. Conteúdo do zip

- `PC/`: capturas do teste físico, em ordem, e recortes em 100% (`recorte-*`).
- `VM/`: ensaio do roteiro feito antes, em 21/12. Na `r9-conferir-recuperado`, os dois "DIFERENTE" vêm da ferramenta de conferência daquela versão, que comparava os arquivos em vez dos valores em uso. Isso foi corrigido antes do teste no PC.
