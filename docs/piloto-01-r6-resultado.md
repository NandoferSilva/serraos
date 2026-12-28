# SerraOS · Piloto 01 · Rodada 6 — candidata integrada de cor e bandeja

28/12/2026 · Só na VM (2560 × 1440, Plasma 6.8.4) · **Pure Glass 0.7.6-1** sobre a base 0.7.5-1 · Ramo `candidata-076`, revisão `3e37220` · SHA-256 `1f56705e…aa1f` · Nada publicado, nada instalado no PC

## Resultado

**A candidata está pronta para a avaliação.** Cor e bandeja viraram um pacote só, sem componentes de prova. Os dois pares que faltavam passaram das metas: texto e símbolos finos em destaque ficam em **4,60∶1 ou mais**, e a barra contra o trilho em **3,09∶1 ou mais**, também com preto e branco puros atrás. O visual aprovado foi preservado em uso comum, por isso segui sem parar para uma comparação prévia.

## O pacote

- **Uma dependência a menos para errar.** Como a cor e a bandeja estão no mesmo pacote, a combinação da barra branca não existe mais.
- **Atualizar não liga a bandeja sozinha.** Entra a cor. A Mídia continua a do Plasma, inteira, até este comando, que segue o modelo da Central e das miniaturas:

```
serraos-pure-glass bandeja ativar
```

- **Os estilos vêm do pacote.** Na pasta do usuário ficam só atalhos. Um estilo pessoal continua valendo mais.
- **A volta** é `serraos-pure-glass bandeja voltar` e depois o pacote 0.7.5-1. Configuração, tamanho da bandeja, estilo e o azul da Central voltaram ao começo.
- **Volta fora de ordem.** Se o pacote antigo entrar antes, como ao iniciar uma cópia antiga do sistema, sobra um aviso no canto do topo (prancha 03). O comando fica guardado na pasta do usuário e desfaz tudo mesmo assim. Ensaiado.

## Leitura: o que mudou

| Par | Antes | Agora | Como |
|---|---|---|---|
| Barra × trilho | 2,69∶1 | **3,09∶1** | Trilho um pouco mais leve só nas barras, e tom da barra ajustado |
| Texto em destaque (hoje, Conectar) | 3,57∶1, na conta | **4,60∶1** | Um **calço**: um pouco mais do material do painel, só atrás do texto |
| Símbolo de Não perturbe ligado | mesmo caso | **4,69∶1** | Calço redondo |
| Repetir e Aleatório ligados | ver abaixo | **4,60∶1** | Calço sob o fundo do botão |

São pixels lidos na tela, exceto o 3,57. Não precisei neutralizar a cor nem mexer no vidro. O calço quase não aparece em uso comum (pranchas 01 e 04). Com preto ou branco puros atrás, ele se nota como um fundo suave (prancha 02).

**Correção à rodada 4.** Eu não tinha considerado o fundo próprio dos botões marcados. Neles o símbolo ficava em 3,6∶1 no sólido e perto de 3,0∶1 nos extremos, pela conta. Agora está coberto. No escuro com vidro Desativado, esse símbolo clareou um pouco: `#CCA732` → `#D6B858`.

**Preservado.** O disco e o botão do tom A são os mesmos `#735E1D` e `#DEC77C`. Nas dez cenas comparadas, Volume e calendário não mudaram. Na Central e na Mídia mudam as barras, o calço do Não perturbe e, no claro, a suavização de alguns textos. A geometria é a mesma, e a Dock não foi tocada.

### Mínimos nas 74 cenas (pixels)

| Par | Rodada 4 | Candidata |
|---|---|---|
| Disco × vidro | 3,03 | 3,03 |
| Botão × vidro | 3,11 | 3,11 |
| Chave × vidro | 3,37 | 3,37 |
| Posição × vidro | 3,51 | 3,73 |
| Barra × vidro | 3,82 | 4,12 |
| Barra × trilho | 2,78 | **3,19** |
| Posição × trilho | 2,69 | **3,09** |
| Símbolo × preenchimento | 4,64 | 4,64 |

