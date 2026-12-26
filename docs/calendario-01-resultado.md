# SerraOS Pure Glass · Calendário · Rodada 1 · Resultado na VM

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**É viável, sem perder função e sem alterar o KDE.** O calendário do Estudo 01 abre no clique da hora que já existe, na VM, sobre a base 0.7.1. Ao desativar a prova, o calendário do Plasma volta. Nada foi publicado, e o PC não foi tocado.

## 1 · O que existe hoje

- **O relógio já é nosso.** É o componente `org.serraos.topo.relogio`, do Pure Glass. Só o popup é do Plasma, com a grade de calendário nativa dentro.
- **Funções em uso:** clique, dica com a data, menu de contexto e acionamento por Tab e Espaço. O popup nativo tem Dias, Meses, Anos e Hoje.
- **Agenda, feriados, calendário alternativo e fusos extras:** nenhum está ligado no nosso relógio, então não há nada disso a perder.
- **Região no perfil da VM:** português do Brasil, com domingo na primeira coluna.

## 2 · Mecanismo escolhido

O relógio continua o mesmo, no mesmo lugar. Muda só o que o clique abre: um painel próprio em QML, com o material, as cores e os níveis de vidro da Central de Controle.

| Parte | De onde vem |
|---|---|
| Janela, desfoque e datas | Interfaces públicas: LayerShellQt, KWindowSystem e Qt |
| Base do miniaplicativo e dica | Biblioteca pública do Plasma, já usada na 0.7.1 |
| Virada do minuto, retomada e fuso | Relógio nativo do Plasma (`org.kde.plasma.clock`), **interno e sem garantia de estabilidade** |
| Grade nativa do calendário | **Deixa de ser usada**; também era interna |

O saldo é o mesmo: sai uma dependência interna e entra outra. Se o relógio nativo mudar numa versão futura do Plasma, o relógio do topo precisará de ajuste, e a VM é o lugar para perceber isso antes do PC.

**Reversão:** a prova coloca uma cópia do relógio na pasta do usuário, e o Plasma a usa no lugar da original. Desativar apaga essa cópia e reinicia só o Plasma. Nenhuma configuração é alterada.

## 3 · Observado na VM

A última passada teve 64 verificações. 63 passaram, e a outra foi um erro do meu critério: ele procurava a janela pelo título, que o KDE não informa. Pelos números registrados, o cartão ficou em x 1104, y 44, com 352 px de largura, igual ao estudo.

| Área | Resultado |
|---|---|
| **Posição** | Centralizado sob a hora, que não se moveu nem mudou (diferença zero) |
| **Abrir e fechar** | Abre em hoje. Fecha com outro clique, Esc, clique na área de trabalho ou em uma janela |
| **Janela de destino** | Recebe o mesmo clique que fecha o calendário. Com Esc, o foco volta para ela |
| **Central de Controle** | Abrir uma fecha o outro, nos dois sentidos |
| **Dica** | Continua ao apontar e some com o calendário aberto |
| **Datas** | Cinco e seis semanas, 29/02/2028, e 31/01 → 28/02 → 31/03 |
| **Meses e anos** | Título, seleção, setas e recuo por Esc como no roteiro |
| **Teclado** | Setas, Page Up/Down, Shift, Home/End e Tab com uma única posição na grade |
| **Vidro** | Desfoque conferido depois do login. Transparente em Baixo, Médio e Alto, sólido ao desativar ou sem o efeito, e volta depois |
| **Texto a 150%** | Cresce por igual, centralizado, com cinco e seis semanas |
| **Região** | Com datas em alemão, a semana começa na segunda e os nomes acompanham |
| **Fuso e mudança de dia** | Hora e "Hoje" acompanharam em segundos. Outra data escolhida foi mantida |
| **Retomada** | Depois de cerca de dois minutos de suspensão, a hora estava certa poucos segundos após voltar |
| **Fechado** | Só a atualização da hora, uma vez por minuto |
| **Volta** | Configuração, topo e popup do Plasma iguais aos do começo |

## 4 · Diferenças em relação ao estudo e à 0.7.1

- **Realce da hora:** segui o estudo, sem realce com o calendário aberto. Na 0.7.1, a hora fica realçada, e o botão da Central também. **É a única escolha visual que peço para confirmar.**
- **Animação de abertura:** o estudo tem uma de 0,14 s. Não a incluí: o roteiro não a pede, e a Central abre sem animação.
- **Data por extenso:** segue o formato da região do perfil. Em português, fica igual ao estudo.
- **Textos da interface:** "Hoje", "Escolha o mês" e "Escolha o ano" estão só em português, como o restante do SerraOS.
- **Desenho das letras:** há pequenas variações de suavização entre o navegador e o Plasma (`VM/16`).

## 5 · Simulado ou pendente

- **Simulado:** a meia-noite com o calendário aberto foi testada só no componente, com datas de teste. Na VM, a mudança de dia veio da troca de fuso, sem mexer no relógio.
- **Pendente no PC:** vidro com a placa de vídeo real, nitidez no monitor e retomada de uma suspensão real.
- **Não testado:** dois monitores, já que a VM tem um só. O código usa a tela do relógio clicado.
- **Não testado:** leitor de tela. Os nomes completos das datas e dos botões estão no componente, mas não foram ouvidos.
- **Não testado:** atalho global atribuído ao relógio.

## 6 · Recortes (`VM/`, a 100%)

- **01 a 08:** hoje, outra data, meses e anos, em claro e escuro, com o relógio visível.
- **09 a 14:** seis semanas, ano bissexto, foco no título, texto a 150% e semana começando na segunda.
- **15 a 17:** níveis de vidro, comparação com o estudo e popup do Plasma antes e depois.

A Dock, os indicadores, a lógica de mídia e o painel do OneDrive não foram alterados. **Parei aqui para a revisão.** Se for aprovado, sugiro incorporar o calendário ao Pure Glass, com janela e material únicos para ele e a Central, ensaiar na VM e só então levar ao PC, com a autorização do Fernando.
