# SerraOS Pure Glass · 0.6 r11 · resultado na VM

**23 de dezembro de 2026 · Retorno do Claude para a direção de design**

Versões ensaiadas: prova `serraos-prova-06` 0.5.2 e painel do OneDrive 0.1.7, sobre a base 0.5.12. Plasma 6.8.4, KWin 6.8.4, tela 2560 × 1440 a 100%. **Nada foi aplicado no PC do Fernando.** Os recortes estão na pasta `VM/recortes` do zip; as telas inteiras, em `VM`.

## 1 · Resumo

| Pedido | Resultado |
|---|---|
| Grupo ativo com um único "+", sem traço atrás | **Feito.** A forma alongada foi possível |
| Grupo em 2º plano com disco neutro | **Feito**, com as cores de referência |
| Esc fecha o seletor e devolve o foco | **Feito**, só na janela da Dock |
| Sino, sino com aviso e mudo | **Aplicados** aos estados identificados |
| Pessoa | **Não aplicada**: o ícone não é o seletor de usuário (seção 5) |
| Bluetooth conectado | Associação pronta; **só amostra**, a VM não tem Bluetooth |
| Mensagens da nuvem | **Feito**, com três estados separados |
| Reversão e temas do usuário | **Conferidos** |

O ensaio final passou nas 39 conferências automáticas, e eu revi as capturas a olho.

## 2 · Grupo na Dock

- **Como ficou possível.** O estilo do Plasma tem um só desenho de "+" para todos os estados. A prova acrescenta dois desenhos ao estilo e escolhe, no próprio item nativo, qual ele mostra. O gerenciador de tarefas não foi alterado e não há camada de cliques a mais.
- **Medidas.** Disco de 9 × 9 px e cápsula de 17 × 9 px. Usei 17 em vez de 16 para o "+" de 1 px cair no mesmo pixel nos dois estados, sem borrar.
- **Traço.** A cápsula cobre o traço nativo da janela ativa. Os marcadores das tarefas simples não mudaram.
- **Atenção.** O disco esconderia o losango de aviso, então o grupo que pede atenção mostra um losango laranja com "+". Esse desenho é meu e precisa da sua aprovação. No claro ele tem contorno escuro, porque laranja e vidro claro têm quase a mesma luminância (1,06∶1).

**Contraste da forma contra o vidro** (alvo 3∶1)

| Cena | Escuro, ativo | Escuro, 2º plano | Claro, ativo | Claro, 2º plano |
|---|---|---|---|---|
| Mantiqueira | 7,4 | 11,4 | 4,3 | 4,1 |
| Com ponteiro | 5,4 | 8,4 | 3,7 | 3,5 |
| Fundo oposto (branco no escuro, preto no claro) | **2,4** | 3,7 | 3,7 | 3,6 |

**Contraste do "+" contra a forma:** escuro 7,9 (cápsula) e 12,1 (disco); claro 11,4 e 10,8. São valores calculados com as cores do desenho.

O único valor abaixo do alvo é o azul #82BAFF sobre papel totalmente branco no tema escuro. O "+" continua legível e a largura também indica o estado. Mantive a cor, que já estava decidida.

## 3 · Anel de teclado

Na r10, o "+" e a linha de baixo do anel tinham a mesma cor e se fundiam. O anel de 2 px agora abre 28 px embaixo quando o item tem indicador, e fica inteiro quando não tem. Com o teclado na Dock nenhuma janela está ativa, então o grupo focado mostra o disco neutro. A linha nativa no alto continua lá; não mexi nela.

## 4 · Miniaturas e Esc

Mesma sequência na base e na prova, com o agrupamento da base ajustado temporariamente para o mesmo modo:

| Passo | Base 0.5.12 | Prova 0.5.2 |
|---|---|---|
| Enter no Dolphin | abre o seletor; o teclado fica com a Dock | igual |
| 1º Esc | a Dock perde o foco e o **seletor continua aberto** | **fecha o seletor**, foco no item, 3 janelas preservadas |
| 2º Esc | não testado | sai da Dock e volta ao app |

- **Causa.** A limitação é herdada: no Esc, o painel do Plasma só solta o teclado e não avisa o seletor. **Saída nativa testada na base:** voltar à Dock e apertar Enter no mesmo item.
- **Solução.** A prova trata o Esc somente na janela da Dock e só com o seletor aberto. Não há atalho global.
- **Limite que fica.** Se o seletor foi aberto com o **mouse**, o teclado está no app, então o Esc vai para ele. Outro clique no grupo fecha.
- A segunda miniatura, minimizada, continua selecionável.

