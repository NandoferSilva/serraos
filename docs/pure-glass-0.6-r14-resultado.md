# SerraOS Pure Glass · 0.6 r14 · aprovação e consolidação no PC

**23 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A 0.6 está aprovada por Fernando e consolidada no PC.** Os recortes estão em `PC/` e `VM/`.

## 1 · Avaliação de Fernando

Feita no PC (RX 7600, Dell S2721DGF em QHD), com a prova 0.6.0 ligada, nos dois temas e com a Central aberta.

| Pergunta | Resposta |
|---|---|
| A borda da Dock ficou boa? Ainda há linha clara ou serrilhado? | "Sim, não percebo mais serrilhado" |
| A profundidade combina com a da Central? | "Sim, combina" |
| No claro, ícones e clima estão nítidos e com o peso da hora? | "Estão sim" |
| Aprova para fechar a 0.6? | "Agora está aprovado. Enfim chegamos numa interface homogênea" |

**Ajustes ativos na avaliação:** acabamento 3 da Dock, grafite 2,15 e branco 1,85 pela cor local, clima e separador sem reflexo no grafite, cápsula limpa, transparência Média. O separador não precisou de ajuste próprio.

**Contraste da borda superior da Dock, medido nos prints do PC:** 1,78 no escuro e 1,24 no claro. Na VM da r13 eram 1,73 e 1,22.

Durante a avaliação o clima mostrava a lua, que não tem nuvem. Por isso a base da nuvem em grafite foi conferida só na VM (recorte VM 1).

## 2 · O que foi consolidado

A prova deixou de existir como pacote separado. O que foi aprovado passou para dois pacotes definitivos:

| Pacote | Conteúdo |
|---|---|
| `serraos-pure-glass` 0.6.0 | Topo livre, Dock, lançador, símbolos da bandeja e Central |
| `serraos-visual` 0.8.0 | Indicadores da Dock, agora parte dos temas SerraOS Claro e Escuro |

- **Saíram do código** as opções de comparação: acabamentos 1 e 2, fio de luz, cápsula com borda, reflexo do grafite, branco 1 e tamanhos do lançador. Esses estudos ficam no histórico do repositório.
- **O estilo da Dock** agora vem do próprio tema global. Não há mais cópias de tema na pasta do usuário nem chave no `plasmarc`.
- **A base 0.5.12 é recuperável.** Layout, preferências e os dois pacotes antigos ficaram guardados no PC, e um comando devolve tudo.

## 3 · Ensaio na VM antes do PC

O ensaio partiu da mesma situação do PC: base 0.5.12 com a prova 0.6.0 ligada.

| Verificação | Resultado |
|---|---|
| Topo, Dock e Central iguais aos da prova, nos dois temas | **Iguais** nos três caminhos: a partir da prova, direto da 0.5.12 e do zero |
| Contatos escondidos após trocar o tema, reiniciar o Plasma e reiniciar a VM | **Mantidos**, com o Merkuro instalado |
| Troca automática de tema com a 0.6 | **Funcionou**, com o relógio da VM adiantado: claro às 13h, escuro às 21h |
| Volta à 0.5.12 | **Funcionou**: painéis idênticos e `plasmarc` sem a chave |
| Erros no diário | Nenhum |

**Como ler a comparação:**

- "Iguais" quer dizer diferença de no máximo 3 níveis em 255 por pixel, invisível a olho nu.
- Foram 74 verificações, com 70 aprovadas. As outras quatro acusaram uma janela do Konsole 2 px mais baixa ao lado da Central. Dentro da Central não havia diferença.
- Ficaram fora da comparação o ícone do clima, nos dois caminhos em que o tempo real mudou, e os ícones de pasta e de Configurações. O KDE pinta esses dois com a cor de destaque do papel de parede, que alternou entre dois tons também com a prova.

## 4 · Estado final do PC

| Situação | Estado |
|---|---|
| Prova 0.6 | **Removida** |
| Base | **Consolidada**: `serraos-pure-glass` 0.6.0 e `serraos-visual` 0.8.0 |
| Tema | Automático, escuro em uso às 22h05 |
| Transparência e cor do topo | Média e automática |
| Contatos | Escondidos só no perfil de Fernando, e continuam assim depois de reiniciar |

Fernando confirmou depois de reiniciar que está tudo igual ao aprovado. O papel de parede do último print é outro porque ele o trocou.

**Ainda não visto no PC com a versão consolidada:** o tema claro e a troca automática natural. A troca que ele observou no anoitecer de hoje foi na base 0.5.12, com a prova desligada.

## 5 · Pendências registradas

- **Contraste do azul:** 2,4∶1 em papel branco com tema escuro, no traço de uma janela e na cápsula do grupo. A solução deve atender aos dois.
- **Sem teste real:** Bluetooth conectado, sino com aviso, grupo pedindo atenção no PC, grupos com muitas janelas, escala fracionada e jogo em tela cheia com a 0.6.0. O teste de jogo foi com a prova 0.3.2.
- **Para a 0.7:** Central de Controle, calendário, estilo do seletor de janelas e ações de energia.

## 6 · Uma decisão para a próxima etapa

Uma instalação nova do SerraOS ainda abre com o layout antigo, de três ilhas, e o Pure Glass é ativado por comando. As ilhas já recebem os indicadores novos (recorte VM 3).

**O Pure Glass deve virar o padrão de instalações novas já, ou só depois da 0.7?** Recomendo esperar a 0.7: hoje só o PC de Fernando usa o sistema, e a Central de Controle ainda vai mexer no topo.
