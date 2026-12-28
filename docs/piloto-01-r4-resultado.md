# SerraOS · Piloto 01 · Rodada 4 — destaque do sistema e contraste

28/12/2026 · Só na VM (2560×1440, Plasma 6.8.4) · Base 0.7.5-1 · Ramo separado `destaque-01` · Pure Glass 0.7.5.1 (só do ensaio) com a prova da bandeja 0.3.0 · Nada publicado, nada instalado no PC.

## Em uma linha

Central, calendário, Mídia e controles das miniaturas **seguem a cor de destaque do sistema**, na hora. Os contrastes medidos ficaram acima das metas, com uma exceção parcial: a barra contra o trilho nos fundos extremos. Entrou só a cor (opção B); cartões, chaves e barras da opção C ficam para a etapa seguinte. **Há uma escolha de tom para a direção** (abaixo).

## De onde vem o destaque

O KDE grava a cor escolhida em dois papéis da paleta, e eles são diferentes:

| Papel | Valor com `#B1912C` escolhido | Quem usa |
|---|---|---|
| Destaque puro (*FocusColor*) | `#B1912C` nos dois temas | traço do topo, aba e contorno de seleção |
| Seleção (*Highlight*) | `#C8B16B` no claro, `#816C26` no escuro: 70% de destaque misturado ao fundo | fundo dos itens selecionados |

Os painéis do SerraOS recebem o **destaque puro**, pela mesma via do Plasma. Conferido nos dois temas: valor gravado, valor visto por um miniaplicativo nativo e valor recebido são iguais. O traço do topo mede `#AD8E2C` na tela, por ser levemente translúcido.

Um componente pequeno ouve o aviso de troca que o Plasma já emite. Não lê pixels, não consulta periodicamente e não grava preferência. Cor inválida no meio de uma troca: vale a última boa; sem nenhuma, o azul da 0.7.5.

## O que mudou

| Função | Onde | Meta |
|---|---|---|
| Preenchimento e foco | botão principal, disco ligado, chave, dia selecionado, anel de foco | 3∶1 com o vidro |
| Símbolo sobre o preenchimento | branco no claro, `#111E29` no escuro | 4,5∶1 |
| Barra | brilho, volume, posição, volume da miniatura | 3∶1 com o vidro e com o trilho |
| Texto e símbolo fino | hoje no calendário, estado em destaque, Não perturbe, repetir ligado | 4,5∶1 |

Só a luminosidade muda, um passo por vez; o matiz fica. Cinza continua cinza. Não há "seleção suave" própria para recolorir: os realces ao passar o mouse são neutros.

**O calendário tinha azuis próprios**, fora do arquivo comum; agora usa os mesmos papéis. **Não mudaram:** vidro, textos, cartões, capa, mudo, ícones do topo e indicadores da Dock. **Aviso de saída:** o âmbar foi mantido e o símbolo ganhou um contorno. O verbo "Cancelar saída" e o título "Encerramento pendente" já estavam lá.

**Fica de fora, para decidir depois:** a Central de *Aplicativos* usa um verde-água fixo, que este roteiro não incluiu.

## Medições

**Na conta:** 46.656 combinações (5.832 cores, dois temas, quatro níveis). Mínimos: 3,10 no preenchimento, 4,60 no símbolo sobre ele e 3,10 na barra contra o trilho na faixa comum de fundos. O matiz desvia no máximo 1,9°.

**Na tela:** 74 cenas com pixels reais, sem texto, sombra ou borda. Oito cores (dourado, azul, creme, branco, preto, cinza, amarelo e vermelho) sobre papel branco e preto; dourado e azul também sobre cinza. O dourado foi medido nos quatro níveis e sem desfoque.

| Par | Mínimo medido | Caso |
|---|---|---|
| Disco × vidro | **3,027** | escuro, papel branco, vermelho, Alto |
| Botão × vidro | 3,106 | claro, papel preto, cinza, Médio |
| Chave × vidro | 3,371 | escuro, papel branco, vermelho, Alto |
| Posição da mídia × vidro | 3,506 | claro, papel preto, azul, Alto |
| Barra × vidro | 3,822 | escuro, papel branco, vermelho, Alto |
| Símbolo × preenchimento | 4,638 | claro, dourado, Desativado |
| Barra × trilho, sólido e papel cinza | acima de 3 | conferido em todos os casos |
| **Barra × trilho, papel preto ou branco puro** | **2,690** | claro, papel preto, azul, Alto |

**Exceções**

