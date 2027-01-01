# SerraOS · Piloto 06 · R1 · Painéis de hardware

**Resultado: os três destinos são painéis de verdade do Plasma, e os três receberam o acabamento da 0.7.16-1 sem mudar o que fazem.** Prova só na VM. Nada foi publicado e nada mudou no PC.

O roteiro pedia o aceite visual de Fernando antes da VM. Ele enviou os arquivos sem comentário, e segui por ser uma prova descartável. **O aceite visual continua em aberto.**

- **Candidata:** `serraos-pure-glass 0.7.17-1`, revisão `fb10022`, ramo `candidata-0717`, sobre a 0.7.16-1
- **Conferências:** 8 VMs, 56 conferências, todas aprovadas na versão final dos ensaios
- **Voltar atrás:** `serraos-pure-glass aparelhos voltar`, só para estes três e na hora
- **Tempo:** cerca de 2 h 20 min, a maior parte em espera de VM

## Por destino

| Destino | Quem fornece | Adaptado | Ficou nativo | Não dá para verificar aqui |
|---|---|---|---|---|
| **Discos e dispositivos** | Painel da bandeja (Plasma) | Cartão, separadores, nome em até duas linhas, barra de espaço usado, botões, foco | Textos, unidades (MiB/GiB), ações, mensagens e avisos no ícone | Unidade física, disco óptico, câmera ou celular |
| **Gerenciamento de energia** | Painel da bandeja (PowerDevil) | Um cartão por grupo, chave à direita, barra de perfil, barra de bateria, botões | Os perfis numa barra de três posições, textos e avisos | Perfis reais do processador, bateria física, efeito no consumo |
| **Configurações da tela** | Painel da bandeja (KScreen) | Dois cartões, botões de disposição, chave à direita | Cinco disposições só com ícone e dica; aviso de uma tela só | Dois monitores físicos |

Nenhum deles é atalho para janela externa. O botão do cabeçalho é que abre as Configurações do Sistema.

## Onde o estudo e o Plasma divergem

São decisões de desenho. Em todas, mantive o que o Plasma oferece:

1. **Perfil de energia.** O estudo mostra três linhas com marca. O Plasma usa uma barra de três posições. Três linhas pediriam um controle novo no lugar do nativo.
2. **Desenho dos monitores.** O painel do Plasma não informa nome, posição, resolução nem frequência. Desenhar isso exigiria outra fonte de dados, então não há diagrama.
3. **Modo de exibição.** São cinco botões com ícone, e não três linhas. O painel também não marca qual disposição está em uso.
4. **"Conectado à tomada".** Num computador sem bateria, o Plasma não dá essa informação. O cartão não existe.
5. **Abrir e Ejetar lado a lado.** O Plasma mostra uma ação principal por vez: "Montar e abrir" e, depois, "Remover com segurança". "Abrir com o gerenciador de arquivos" fica ao expandir o item.
6. **Espaço.** O Plasma escreve "livres de", e não "usados de". A barra usa os mesmos números e mostra o usado.

## O que foi exercitado

**Discos**, com duas unidades virtuais descartáveis, uma delas com nome de 69 caracteres:

- Montar e abrir monta de fato. O destino foi conferido pelo ponto de montagem, e a janela do gerenciador aparece na foto
- A barra bate com o tamanho e o espaço livre informados pelo sistema
- Com um arquivo aberto, a remoção é recusada: aparece a mensagem do Plasma, a unidade continua montada e nada anuncia sucesso
- Fechado o arquivo, "pode ser removido com segurança" só aparece com a unidade desmontada. A outra não muda
- Seta e Enter montam a unidade pelo teclado

**Energia:**

- Bloqueio manual ligado e desligado; o pedido de um aplicativo aparece à parte, com nome, motivo e "Desbloquear"
- Perfil trocado pelo ponteiro e pelo teclado, com volta ao equilibrado
- Desempenho pedido por um aplicativo, com o nome dele, e volta ao soltar

**Telas:**

- Uma tela: disposições desativadas, com a explicação do Plasma. Modo de apresentação ligado e desligado
- Segunda saída virtual: espelhar e estender à direita, pelo painel, conferidos no sistema. Retirada a saída, o painel volta ao aviso de uma tela
- O painel não tem confirmação nem contagem para reverter. Isso existe só nas Configurações do Sistema, que não foram tocadas

**Nos três:**

- Ida e volta pela grade
- 144 leituras de contraste no pior fundo, nos dois temas e em três níveis de vidro. O menor texto deu 4,66
- Parados, consumo igual ao do Plasma e nenhum trabalho repetido
- Os outros sete painéis comparados ficaram iguais aos da 0.7.16-1. O mesmo cálculo acusa mudança nos três novos, então os recortes contêm os painéis
- `aparelhos voltar`, `controles voltar` e a volta à 0.7.16-1 devolvem as imagens de antes. Preferências iguais, diário sem erros

## O que é simulação

- **Perfis:** a VM não tem suporte. Um serviço de teste informou três perfis ao PowerDevil, que é o real.
- **Bateria:** a de teste do próprio kernel, com números inventados.
- **Segunda tela:** uma saída virtual, ligada à força.

O painel e a conversa com o sistema são os de verdade nos três casos. O hardware não é.

## Exceções e observações

- **Nome longo com a unidade montada** ainda é cortado na segunda linha em 100%, porque divide a linha com "Remover com segurança". Em 150%, o botão desce e o nome ganha a linha toda.
- **A mensagem de remoção recusada** fica numa coluna estreita, em quatro linhas. Lê-se inteira. Pode ganhar largura numa próxima rodada.
- **"Não disponível"**, no perfil, continua apagado como no Plasma. A frase de baixo explica. Ficou fora da conta de contraste por ser texto desativado.
- **"Balanceado"** e **"Layout de tela"** são traduções do Plasma.
- **A lista vazia** abria 66 px mais alta na primeira vez. Corrigido na candidata.
- **Dois ensaios meus não provavam o que diziam** na primeira passagem: o pedido de perfil era barrado pelo sistema, e o clique caía fora com duas telas. Refeitos.
- A falta isolada de leitura do som não reapareceu.

## Recomendação

Aprovar os três como estão, com a barra nativa de perfis e sem o diagrama de telas. Fernando precisa avaliar:

1. A barra de três posições no lugar das três linhas
2. Os cinco botões de disposição no lugar do diagrama
3. O botão de remover na linha do nome em 100%

Antes de publicar, faltam a bateria completa das rodadas anteriores sobre a 0.7.17-1 e a autorização de Fernando no chat. No PC, bastariam um pendrive, a troca de perfil e a abertura do painel de telas.

Imagens em `VM/`: `1-antes-e-depois.png` e `2-estados.png`.
