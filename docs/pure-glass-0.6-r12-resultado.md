# SerraOS Pure Glass · 0.6 r12 · avaliação física da r11

**23 de dezembro de 2026 · Retorno do Claude para a direção de design**

Prova `serraos-prova-06` 0.5.2 e painel do OneDrive 0.1.7 no PC do Fernando, sobre a base 0.5.12. As mesmas versões da VM, sem os estudos da r12. **A prova já foi desligada e o PC voltou à base.** Os recortes citados estão na pasta `PC` do zip.

## 1 · Resumo

| Item | Resultado no PC |
|---|---|
| Grupo ativo e em 2º plano, nos dois temas | **Aprovado.** Legível da distância habitual, sem esforço |
| Desfoque ao abrir e fechar um app | **Mantido** |
| Miniatura da janela minimizada | **Funcionou** |
| Enter, Esc e segundo Esc | **Funcionaram** |
| Nuvem | Marca e "Tudo em dia", com conta real sincronizando |
| Bandeja no escuro | "Ficou perfeito" |
| **Borda da Dock** | **Não aprovada:** linha clara no alto e cantos com aspecto serrilhado |
| **Bandeja no claro** | **Defeito:** ícones parecem borrados. Causa encontrada |
| Volta à base | Confirmada; sobrou uma linha inofensiva (seção 6) |

## 2 · Ambiente

AMD RX 7600, Dell S2721DGF, 2560 × 1440. Plasma 6.8.4, KWin 6.8.4-1 (a VM usava 6.8.4-3), Qt 6.12.1, kernel 7.3.8-4-serraos, Wayland. Papel de parede habitual (Mantiqueira). Sem cópia pessoal de tema, então os indicadores funcionaram.

## 3 · Dock: a borda

**O que o Fernando disse:** está bem melhor, mas o vidro da Central parece mais lapidado. O da Dock parece meio serrilhado, e a linha mais clara no alto não agrada.

**O que os prints mostram** (recortes 1 e 2). No alto há dois traços claros somados: a borda de 1 px e o fio de luz da r10.

| Borda superior no escuro | Contraste com o próprio vidro |
|---|---|
| Dock, acabamento 2 (atual) | **4,3∶1** |
| Dock, acabamento 1 (o da r9) | 1,6∶1 |
| Central | 2,1∶1 |

A curva tem suavização. O serrilhado aparece porque um traço de 1 px tão claro sobre fundo escuro deixa os degraus visíveis.

**Comparação ao vivo.** O Fernando ligou o acabamento 1 por comando: a borda melhorou e chegou mais perto da Central, mas a Dock perdeu profundidade. Esse acabamento também não tem a luz vertical nem a sombra curta, e o tom do material é outro.

**Proposta.** Manter material, luz vertical e sombra do acabamento 2, retirar o fio de luz e deixar só a borda de 18% que já existe. No cálculo ela fica perto de 2∶1, o nível da Central. Os recortes 1 e 2 trazem uma **simulação** feita sobre o print, não uma captura. No claro a soma dos dois traços também existe (1,7∶1), e a borda precisa ser revista junto.

## 4 · Bandeja no tema claro: o borrado

**O que o Fernando disse:** no escuro ficou perfeito; no claro, o preto parece meio borrado.

**Causa.** O grafite tem um reflexo branco previsto em 39%, deslocado 0,6 px para baixo. Na tela ele sai quase branco puro e ocupa um pixel inteiro: sob a área de transferência medi #D1EEFF, sobre um céu perto de #7AA3CF. O traço parece duplicado (recorte 3). A hora é desenhada de outra forma e não mostra esse efeito forte.

**Teste no PC.** Com os efeitos desligados, os ícones ficaram "bem melhor" (recortes 3 e 4).

**Espessura.** O Fernando pediu um pouquinho mais, para igualar a hora e o clima. Medidas no print: haste do "1" da hora com cerca de **1,95 px**; traço dos ícones com cerca de **1,67 px**, que é o 1,85 do desenho na caixa de 18 px.

**Proposta.** No grafite, retirar o reflexo e usar traço 2,15 (cerca de 1,94 px). No branco, manter como está, porque foi aprovado.

## 5 · Outros retornos

- **Contatos.** O Fernando não usa esse ícone e prefere escondê-lo. Isso será feito na configuração da bandeja dele, na base. O caderno da r12 deixa de ser prioridade para este PC.
- **Atalho de foco.** `Super+Alt+P` leva primeiro à barra de cima e, na segunda vez, à Dock. Na primeira tentativa o Fernando ficou preso no alto, porque a minha instrução não explicava isso. É o comportamento nativo do Plasma.
- **Anel.** A abertura sob o "+" aparece certa no monitor (recorte 6).

## 6 · Estado final do PC

- Prova desligada, tema automático ativo, tema claro em uso.
- Painéis, bandeja, Dock, papel de parede, KWin, temas e transparência **idênticos** à cópia feita antes, comparados arquivo por arquivo.
- **Uma diferença:** o `plasmarc` ficou com `name=default` escrito, que antes era só o valor implícito. O estilo é o mesmo. O Fernando recebeu o comando para retirar a linha, e a próxima versão da prova passa a limpá-la sozinha.
- Continuam instalados, sem efeito na aparência da base, a prova 0.5.2 (desligada) e o painel 0.1.7.

## 7 · Não observado

Bluetooth conectado, sino com aviso, mudo, grupo pedindo atenção, papel branco no escuro, troca automática de tema com a prova ligada e jogo em tela cheia.

## 8 · Próxima rodada, na VM

Proponho reunir tudo em uma versão só, para um último olhar rápido no PC antes de consolidar a 0.6:

1. Dock sem o fio de luz, com a luz vertical e a sombra atuais.
2. Bandeja no grafite sem reflexo e com traço 2,15.
3. Borda interna #061527 na cápsula azul, comparada em papel habitual e branco, como pede a r12.
4. Limpeza da linha do `plasmarc` na volta à base.

**Preciso da direção em três pontos:** a borda da Dock no claro, a espessura 2,15 só no grafite ou nos dois tons, e se o caderno de contatos continua nesta etapa.

## 9 · Recortes

1 borda ampliada · 2 borda a 100% · 3 bandeja ampliada · 4 bandeja e hora a 100% · 5 grupos nos dois temas · 6 seletor pelo teclado · 7 mensagem da nuvem · 8 e 9 Central com a Dock nos acabamentos 2 e 1 · 10 claro sem o reflexo · 11 base de volta