1. **Barra × trilho nos extremos:** 2,69∶1. Ali a posição é dita pelo cursor e pelo número ao lado (na Mídia, pelos tempos). O azul da 0.7.5 ficava em 2,38∶1, na conta.
2. **Texto em destaque:** 4,5∶1 na faixa comum de fundos e no mínimo 3,57∶1 com preto ou branco puros atrás. Exigir 4,5 também ali o tornaria quase preto ou branco. O texto de apoio já aprovado tem a mesma limitação (3,40∶1 no escuro). São contas, não pixels.
3. **Âmbar do aviso no claro:** cerca de 3,1∶1 no pior caso, na conta. O título ao lado diz o mesmo por escrito.
4. **Barras nativas do Volume e do Bluetooth:** continuam as do KDE, com contraste baixo (1,28∶1 nos prints do PC). É assunto da opção C.

## Decisão para a direção: o tom

Garantir 3∶1 com uma janela preta ou branca atrás do vidro pede tons mais fortes que os da prévia. O azul da 0.7.5 já tinha essa folga. A prancha 06 compara, em simulação.

| Vidro Médio | Prévia | **A · usado nesta rodada** (vale em qualquer fundo) | B · só na faixa comum de fundos |
|---|---|---|---|
| Dourado, claro | `#8C7223` (2,32 no pior fundo) | `#735E1D` (3,15) | `#7E671F` (2,74) |
| Dourado, escuro | `#B1912C` (1,72) | `#DEC77C` (3,10) | `#D2B24B` (2,52) |
| Azul do papel noturno, escuro | não se aplica | `#BBC9E4` | `#A2B5DA` (2,51) |

O custo de A: no claro o dourado puxa para o marrom, e no escuro as cores frias ficam lavadas, mais ainda em Alto. B conserva mais a cor e perde a garantia nos extremos. **Recomendo A** por enquanto, porque mantém a leitura que a base já tem. Trocar para B é mudar um número.

## Ensaios

| Frente | Resultado |
|---|---|
| Mesma cena, antes e depois | Geometria idêntica; Volume nativo sem nenhum pixel diferente |
| Trocar a cor com Mídia ou Central aberta | Na hora; reabertura igual |
| Cor do papel de parede | Igual à do Plasma em dois papéis |
| Tema manual e automático (relógio adiantado) | Estilo no nível certo e mesma cor do Plasma, com painel aberto na virada |
| Calendário | Hoje, selecionado e foco continuam distintos |
| Aviso de saída | Simulado; nenhuma sessão encerrada |
| Dock, miniaturas, clique, espera, comandos de mídia | Sem mudança; comandos só na fonte escolhida |
| **Estilo externo durante a prova** | A automação cede e não reescreve nada. `voltar` preservou a escolha |
| **Nomes das oito variantes** | Agora claros: "SerraOS claro · vidro alto" etc. Aparecem na lista de estilos do KDE |
| Trabalho em repouso | 0 ms de processador em 60 s; nenhuma releitura |
| Volta à 0.7.5-1 | Configuração igual e azul original de volta |

Na revisão final, 113 conferências sem falha, em seis VMs. A parte de estados precisou ser refeita porque interrompi cedo demais uma máquina lenta.

**Corrigido no caminho:** na primeira montagem os preenchimentos saíram quase transparentes, por um valor de opacidade errado. As medidas de tela pegaram o defeito; a checagem de erros do diário, não.

## Limites e pendências

- **Aviso aberto na troca de tema com Desativado:** o vidro Médio apareceu por 0,2 a 0,3 s nas duas trocas da revisão final. Comportamento anterior, mantido.
- **Estilo externo:** a cor passa a ser a daquele estilo (com Breeze Dark, `#496FB6`), e a moldura e o cabeçalho da bandeja também.
- A prova 0.3.0 da bandeja **precisa** desta cor instalada: sobre a 0.7.5-1 pura, a barra da Mídia fica branca. Por isso a imagem "Mídia · antes" vem do ensaio anterior, com a mesma cena.
- O comando `plasma-apply-colorscheme --accent-color` do KDE avisa os programas antes de gravar, e a cor só vale na troca seguinte. O ensaio usou o serviço interno do Plasma; a tela de Configurações não foi clicada.
- Segundo monitor, leitor de tela, foto como fundo nas medidas numéricas e hardware real: não ensaiados.
- Para a etapa de controles: opção C, dicas Breeze, rótulo da grade, "Contacts" e gesto de toque.

## Recomendação

Aprovar a cor na VM e escolher entre A e B. Depois, um teste curto no PC junto com a bandeja, antes de integrar os dois na mesma candidata.

## Imagens (pasta `VM`)

01 e 02: antes e depois, claro e escuro · 03: calendário e foco · 04: aviso de saída e miniaturas · 05: outras origens da cor · 06: escolha do tom (simulação).
