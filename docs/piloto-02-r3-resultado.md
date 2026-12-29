# SerraOS · Pure Glass · Piloto 02 · Rodada 3 · Resultado

**29/12/2026 · Retorno do Claude para a direção e Fernando · candidata 0.7.9 só na VM · nada publicado, PC sem mudança (0.7.8-1)**

## Em resumo

**A candidata 0.7.9 passou na VM e pode ir para publicação, se Fernando aprovar.** Com o Firefox tocando, "Mudo", 0%, volta do som e microfone aparecem certos nas duas ordens de carga. Atualizar e voltar preserva volume e preferências. Nenhuma queda do Plasma em dez execuções de VM.

## Identidade

| | |
|---|---|
| Revisão do pacote | ramo `candidata-079`, `4837495` (os commits seguintes, até `4104b35`, só mexem nos ensaios) |
| Pacote | `serraos-pure-glass-0.7.9-1-x86_64.pkg.tar.zst` |
| SHA-256 | `1de2e7f339a5b34846215b3f30311b5e9b18ae31b8243a6a8c7f1d5f5f619b12` |

- **O que entrou:** o módulo dos indicadores e a ligação dele ao miniaplicativo invisível da bandeja. Nenhum arquivo da 0.7.8-1 saiu. As demais bibliotecas foram só recompiladas.
- **Desenho e leitura:** os arquivos de desenho, fundo, símbolos e leitura do som são os da 0.1.1 (nos símbolos, só um comentário mudou). A forma de vestir a janela nativa também não mudou, então **os aceites do brilho do Dell e do jogo continuam valendo**.
- **Sem a prova separada:** o pacote só a cita como incompatível, para as duas nunca ficarem juntas.

## Conflito de carregamento

| Situação, com vídeo no Firefox | Resultado |
|---|---|
| Reprodutor já carregado, indicadores entram depois | Certo |
| Plasma inicia com o vídeo tocando | Certo |
| Indicadores primeiro, Firefox depois | Certo |
| Sessão nova | Certo |
| Controle: forma antiga da leitura, reprodutor antes | Repete a falha do PC, com o erro de `GlobalConfig` |

"Certo" quer dizer: "Mudo" com o nível guardado, 50% na volta, 0% sem mudo, "Microfone silenciado" e "Microfone ativado", cada um comparado com o servidor de som. O diário registra a leitura do som carregada, sem conflito. A bateria rodou duas vezes, com o mesmo resultado.

## Microfone

Com o Firefox tocando, o texto final conferiu com o estado real em todas as sequências, três vezes cada.

- **Ajuste seguido de reativação: o percentual não substituiu a confirmação.** Ajustar, silenciar e reativar, com 0,1 a 0,6 s entre as teclas, terminou sempre em "Microfone ativado".
- **Comportamento do KDE:** mexer no nível com o microfone silenciado pela tecla já o reativa. A tecla seguinte, então, silencia.
- **Transição curta que resta:** a tecla do KDE às vezes avisa um estado que ainda não vale. Aparece "80%" ou "Microfone ativado" por cerca de 0,15 s, e o indicador corrige. Vi isso só em sequências rápidas ou quando o microfone foi silenciado pelas Configurações e depois acionado pela tecla.

## Atualização e volta

**Não precisa ativar nada.** Os indicadores vêm com os painéis da bandeja, já ligados no PC.

| Passo | Comando |
|---|---|
| Instalar, depois de publicada | `sudo pacman -Syu` e reiniciar |
| Voltar à 0.7.8-1 | `sudo pacman -U https://github.com/NandoferSilva/serraos/releases/download/repo/serraos-pure-glass-0.7.8-1-x86_64.pkg.tar.zst` e reiniciar |
| Só voltar ao indicador do Plasma | `serraos-pure-glass indicadores voltar` (para desfazer, `ativar`). Vale na hora |

O terceiro comando é um acréscimo meu, para trocar só o indicador sem trocar o pacote.

- **Percurso feito:** 0.7.8-1 → 0.7.9-1 → 0.7.8-1 pelo `pacman`, com a VM reiniciada em cada passo.
- **Preferências:** bandeja, miniaturas, Central, topo e configurações iguais em todos os passos. Na volta, 232 arquivos, nenhum alterado.
- **Volume preservado:** saída em 37%, segunda saída em 55% e microfone em 63%, iguais antes e depois de instalar, reiniciar e voltar. A 0.7.8-1, reiniciada sem atualizar, deu os mesmos números. Com o som parado, abrir o Plasma com a candidata não gerou nenhuma mudança na saída nem na entrada.
- **Os 40 → 60% do PC** não se repetiram e seguem sem causa atribuída.

## Estabilidade e integração

- **Quedas:** nenhuma. Nenhuma biblioteca foi trocada com o Plasma aberto pelos ensaios.
- **Janela única e foco:** uma janela só, o clique passa para baixo e o teclado continua no programa, também em tela cheia.
- **Peças ausentes:** sem o módulo inteiro, o indicador é o nativo, a bandeja segue a do SerraOS e fica um aviso no diário. Sem a leitura do som, só zero e mudo usam o texto do Plasma.
- **Bandeja:** a bateria do Piloto 01 passou inteira (17 de 17), pois a bandeja é a parte compartilhada que mudou.
- **Local:** os 69 testes e mais três novos, 72 de 72.

## Exceções

Todas as conferências terminaram certas, mas nem todas de primeira:

| O que falhou | Explicação |
|---|---|
| "Aviso inesperado no diário", em quatro VMs | Era o meu próprio registro de carga. O filtro foi corrigido, e nas quatro não havia outro aviso |
| Volume "mexido" ao abrir o Plasma | O ensaio contava qualquer aviso do servidor. Os níveis não mudaram, e com o som parado não houve aviso |
| Microfone, 12 conferências da segunda passada | Eu esperava que a tecla reativasse. O KDE silencia nesse caso, e o indicador estava certo |
| **Um indicador nativo ausente numa foto** | **Causa não confirmada.** Foi já de volta à 0.7.8-1, sem os indicadores do SerraOS. Na repetição apareceu na primeira tentativa. Lembra o caso da R1, também visto sem a prova |

O último item reforça o teste da tecla de volume logo após entrar.

## Tempo

| Etapa | Duração |
|---|---|
| Integração e testes locais | 6 min |
| Montagem do pacote, com uma tentativa perdida por um caminho errado no ensaio | 15 min |
| Primeira passada, seis VMs, com a cena crítica primeiro na dela | 16 min |
| Repetição de três VMs, mesmo pacote | 16 min |
| Microfone passo a passo, mesmo pacote | 14 min |

## Recomendação

**Publicar a 0.7.9-1, com a aprovação de Fernando,** e fazer no PC só os dois itens reservados:

1. Reiniciar e usar uma tecla de volume logo após entrar: um indicador só.
2. Com o Firefox tocando, silenciar pelo teclado: "Mudo", com o nível anterior atenuado. Reativar e deixar volume e estado como estavam.

**Evidências** em `SerraOS-Piloto-02-R3-Evidencias.zip`: um recorte do mudo com o Firefox tocando e o registro da ordem de carga.