Mais 28 cenas para hoje, Não perturbe e repetir, e 18 para a página Bluetooth da Central. **Na conta:** 46.656 combinações, com mínimos de 3,10 nos preenchimentos e barras e 4,60 nos textos, e matiz desviando no máximo 1,9°.

**O que continua abaixo da meta, sem mudança nesta rodada (contas).** O texto de apoio neutro, já aprovado, fica em 4,24∶1 no claro e 3,40∶1 no escuro nos extremos, em Médio. O âmbar do aviso de saída fica em cerca de 3,1∶1 no claro. Sugiro tratar os dois na opção C.

## Ensaios da candidata

| Frente | Resultado |
|---|---|
| Atualização, ativação, preferências e volta | Sem falha |
| Destaque manual, do papel de parede e na virada automática | Igual ao do Plasma |
| Quatro níveis na bandeja e fora dela; sem desfoque | Sem falha |
| Estilo externo | A automação cede; a escolha do usuário fica |
| Mídia por fonte, com Firefox e Haruna reais; altura da grade a 100% e 150% | Sem falha |
| Calendário, Central, Dock, miniaturas | Sem falha |
| Baterias de publicação da Dock | Clique 24/24, candidata 52/52, mídia 43/43 |
| Trabalho em repouso | Nada é relido |

**340 conferências em 14 VMs, 339 aprovadas.** A que falhou é do ensaio: a Área de transferência abre junto do ponteiro, e numa certa sequência ela nasceu onde o ponteiro estava antes. O ponto medido caiu fora dela. **A 0.7.5-1 faz igual**, conferido à parte.

**Piscada conhecida** (aviso aberto, troca de tema, Desativado): 0,12 e 0,17 s com vidro Médio. Continua existindo, sem piora.

## Experimento de tempo

| | Rodada 4 | Agora |
|---|---|---|
| Contraste, VM única | 27 a 32 min | — |
| Contraste, tema claro | — | 20,1 min |
| Contraste, tema escuro | — | 19,2 min |
| Bateria inteira, com fila e preparo | 34 e 37 min nas duas que terminaram, 6 VMs | **32 min, 14 VMs** |

- **Cobertura:** a união das duas VMs dá exatamente as mesmas 74 cenas, com 37 em cada tema. Os pares que não mudaram repetiram os mesmos mínimos.
- **Ganho real:** a leitura ficou pronta de 7 a 12 min mais cedo. **A bateria inteira não caiu para 25 min**, porque agora quem define a espera é a bateria de mídia da Dock (31 min). Com só as seis frentes da rodada 4 e a montagem do pacote, daria cerca de 28 min. Isso é conta, não medida.
- **Etapa curta antes:** 27 min, com a montagem. Mediu uma cena por tema em pixels e a volta, e a bateria usou o mesmo pacote. Os dois erros que ela mostrou eram do ensaio, não da candidata.
- **Repetições:** 21 min repetindo a VM que falhou, com o mesmo resultado. Eu deveria ter olhado a cena antes de repetir. Depois, duas rodadas dirigidas de 16 e 15 min acharam a causa. Nenhuma ferramenta travou.
- **Próximo ganho possível:** dividir a bateria de mídia, do mesmo jeito.

## Pendências

- **Só na VM:** virada automática com a candidata, aviso de saída (simulado) e volta fora de ordem.
- **Só na conta:** o visto que confirma "saída cancelada" passou à cor neutra do texto. Não vi essa tela nesta rodada.
- Segundo monitor, escala fracionada, leitor de tela e gesto de toque seguem sem ensaio.
- Redes, Brilho, Volume e Bluetooth nativos continuam com o desenho do KDE até a opção C.

## Recomendação

Publicar a 0.7.6-1, com a autorização de Fernando, e fazer uma conferência curta no PC. O que ele ainda não viu no PC é pequeno: o trilho mais leve, o calço e a ativação por comando. O resto do conjunto ele aprovou nas rodadas 3 e 5.

## Imagens (pasta `VM`)

01: aprovado e candidata, em uso comum · 02: fundos extremos · 03: volta fora de ordem e volta certa · 04: página Bluetooth em uso comum.
