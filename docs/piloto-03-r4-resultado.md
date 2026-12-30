# SerraOS · Pure Glass · Piloto 03 · Rodada 4 · Resultado

**30/12/2026 · Retorno do Claude para a direção e Fernando · 0.7.10-1 publicada e instalada no PC · correção 0.7.11-1 só na VM**

## Em resumo

**Dois dos três cenários passaram no PC. No do Não perturbe, o anel da cópia não apareceu.** O defeito é do topo, existe desde a 0.6 e não veio dos avisos novos. Reproduzi na VM e corrigi na candidata 0.7.11-1, que recomendo publicar para fechar a rodada.

## Os três cenários no PC

| Cenário | Resultado |
|---|---|
| 1 · Tema claro | **Aprovado.** A seta só abriu e fechou os detalhes, e o gráfico coube e ficou legível. O traço recolheu o aviso, a mesma cópia seguiu no histórico e voltou com Restaurar |
| 2 · Não perturbe durante a cópia | **Não passou.** Fernando: "o ícone de não perturbe sumiu e não ficou nada no lugar, só voltou quando a transferência terminou". A cópia terminou inteira, e o modo continuou ligado |
| 3 · Jogo em tela cheia | **Aprovado.** O aviso comum não apareceu, e o jogo manteve a tela cheia e os comandos |

## O anel que sumia

- **Causa:** para mostrar o nosso sino, o topo zerava o tamanho do sino do Plasma. O Plasma muda o mesmo valor ao ligar o Não perturbe. Se o sino já estava no topo, ele guardava o nosso zero e o devolvia ao anel da cópia.
- **Por que a VM não pegou:** nas rodadas anteriores não havia sino antes do Não perturbe. A minha verificação da R3 estava incompleta.
- **Outro efeito do mesmo defeito:** ligar o Não perturbe no meio de uma cópia podia deixar, depois, o sino do Plasma desenhado por baixo do nosso.
- **Correção:** o topo passa a esconder o ícone sem tocar nesse valor. É o método que a Central já usa no símbolo do Não perturbe. Nenhum desenho mudou.

| Conferência da 0.7.11-1 na VM | Resultado |
|---|---|
| Na 0.7.10-1, em sessão nova e com o sino no topo | O anel some, como no PC |
| Na 0.7.11-1: três sequências, nos temas claro e escuro | 22 de 22 leituras certas, com um símbolo só de cada vez |
| Regressão em seis VMs: avisos, cópia, foco, integração, bandeja e indicadores | 127 de 127, sem quedas |

A primeira versão da correção passou nessas seis VMs, mas quebrou o símbolo do Não perturbe. O ensaio dirigido pegou o erro, e ela foi descartada. Os números acima são da versão final.

## Publicação e PC

| | |
|---|---|
| Autorização | Fernando, em 30/12, às 4h42 |
| Pacote publicado | 0.7.10-1, revisão `033874d`, o mesmo da R3, só assinado |
| SHA-256 no canal | `9e6fd9512f036d559dcc8d161757af61d8f62d156c7db6c06416cfd8ec24cfd9` |
| Assinaturas | Pacote e índice válidos. O teste automático de instalação passou |
| Integridade no PC | 270 arquivos, nenhum alterado |
| Outros pacotes | O `pacman` atualizou mais 17 do Arch, entre eles a Mesa, de 26.3.2 para 26.3.3 |
| Preferências | Iguais: troca automática ligada, vidro Médio, avisos embaixo à direita, Não perturbe desligado. O tema passou de escuro para claro pela troca automática |
| Quedas e avisos no diário | Nenhum |

Não houve reversão, porque os avisos funcionam e o defeito é só do símbolo no topo.

## Candidata 0.7.11-1

| | |
|---|---|
| Revisão | `5730e6e`, no ramo `correcao-0711`. A diferença para a 0.7.10-1 é um arquivo do topo e o número da versão |
| SHA-256 | `ca694f2c0295f48a909416079f04ff082a9b5d296032b5c18b11057a83e0cad0` |

**Se for publicada, basta repetir no PC o cenário 2,** com um aviso já no sino antes de ligar o Não perturbe.

## Mantidos em acompanhamento

- Leitor de tela, ainda sem ensaio.
- Ação Anotar, na próxima atualização do Spectacle.
- Velocidade na legenda e no rodapé dos detalhes: verificar se são a mesma medição.

## Tempo

| Etapa | Duração |
|---|---|
| Publicação, ajudante e ensaio dele na VM | 25 min |
| Conferência no PC | 15 min |
| Diagnóstico e correção, em três passadas na VM | 1 h 55 min |

Uma das três passadas se perdeu por um erro meu no ensaio.

**Evidência** em `SerraOS-Piloto-03-R4-Evidencias.zip`: o topo antes e depois da correção, na VM.
