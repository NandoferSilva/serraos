# SerraOS Pure Glass · 0.7 r2a · etapa 1: Central de Controle só leitura

**24 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A etapa 1 está pronta na VM e parada para revisão.** O painel lê os estados reais, acompanha mudanças feitas por fora e não envia nenhum comando ao sistema. Nada foi instalado no PC do Fernando.

- **Resultado do ensaio final:** 38 de 39 verificações passaram. A que falhou é a comparação do topo depois de desativar: o único ponto diferente era o símbolo do clima, que o próprio tempo atualizou durante o ensaio. Na rodada anterior, com a mesma versão, o clima ficou igual e só mudou o símbolo do volume, que o meu teste havia baixado.
- **Como ler as capturas:** o nome diz `real` ou `simulado`. A VM não tem Bluetooth, e o volume "real" é de uma saída de som virtual que criei para o ensaio. O brilho da VM é por software; o do Dell, por DDC/CI, fica para a etapa 3. As imagens vêm das duas últimas rodadas, com o mesmo pacote.

## 1 · O que revisar primeiro

1. **Tela principal real:** `VM/01`, `02` (inteiras) e `03`, `04` (recortes a 100%). É a variante sem Bluetooth, com 336 px.
2. **Variante completa e páginas, simuladas:** `VM/05`, nos dois temas.
3. **Vidro e modo sólido:** `VM/06`. Da esquerda para a direita: Desativada, Baixo, Médio, Alto e KWin sem desfoque.
4. **Não perturbe no topo:** `VM/10` (100%) e `VM/11` (300%). De cima para baixo, em cada tema: desligado, ligado, ligado com a Central aberta, ligado com ela fechada e desligado.

## 2 · Fidelidade à prévia

| Medida | Prévia | VM |
|---|---|---|
| Completa | 374 × 396 | 374 × 396 |
| Sem Bluetooth | 336 | 336 |
| Mínima | 201 | 201 |
| Topo, direita, raio | 44, 15, 21 | iguais |

**Diferenças que escolhi, para você aceitar ou corrigir:**

- **Fonte:** Inter, a mesma da Central de Aplicativos, no lugar da Noto Sans do HTML.
- **Botão do topo:** o traço tem o mesmo peso dos símbolos vizinhos da bandeja, que é um pouco maior que o do HTML.
- **Motivo longo do Não perturbe:** no bloco pequeno (sem Bluetooth) ocupa até duas linhas e depois corta com reticências (`VM/13`).

## 3 · Não perturbe no topo

**A bandeja nativa já mostrava o estado**, com um sino cortado no começo do grupo da direita. Reaproveitei esse item e troquei só o desenho pelo círculo com traço. Não há segundo indicador.

- **Aparece e some por aviso do sistema**, com a Central aberta ou fechada, nos dois temas.
- **Sem lacuna:** ao desligar, o topo volta idêntico, pixel a pixel, e o relógio não se move.
- **Sino preservado:** com aviso não lido e o modo desligado, aparece o sino do Plasma (`VM/12`).
- **Leitura inválida:** o círculo não aparece.

**Duas diferenças em relação ao roteiro:**

- **Dica.** Mantive a do Plasma: "Notificações · Modo não perturbe ativo; clique com o botão do meio para sair". Ela não diz "Não perturbe ativado" nem o motivo, que aparece só dentro da Central. Trocar o texto exigiria mexer no componente nativo.
- **Cópia ou download em andamento.** Pelo código do Plasma, esse mesmo item passa a mostrar o progresso, e o Não perturbe some do topo enquanto isso. Na Central ele continua correto. Não ensaiei esse caso.

## 4 · Verificações

| Item | Resultado |
|---|---|
| Botão 20 vezes | 20 aberturas e 20 fechamentos, nunca duas janelas |
| Teclado | Tab, Shift+Tab e foco visível. Abre com Super+Alt+P, Tab e Espaço |
| Esc | Volta um nível, depois fecha. O foco volta ao aplicativo anterior |
| Energia | Encerrar sessão, Suspender, Reiniciar, Desligar. Abre com o foco no título; Enter segurado ou repetido não escolhe nada |
| Clique fora | Aplicativo, área de trabalho, relógio, bandeja e Dock: fecha e o clique chega ao destino |
| Sombra | Não segura cliques |
| Sem comandos | Não perturbe, mudo, brilho, volume, Bloquear e as quatro ações de energia acionados; o sistema ficou igual. Os botões do Bluetooth ficaram fora, por falta de adaptador na VM |
| Mudança externa | Brilho, volume, volume a 125%, mudo e Não perturbe acompanhados com o painel aberto |
| Tela cheia | O painel não abre por cima nem captura o teclado. Se estiver aberto, fecha |
| Tema | Troca com a janela aberta, sem fechar |
| Escala 125% e texto a 150% | Sem corte (`VM/14`) |
| Repouso | 40 ms de processador por minuto antes, 50 ms depois. Memória do Plasma: 26 MB a mais nessa rodada |
| Reversão | Painéis, preferências e arquivos iguais aos de antes |

**Defeito encontrado e corrigido:** na primeira versão, fechar o painel no instante em que o botão do mouse era apertado fazia o Plasma perder o clique no relógio e na Dock. Agora ele espera soltar o botão.

## 5 · Limitações

- **Sem ensaio:** segundo monitor, Bluetooth real e Wi-Fi real. O PC do Fernando tem um só monitor.
- **Texto a 150%:** alguns símbolos do topo crescem mais que outros. A Central em si fica correta.
- **"Bloqueado pelo sistema"** nas ações de energia foi conferido só no desenho, fora da VM.

## 6 · Versões, ativação e reversão

SerraOS: `serraos-prova-07` 0.1.1 sobre `serraos-pure-glass` 0.6.0 e `serraos-visual` 0.8.0, que não foram alterados. Base: Plasma 6.8.4, KWin 6.8.4, Qt 6.12.1.

```
serraos-prova-07 ativar      # põe o botão no topo
serraos-prova-07 desativar   # restaura os painéis de antes
serraos-prova-07 estado
```

A prova está no repositório de pacotes, mas nenhum outro pacote a instala.

## 7 · Suspensão no PC, testada em 24/12

- **Funciona:** 1 suspensão, 0 falhas, 54 segundos em S3. Voltou pedindo senha.
- **Acorda só pelo botão do gabinete**, e o Fernando prefere assim.
- **Rede e OneDrive:** a internet demorou um pouco e o painel do OneDrive mostrou um erro passageiro. Vou ajustá-lo para esperar a rede.
- **Falta testar** a reconexão de um dispositivo Bluetooth.

As leituras estão em `PC/01` e `PC/02`.

## 8 · Para seguir à etapa 2

1. O desenho na VM está aprovado?
2. A dica nativa do Não perturbe pode ficar?
3. Durante cópias e downloads, o progresso pode ocupar o lugar do Não perturbe no topo?

A etapa 2 liga os comandos, ainda só na VM. Energia executa direto, sem confirmação, como o Fernando decidiu.
