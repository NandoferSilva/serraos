# SerraOS · Piloto 04 · Rodada 2 · Candidata 0.7.14-1 na VM

> **Correção de 31/12 (Piloto 05):** parte das comparações de imagem desta rodada recortava fora da foto e dava sempre zero. Refeitas com as fotos guardadas, a volta e a atualização se confirmam; `controles voltar` deixava o título 7 px mais estreito até a próxima sessão. Detalhes em `docs/piloto-05-r1-resultado.md`.

**Resultado: pronta para a sua avaliação. Recomendo a prova no PC.** Os controles agora fazem parte do Pure Glass, sem o pacote de prova. O pior caso de leitura passou da meta, e a volta à 0.7.13-1 devolveu tudo ao que era. Nada foi publicado nem instalado no PC.

- **Revisão:** ramo `candidata-0714`, código em `b161857`
- **Pacote:** `serraos-pure-glass-0.7.14-1`, SHA-256 `0cbb0225dc5a58e6faefac6ac4294311f1a04c71a155a0cd5f30ce936c30305d`
- **Pranchas:** `1-pior-contraste.png`, `2-aviso-de-volume.png`, `3-cabecalhos.png`

## As quatro decisões

| Questão | Como ficou |
|---|---|
| Cabeçalho | Título mais forte e botões da R1 em toda a janela da bandeja, inclusive a grade. O conteúdo tratado continua só nos quatro painéis |
| Nível ao vivo | Mantido, com a leitura do próprio Plasma. Abre o mesmo número de leituras de som que o nativo e nenhuma com o painel fechado. Some em mudo |
| Aviso de volume | Âmbar, conforme a sua prévia. Texto, fechamento, gatilho e nome acessível continuam os nativos. O triângulo e o × são redesenhados no lugar dos originais |
| Contraste | Corrigido só nos painéis. A paleta da Central e o vidro Alto não mudaram |

## Contraste

Menor valor medido na tela, tema escuro, vidro Alto, branco puro atrás:

| Texto | R1 | Agora |
|---|---|---|
| Título de grupo | 3,05 | **4,60** |
| Legenda | 3,39 | **4,90** |
| "Testar…" | 3,97 | **7,0** |

- **Matriz completa** (dois temas; sólido, Médio e Alto; branco, preto e paisagem; quatro painéis): nenhum texto abaixo de **4,60** e nenhuma barra, chave ou marca abaixo de **3,19**. O aviso aberto também cumpre as metas.
- **O que mudou no escuro:** títulos e legendas ficaram mais claros, e "Testar…" ganhou fundo escuro em vez de claro. O cartão escurece 4% no Médio e 14% no Alto, com o dourado. No sólido e no tema claro, o cartão não muda.
- **"Ponto de acesso"**, em Redes, fica fora dos cartões. No escuro com vidro Alto, usa a cor do texto, porque o dourado não alcançaria a meta ali.
- O ajuste é uma conta feita a partir do tema, do nível de vidro e da cor de destaque. Nenhum pixel da tela é lido. A mesma conta passou com mais de 200 cores de destaque; na tela, medi só o dourado.

## Verificações

| Item | Resultado |
|---|---|
| **Aviso** | Abre, fecha e reabre a 100% e a 150%, também pelo teclado. O painel cresce junto. Com 11 saídas a 150%, o painel para no limite da tela, o aviso e a chave ficam à vista e a lista rola até o fim. Níveis preservados |
| **Mudo e zero** | Zero mostra a barra vazia; mudo esmaece e guarda o nível |
| **Cliques em Silenciar** | 40 com a candidata, nenhum perdido |
| **Redes** | Conexão protegida até receber endereço, com um pedido só e o cabo de pé. A senha não apareceu nos registros |
| **Bluetooth e Brilho** | Rádio e tema alternados, lista vazia, 16 e 30 aparelhos, foco de teclado |
| **Janela compartilhada** | Três voltas entre Bluetooth, Volume com aviso, Notificações, Área de transferência e grade: mesmas alturas, títulos e botões. Voltar, fixar, Esc e Não perturbe funcionam. Nenhum desenho recebe clique ou foco |
| **Outros painéis** | Conteúdo idêntico abaixo do cabeçalho. Central, topo e Dock iguais |
| **Peça ausente** | Sem um dos módulos, os painéis abrem nativos. Um controle não reconhecido fica nativo e visível (ensaio local) |
| **Atualização e volta** | Da 0.7.13-1 para a candidata e de volta, com sessão nova: preferências iguais, sino sempre à vista e imagens idênticas às do início |