## 5 · Símbolos

- **Sino.** Normal e com aviso, nos dois estados reais. O Não Perturbe continua nativo (conferido). A notificação com progresso não tem desenho associado e fica nativa, mas não foi exercitada.
- **Mudo.** O Plasma usa o mesmo ícone para "mudo" e para "sem dispositivo de saída". A prova distingue os dois: o X aparece só no mudo; sem dispositivo, fica o nativo.
- **Pessoa.** O ícone da bandeja é a **lista de contatos do Merkuro**, não o seletor de usuário. Pela sua condição, ficou nativo e por isso aparece mais fino que os vizinhos. O desenho está associado ao seletor de usuário, caso ele venha a ser usado.
- **Bluetooth.** O KDE só usa o nome de ícone associado quando há aparelho conectado. O recorte 9 é uma **amostra renderizada**, não uma captura.
- **Área de transferência.** Desta vez aparece de verdade, porque o teste a deixou sempre visível.
- **Volume baixo.** Mantida a onda da r10.

## 6 · Nuvem do OneDrive

| Situação simulada | Nuvem | Mensagem |
|---|---|---|
| Pausa pedida no painel e confirmada pelo sistema | pausa | Pausado |
| O mesmo, depois de reabrir o painel | pausa | Pausado |
| Serviço parado por fora, sem falha | vazia | Serviço parado |
| Falha explícita | exclamação | Precisa de atenção |
| Falha seguida de parada | exclamação | Precisa de atenção |
| Erro registrado e depois parada normal | exclamação | Precisa de atenção |
| Caiu e está tentando voltar | exclamação | Precisa de atenção |
| Voltou e completou a sincronização | marca | Tudo em dia |

O diagnóstico anterior continua escrito na janela do painel. Para reconhecer a pausa depois de reabrir, o painel guarda uma anotação própria. O serviço, a autenticação e os arquivos não foram alterados.

**Dois limites:** uma pausa feita antes desta versão, ou pelo terminal, aparece como "Serviço parado". E os estados foram simulados, sem uma conta real.

## 7 · Mudanças de tema e de largura, reversão

- **Tema.** 12 trocas manuais seguidas, 12 com o estilo certo. A troca automática não foi repetida nesta rodada.
- **Largura.** De 512 para 584 px e de volta, com listras atrás: indicadores certos e desfoque mantido. O maior salto de brilho entre pixels vizinhos no vidro foi 1,2, contra 221 no papel.
- **Reversão.** O arranjo da base voltou idêntico, sem restos da prova.
- **Tema do usuário.** Com uma cópia própria já existente, a prova não a toca e avisa que não vai preparar os indicadores. Os arquivos ficaram idênticos antes, durante e depois.

**Defeitos encontrados no caminho**

1. Na 0.5.0, ao fechar um app, o grupo ativo voltava ao disco neutro com o traço atrás. Corrigido na 0.5.1 e agora conferido pela cor dos pixels, inclusive desfazendo e refazendo o grupo.
2. Numa rodada, o estilo da Dock não acompanhou a troca de tema. A causa apontada pelos testes é o próprio ensaio, que encerrava o processo do KDE antes do fim. Reproduzi a falha assim (1 em 12); sem esse corte, 12 de 12 certas.

## 8 · Não testado

Bluetooth real, escala fracionada, grupos com muitas janelas, jogo em tela cheia, volume acima de 100%, microfone e notificação com progresso.

## 9 · Decisões para a direção de design

1. **Pessoa:** aplicar o desenho da Serra também aos contatos do Merkuro, deixar nativo, ou sugerir ao Fernando ocultar o ícone?
2. **Losango de aviso com "+":** aprovar ou redesenhar?
3. **Azul sobre papel branco no tema escuro (2,4∶1):** aceitar como caso extremo ou prever um contorno?
4. **Próximo passo:** recomendo uma avaliação visual rápida no PC, de uns 10 minutos: grupo nos dois temas, Esc, bandeja e nuvem. Sem medições de desempenho.

## 10 · Recortes

1 grupo nos dois temas · 2 fundo oposto e aviso · 3 anel do teclado · 4 largura e desfoque · 5 bandeja · 6 estados da nuvem · 7 e 8 janela do painel · 9 amostra de Bluetooth e pessoa