**Real ou simulado:** som real com aparelhos virtuais; Wi-Fi real em rádios simulados pelo kernel; Bluetooth simulado; brilho por software.

## O custo de Redes

Vem do desenho, e não da lógica. A cada velocidade nova, a lista não é refeita nem recalculada. Tempo do Plasma em 20 s com tráfego, em centésimos de segundo:

| Parte do Plasma | Nativo | Candidata |
|---|---|---|
| Lógica dos painéis | 29 | 27 |
| Preparo dos quadros | 106 | 93 |
| Placa de vídeo imitada pela VM | 282 | 391 |

São cerca de 5 pontos de um núcleo na VM. No PC, essa última parte cabe à placa de vídeo, então espero um custo menor no processador; **falta medir**. O painel nativo já redesenha com frequência enquanto a busca está em foco. Com o painel fechado, não há diferença: 1,8% nos dois casos.

## Bateria

- **Completa:** 334 verificações em 19 VMs, com 330 aprovadas. Inclui as regressões de miniaturas, clique da Dock, Maré, indicadores, avisos e bandeja.
- **As quatro restantes:** três eram erros do próprio ensaio (duas procuravam um número de versão antigo; a da senha confundia a palavra com o nome do papel de parede). A quarta foi "cancelar a cópia" na Maré: a água chegou a 100% em vez de parar. Repetida duas vezes, passou nas duas. A causa não foi identificada, e o código da Maré não mudou.
- As quatro foram repetidas **com o mesmo pacote**, sem falha.

## Correção sobre a R1

O relatório da R1 dizia que a **Área de transferência** estava idêntica. Aquela comparação não valia: vazia, ela nem abria, e as duas fotos mostravam só o papel de parede. O mesmo ocorreu com o indicador de câmera. Desta vez a Área de transferência foi comparada com conteúdo e está idêntica. A câmera continua sem ensaio.

## Comandos

Vale na hora, sem reiniciar:

```
serraos-pure-glass controles voltar
serraos-pure-glass controles ativar
```

- Depois da atualização e de entrar de novo na sessão, os controles já vêm ligados.
- `controles voltar` devolve os quatro painéis ao desenho da 0.7.13-1. A exceção é a correção do aviso: o painel passa a crescer com ele também no modo nativo.

## O que observar no PC

1. **Aparência no uso normal**, em vidro Médio: a legenda ficou mais clara e "Testar…" ganhou fundo escuro. Vale a opinião de Fernando.
2. Bluetooth com o controle Xbox e os fones, brilho do Dell e saídas de som reais.
3. Custo com a RX 7600, com Redes aberto.

Seguem sem ensaio: Wi-Fi em rede real, escala fracionada, segundo monitor e leitor de tela. Na primeira abertura do Volume em cada sessão, o painel aparece mais alto por um instante e se ajusta; o nativo faz o mesmo.

## Tempo

| Etapa (30/12) | Horário |
|---|---|
| Leitura, código e contraste | 21:44 às 21:52 |
| Primeira cena: contraste e aviso | 21:52 às 22:10 |
| Primeira bateria | 22:10 às 22:35 |
| Bateria completa, com regressões | 22:35 às 23:08 |
| Repetição dirigida e custo de Redes | 23:08 às 23:41 |

A primeira cena mostrou a tempo que o × do aviso tinha sumido, antes da bateria completa.

Aguarda a avaliação e a autorização de Fernando antes de publicar.
