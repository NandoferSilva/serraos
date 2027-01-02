# Etapas de construção

Cada etapa só começa quando o portão da anterior é cumprido e aprovado pelo Fernando.

| # | Etapa | Conteúdo | Portão | Situação |
| --- | --- | --- | --- | --- |
| 1 | Fundação | Repositório, fábrica de pacotes, assinatura e canal com atraso | Pacote assinado publicado | Concluída |
| 2 | Kernel e instalador | Kernel SerraOS e LTS, sistema base, instalador testado em VM | Instalador conclui numa VM | Concluída |
| 3 | Instalação no PC de testes | Medição da CachyOS, Secure Boot, criptografia TPM, snapshots | Volta de snapshot pelo boot funciona | Concluída |
| 4 | Interface | Tema, ilhas, fontes, papéis de parede, login, Central de Aparência, Claude Desktop | Tema e fontes aprovados | Concluída |
| 5 | Trabalho | VPN, DataGrip, Notepad Next, ONLYOFFICE, OneDrive, impressora | Um dia de trabalho completo | Em andamento |
| 6 | Jogos e mídia | Steam, Proton, Central de Jogos, MangoHud, ES-DE, codecs, Kdenlive | Benchmarks acima da CachyOS | Concluída (jogos) em 19/12/2026 |
| 7 | Extras | WhatsApp, Waydroid, VMs, widgets, Central do Sistema completa | Nenhuma pendência aberta | — |

## Etapa 1 — Fundação

Os dois últimos itens são testados automaticamente pelo workflow `verificacao.yml`, num Arch limpo.

- [x] Estrutura do repositório
- [x] Repositório criado no GitHub
- [x] Chave de assinatura gerada; pública no pacote `serraos-keyring` (fingerprint em `chaves/`)
- [x] Parte privada cadastrada como segredo `SERRAOS_CHAVE_PRIVADA`
- [x] Fábrica publica `serraos-teste` e `serraos-keyring` assinados no release `repo`
- [x] Canal guarda a foto diária dos índices do Arch
- [x] pacman instala `serraos-teste` verificando a assinatura (portão) — verificado num Arch limpo em 12/12/2026
- [x] pacman lê o índice da foto do canal e baixa os pacotes dos espelhos normais — verificado em 12/12/2026 (o atraso de 7 dias passa a valer quando houver 7 fotos)

## Etapa 2 — Kernel e instalador

- [x] Fábrica compila só pacotes com versão nova
- [x] Lista de módulos do PC (`lsmod`) enviada pelo Fernando
- [x] `linux-serraos` compilado: config do Arch + `serraos.config` + localmodconfig, Clang ThinLTO, `-march=znver3` (pacote de 32 MB, ~80 min na fábrica)
- [x] Pacotes base do SerraOS (configuração do pacman, canal com atraso, kernel reserva LTS) — receita pronta
- [x] ISO do instalador gerada pela fábrica (`iso.yml`, perfil releng + `serraos-instalar`)
- [x] Instalação automática numa VM e primeiro boot (portão) — `teste-vm.yml`, 12/12/2026: `SERRAOS_BOOT_OK kernel=7.3.8-1-serraos raiz=/dev/mapper/raiz[/@] btrfs`

## Etapa 3 — Instalação no PC de testes

- [x] Medição de referência da CachyOS (sistema e jogos) — `docs/medicoes.md`, 12/12/2026
- [x] Ferramentas do Limine na fábrica: `limine-mkinitcpio-hook` (entradas, hashes, selo, assinatura) e `limine-snapper-sync` (snapshots no menu)
- [x] Instalador: chaves de Secure Boot próprias (gravadas em Setup Mode, com os certificados da Microsoft), Limine selado, snapper + snap-pac, disco com `tpm2-device=auto`
- [x] `serraos-seguranca`: estado, gravar chaves e matricular o TPM (PCR 7)
- [x] Teste em VM com Secure Boot (OVMF) e TPM (swtpm): boot com Secure Boot ligado, snapshot no menu, disco abrindo só pelo TPM — 13/12/2026: primeiro boot pede a frase-senha (digitada pela serial), `SERRAOS_SECUREBOOT=1`, hashes e assinatura conferidos, snapshot no menu; terceiro boot `SERRAOS_TPM_OK` sem ninguém digitar
- [x] Instalação no PC de testes (pendrive Ventoy), chave de recuperação guardada — 13/12/2026, 6min23s
- [x] Secure Boot ligado e TPM matriculado no PC — 13/12/2026: boot direto até o login, sem frase-senha
- [x] Portão: atualizar, quebrar de propósito e voltar pelo snapshot no menu de boot — 13/12/2026: `pacman -Syu` criou os snapshots 3 (pre) e 4 (post); `/usr/bin/login` apagado (login em loop); boot pelo snapshot 3 no menu do Limine, `limine-snapper-restore` (método replace, cópia do sistema quebrado guardada); boot normal com login funcionando

Como o boot fica protegido: o Limine é assinado com a chave do SerraOS e leva gravado o hash do
`limine.conf`; o `limine.conf` leva o hash de cada kernel e initramfs. Com o Secure Boot ligado,
qualquer arquivo alterado impede o boot, e o editor do menu fica desligado. O TPM só libera o
disco se o estado do Secure Boot (PCR 7) for o mesmo de quando foi matriculado.

Aprendido no PC (13/12/2026): a placa MSI recusa gravar o db por cima das listas de fábrica ("permission denied"),
mesmo em Setup Mode. Solução: em Key Management, apagar uma a uma PK, KEK e db (Delete Var) e manter a dbx
(lista de bloqueio da Microsoft). Depois disso `serraos-seguranca chaves` gravou as chaves do SerraOS + Microsoft.

Pendência menor: identidade do sistema (o boot do instalador ainda diz "Arch Linux") — vai para a Etapa 4, junto com o visual.

## Etapa 4 — Interface

- [x] Área de trabalho: Plasma 6.8 + Plasma Login Manager, som, Bluetooth, rede, vídeo, apps do KDE, Firefox, sem loja (`serraos-desktop`)
- [x] Fontes: Inter no sistema, Cascadia no terminal, Selawik no lugar da Segoe UI, equivalentes do Office, renderização tipo ClearType (`serraos-fontes`)
- [x] Logo "Sol na serra", papéis de parede dia/noite (Picos Nevados, Mantiqueira, Ipê, Serra do Mar), padrão Mantiqueira
- [x] Três ilhas flutuantes; claro/escuro automático por São Paulo; cor de destaque do papel de parede
- [x] **KDE puro (18/12/2026):** Breeze em tudo (estilo de apps, decoração, estilo do Plasma, ícones, tela de carregamento) e menu Kickoff. Antes eram Fluent, AppGrid, estilo SerraOS mais transparente e, por um dia, Darkly (vidro nas janelas) — ver decisoes.md
- [x] Brilho do monitor pelo sistema (DDC/CI, `ddcutil`) — conferir no PC
- [x] Tela de inicialização com o logo (Plymouth, `serraos-inicio`) e nome "SerraOS" no lugar de "Arch Linux" — 13/12/2026, prévia em VM
- [x] Tela de login revisada (paisagem desfocada, relógio, usuário, senha) — 13/12/2026
- [x] Central de Aparência v1 (`serraos-aparencia`) — 13/12/2026, prévia em VM: tema, paisagem e texto aplicados na hora
- [x] Claude Desktop oficial (`serraos-claude`: baixado da Anthropic no próprio PC, assinatura conferida, atualização diária; Cowork com QEMU/KVM) — 13/12/2026, prévia em VM abrindo na tela de boas-vindas
- [x] Parede do Claude Desktop (só enxerga `~/Claude`; `serraos-claude parede` mostra o que ele vê) — 14/12/2026, autoteste ok na VM
- [x] Instalado no PC (14/12/2026): kernel 7.3.8-3, área de trabalho, fontes Microsoft.
- [ ] **Em espera (decisão do Fernando, 14/12/2026):** Claude Desktop — disponível com `sudo serraos-claude instalar`; quando instalar, testar login pelo navegador, anexos da pasta Claude e Cowork
- [x] Brilho do monitor (DDC/CI) funcionando no PC — 14/12/2026
- [x] Clima: corrigido (BBC Weather no lugar do Open-Meteo) — 14/12/2026
- [x] Tela de boot com o logo no PC (simpledrm) e menu com desfoque desde a abertura — 14/12/2026
- [x] Passagem boot → login: o logo fica até o login; restam ~5 s de tela preta que são o monitor Dell trocando de 60 Hz (firmware/boot) para 165 Hz (área de trabalho) — normal, acontece em qualquer sistema
- [ ] Ainda conferir no PC: tela de boot aparecendo pelo amdgpu, passagem do boot para o login sem tela preta, login à noite com a versão escura, Claude: entrar na conta pelo navegador (link volta para o app através da parede), anexar da pasta Claude, Cowork
- [x] Portão: tema e fontes aprovados no PC (14/12/2026) — login, tema e fontes aprovados em 14/12/2026; notificações ajustadas (mais sólidas, no canto da tela) e aprovadas; WhatsApp Web usa Roboto (diferença para o Windows é sobretudo a resolução 4K/150%) — sugestão: zoom padrão do Firefox em 110%

### Próxima versão da Central de Aparência (v2) — combinado em 13/12/2026

- [ ] Tela de login com a mesma paisagem escolhida (hoje fica sempre a Mantiqueira; precisa de permissão de administrador, pelo mesmo caminho que as Configurações do Sistema usam)
- [ ] Revisar o que aparecer na instalação no PC

## Etapa 5 — Apps do dia a dia (antes: Trabalho)

**Virada de 17/12/2026:** a TI da Quipux passou a liberar a VPN só para máquinas da empresa, então o trabalho fica todo no Mac. O SerraOS passa a ser o sistema pessoal do Fernando: "o meu Windows, sem a parte chata do Windows" (propaganda, empurrar produtos). Os apps de trabalho saíram do sistema e estão guardados em `arquivo/` (sem manutenção): Conector VPN, DataGrip, Teams (teams-for-linux e a versão no Chrome), Slack, Apidog, ONLYOFFICE e o Chrome. SQL Developer e AnyDesk saíram da lista. O portão "um dia de trabalho completo" foi substituído (ver abaixo).

- [x] Notepad Next (pacote da fábrica, v0.15; pt_BR completo; Cascadia Mono; editor padrão de textos) — validado no PC (15/12/2026)
- [x] Impressora Epson L3210 — servidor de impressão no PC (CUPS + Avahi, compartilhada); driver oficial da Epson 202101w 1.0.3 (arquivo baixado pelo Fernando, SHA-256 a88f0701e3c44afa785029765677bcdf1a7bd7aa1d546b2c2fa1ea346085db1e): Mac (Bonjour) e Windows 11 do notebook da esposa ok, com o PC na tela de login (15/12/2026)
- [x] OneDrive pessoal (serraos-onedrive + cliente abraunegg + Painel do OneDrive) — sincronizando, Painel validado no PC (15/12/2026). A conta da empresa saiu do plano.
- [x] Fontes Aptos da Microsoft pelo serraos-app (tipo zip, soma fixa) — ficam para o escritório próprio
- [x] Telegram (telegram-desktop do Arch, cliente oficial em Qt)
- [x] Equivalentes do KDE instalados com a área de trabalho: Okular, Merkuro, Marknote, KClock, KRecorder, Filelight, KWeather
- [x] Clima: serraos-clima (Open-Meteo), trocado sozinho pelo ajuste de sessão (15/12/2026)
- [x] Limpeza no PC (17/12/2026): pacotes de trabalho removidos (13 pacotes, ~6,2 GB), restos da pasta pessoal e do sistema apagados, Firefox como navegador padrão; pacotes retirados do repositório (workflow "Retirar pacotes")
- [ ] Novo portão: alguns dias usando o SerraOS para tudo o que o Fernando faria no Windows em casa; o que fizer falta vira item

Aprendizados que ficam dos apps arquivados: tipos do serraos-app (apt, jetbrains, github, zip, zipdeb, arquivo), ajustes de sessão por usuário, apps Qt com bandeja (VPN, OneDrive), traduzir e ajustar apps de terceiros na fábrica.

## Próximos passos (combinado em 17/12/2026)

- ~~Barras com a mesma altura e vidro fosco nas janelas~~ → trocado em 18/12/2026 por **KDE puro** e limpeza do código (ilhas todas com 44, como as laterais tinham antes). Fechado no PC em 18/12/2026: barras iguais, troca automática para o escuro no pôr do sol funcionando. Novas conversas sobre a interface ficam para o fim, a pedido do Fernando.
- Jogos e Waydroid (ordem invertida em 17/12/2026: do mais fácil para o mais difícil)
- 19/12/2026: **jogos fechados no PC.** Steam/Proton, controle (Bluetooth e cabo), ES-DE com os quatro consoles em tela cheia, MangoHud escondido até Shift direito + F12. Benchmarks empatados com a CachyOS depois de ligar o NTSync (ver medicoes.md). Melhoria visual do ES-DE fica para depois.
- 19/12/2026: **interface volta a ser o foco** (identidade Pure Glass: design e plano de implementação do ChatGPT; Claude valida e implementa; a regra do KDE puro deixou de valer). Waydroid, escritório e o resto esperam a interface ficar pronta.
- 19/12/2026: Pure Glass 0.4 (barra, dock e Central de Aplicativos) testado na VM; teste no PC em andamento.
- 24/12/2026: **suspensão testada no PC**: S3, 1 sucesso, 0 falhas. Acorda só pelo botão do gabinete (preferência do Fernando, não mexer). OneDrive mostra erro de conexão por instantes ao acordar: tolerar no painel. Falta ver Bluetooth reconectando.
- 24/12/2026: **0.7 r2a, etapa 1**: Central de Controle só leitura ensaiada na VM (`serraos-prova-07` 0.1.1, relatório em pure-glass-0.7-r2-resultado.md). Aguarda a revisão do design. Depois: etapa 2 (comandos na VM) e etapa 3 (PC).
- 25/12/2026: **0.7 r3, etapa 2**: comandos da Central de Controle ensaiados na VM (`serraos-prova-07` 0.2.3, relatório em pure-glass-0.7-r3-resultado.md). Achado: no Plasma 6.8, cancelar no aplicativo não cancela a saída (sai em 2 minutos); a Central ganhou "Cancelar saída". Pendente: investigar o crescimento de memória do plasmashell depois de cópias e avisos (acontece também sem a prova).
- 25/12/2026: **0.7 r4**: saída pendente na Central ensaiada na VM (`serraos-prova-07` 0.3.1, 42 de 42, relatório em pure-glass-0.7-r4-resultado.md). Memória: o plasmashell da VM cresce também sem o Pure Glass (444 para 781 MB). Aguarda a revisão do design. Depois: roteiro físico (brilho DDC/CI, Bluetooth).
- 26/12/2026: **0.7 r5, etapa 3**: comandos Bluetooth, dica do botão, `retrato` e `memoria` na `serraos-prova-07` 0.4.2; ensaio na VM 34 de 34 com um BlueZ de faz de conta (o kernel do SerraOS não traz o hci_vhci, então o bloqueio por rfkill só se testa no PC). Aguarda a prova física do Fernando.
- 26/12/2026: **0.7 r5 no PC**: brilho por DDC/CI, Bluetooth real (controle do Xbox), volume, Não perturbe e Suspender funcionaram; Fernando aprovou e continua com a prova 0.4.2 ativa. "Desconectar" e mudo pela Central confirmados. O controle do Xbox não reconecta após suspender porque se desliga; Fernando prefere assim. Memória com a 0.6 estável em 314 MB. Painel do OneDrive: esconder o erro em inglês sem rede (proposto, não feito). Relatório em pure-glass-0.7-r5-resultado.md.
- 26/12/2026: **0.7 r6 na VM** (ramo `r07-6`, sem publicar): símbolos de mídia, USB, impressora e Caps Lock na bandeja (`serraos-pure-glass` 0.6.1) e mensagens do painel do OneDrive (0.1.8). 31 de 31. Proposta de consolidação da 0.7 no relatório. Aguarda a revisão do design; o ramo só entra no principal com a aprovação, porque a fábrica publica o que chega lá.
- 26/12/2026: **0.7 r7 na VM** (ramo `r07-7`, sem publicar): candidata `serraos-pure-glass` 0.7.0 (0.6.0, Central de Controle e indicadores) e painel do OneDrive 0.1.8. Migração a partir da prova e da 0.6.0, regressão curta e as voltas ensaiadas; relatório em pure-glass-0.7-r7-resultado.md. Aguarda a revisão do design; a atualização do PC é decisão à parte.
- 26/12/2026: **0.7.0 instalada no PC** (r8): Pure Glass 0.7.0 e painel do OneDrive 0.1.8 pelo canal normal, junto com 71 atualizações do Arch, e reinício. Configurações, painéis, som e vidro iguais aos de antes. Relatório em pure-glass-0.7-r8-resultado.md. A **0.7.1**, publicada no mesmo dia, troca o sentido do ícone de mídia (mostra a ação disponível, escolha do Fernando).
- [ ] **Central de atualizações do sistema todo** (pedido reforçado por Fernando em 26/12/2026; já estava em decisoes.md, "avisa e o usuário decide"): avisar na interface e atualizar pacotes do Arch e do SerraOS, os apps do `serraos-app` e firmwares, com ponto de restauração e aviso de reinício. Hoje nada avisa: em 26/12 havia 71 atualizações paradas. Não é para agora; entra depois da interface.
- 26/12/2026: **Calendário, rodada 1**: viável. Prova reversível feita e ensaiada só na VM, sobre a 0.7.1 (branch `calendario-01`, pasta `provas/calendario`; nada publicado). Aguarda revisão da direção de design. Relatório em calendario-01-resultado.md.
- 26/12/2026: **Calendário, rodada 2**: integrado ao Pure Glass e ensaiado só na VM (0.7.2, branch `calendario-02`, **não publicado**). Janela, material e cores comuns à Central (`painel/`). Aguarda revisão e a autorização do Fernando para publicar. Relatório em calendario-02-resultado.md.
- 26/12/2026: **0.7.2 publicada** com a autorização do Fernando (rodada 3): calendário no clique da hora. Falta a conferência no PC (vidro, nitidez, retomada). Ajudante: `tests/cal-03/pc.sh`; na VM também passou o aviso de saída simulado sem espaço ao lado do calendário.
- 26/12/2026: **0.7.2 conferida no PC**: calendário aprovado nos testes do Fernando, vidro real confirmado, retomada certa, preferências iguais. Em aberto: o realce da hora quase não aparece em fundo escuro (decisão da direção). Relatório em calendario-03-resultado.md.
- 26/12/2026: **0.7.2 consolidada** pela direção de design, com a aprovação do Fernando no PC. Sem nova publicação para encerrar a etapa.
- [ ] **Próxima atualização do topo · realce da hora branca ao apontar**: trocar o azul-escuro a 21% por **branco a 12%** quando a tinta efetiva da hora for branca (`tinta === "branco"` em `org.serraos.topo.relogio`), seja qual for o tema. Hora grafite continua em branco a 25%. Conferir: antes e depois no mesmo fundo escuro, grafite igual e, se der, um fundo intermediário com hora branca. Ainda não aplicado.
- [ ] **Calendário, sem teste ainda**: tema claro no PC (na troca automática), dois monitores, leitor de tela e atalho global.
- [ ] **Próximo componente**: acabamento das miniaturas de janelas da Dock, com roteiro próprio da direção de design.
- Miniaturas da Dock, rodada 1 (só VM, nada publicado): caminho B viável, aguarda revisão; ver `miniaturas-01-resultado.md`. O ícone novo na Dock sem resposta ao ponteiro foi visto só na VM; Fernando testou no PC em 27/12 e não acontece, então saiu da fila
- Miniaturas da Dock, rodada 2 (só VM, nada publicado): controles por janela só com vínculo certo; duas janelas do mesmo Firefox: Fernando escolheu o visual B sem controles (ainda não aplicado na prova); aguarda a direção; ver `miniaturas-02-resultado.md`
- Miniaturas da Dock, rodada 3 (só VM, nada publicado): duas janelas do mesmo Firefox ficam no seletor compacto, sem comandos; 42/42 + 5/5; aguarda revisão antes do teste no PC; ver `miniaturas-03-resultado.md`. Anotado: anterior e próximo às vezes não aparecem (falha do Plasma, também na 0.7.2 pura); anel de foco deformado no alto-falante do ícone da Dock
- Miniaturas da Dock, rodada 4: prova 0.3.0 aprovada por Fernando no PC em todos os pontos e removida sem sobras (docs/miniaturas-04-resultado.md). Dois pedidos dele, medidos na VM: ver a janela ao passar na miniatura (highlightWindows, falta cancelar o realce quando o Plasma inicia) e tirar o ícone de som da Dock (indicateAudioStreams). Aguarda a direção; na fila, só na VM: releitura única de anterior e próximo
- Miniaturas da Dock, rodada 5: integradas na candidata 0.7.3 (ramo miniaturas-05, não publicada), com a espiada pelo mouse e a Dock sem o ícone de som; na VM, 52/52, 43/43 e 8/8 (docs/miniaturas-05-resultado.md). Aguarda a direção e o teste no PC
- Miniaturas da Dock, rodada 6: 0.7.3 aprovada por Fernando no PC em todos os pontos, e em uso (docs/miniaturas-06-resultado.md). A pedido dele, o seletor aparece antes (350 ms): 0.7.3-2 no ramo miniaturas-07, só na VM (52/52, 43/43, 15/15), não publicada. Aguarda a direção e a autorização de Fernando para publicar. Na próxima alteração do topo: realce da hora branca a 12%
- Pure Glass 0.7.3 consolidado em 27/12/2026: 0.7.3-2 publicada (o pacote exato dos ensaios), instalada e aprovada por Fernando no PC (docs/pure-glass-0.7.3-fechamento.md). Fila: releitura única de anterior e próximo, só na VM; realce da hora branca a 12% na próxima alteração do topo; observar as miniaturas no tema escuro
- Pure Glass 0.7.4-1 publicado, instalado e aprovado por Fernando no PC em todos os itens, 27/12/2026 (docs/pure-glass-0.7.4-fechamento.md). Aguarda a direção para consolidar e liberar a próxima rodada: painéis do topo, avisos flutuantes e indicadores de volume, brilho e microfone
- Pure Glass 0.7.5-1 publicado, instalado e aprovado por Fernando no PC, 27/12/2026: o vidro da Dock volta junto com a janela (docs/pure-glass-0.7.4-fechamento.md)
- Diagnóstico 01 dos painéis do topo, avisos e indicadores entregue em 28/12/2026 (docs/diagnostico-01-resultado.md; sonda descartável no ramo diag-01, nada publicado). Aguarda a revisão da direção e de Fernando para o piloto Mídia + Bluetooth na VM
- Piloto 01 (Mídia e Bluetooth na bandeja) entregue em 28/12/2026: prova reversível só na VM, 127/127 (docs/piloto-01-resultado.md; ramo piloto-01, nada publicado). Aguarda a revisão da direção e de Fernando antes de qualquer teste no PC
- Piloto 01, rodada 2, entregue em 28/12/2026: os quatro níveis de transparência valem também fora da bandeja, com um estilo do Plasma por nível; ação do aviso conferida; altura da grade corrigida (docs/piloto-01-r2-resultado.md; ramo piloto-01, nada publicado). Aguarda a revisão da direção e de Fernando
- Piloto 01, rodada 3, no PC em 28/12/2026: prova 0.2.1 aprovada por Fernando em todos os itens e removida, PC de volta à 0.7.5-1 sem diferenças (docs/piloto-01-r3-resultado.md). Ressalva dele: a Central e os painéis próprios usam azul fixo e deviam seguir a cor de destaque do sistema. Aguarda a direção; nada publicado
- Piloto 01, rodada 4, na VM em 28/12/2026: Central, calendário, Mídia e miniaturas seguem a cor de destaque do sistema, com contraste medido (docs/piloto-01-r4-resultado.md; ramo destaque-01, nada publicado). Fernando aprovou a opção C como referência visual; os controles dela vêm depois. Aguarda a direção escolher o tom (A ou B)
- Piloto 01, rodada 5, no PC em 28/12/2026: cor de destaque (tom A) e bandeja aprovadas por Fernando nos oito itens; prova removida e 0.7.5-1 de volta (docs/piloto-01-r5-resultado.md). Falta aproximar da nossa cor as janelas nativas: Redes, Brilho, Volume e Bluetooth. Nada publicado
- Piloto 01, rodada 6, na VM em 28/12/2026: candidata Pure Glass 0.7.6-1 com a cor de destaque e a bandeja num pacote só (docs/piloto-01-r6-resultado.md; ramo candidata-076). Nada publicado: espera a direção e o sim de Fernando
- Pure Glass 0.7.6-1 publicado em 28/12/2026, com a autorização de Fernando às 20h46: cor de destaque do sistema e bandeja (Mídia e vidro dos painéis) num pacote só, o mesmo dos ensaios. Instalado e funcionando no PC no mesmo dia (docs/piloto-01-r7-resultado.md). Fernando pediu três ajustes para a 0.7.7: tirar o fundo atrás dos textos em destaque, botão de mídia só com o símbolo e miniatura mais larga quando há reprodutor. Aguarda a direção
- Piloto 01, rodada 8, na VM em 29/12/2026: candidata Pure Glass 0.7.7-1 com a miniatura larga quando há controles (opção B), botão redondo na Mídia e destaques sem fundo próprio (docs/piloto-01-r8-resultado.md; ramo candidata-077). Entra sobre a 0.7.6-1 sem nova ativação. Nada publicado: espera a direção e o sim de Fernando
- Pure Glass 0.7.7-1 publicado em 29/12/2026, com a autorização de Fernando às 6h34, o mesmo pacote dos ensaios. Instalado no PC sem nova ativação da bandeja; funcionamento aprovado nos sete itens (docs/piloto-01-r9-resultado.md). Fernando pediu para tirar o controle de volume da miniatura da Dock (candidata 0.7.8). Aguarda a escolha entre A (sem silenciar) e B (com silenciar) e a direção
- Piloto 01, rodada 10, na VM em 29/12/2026: candidata Pure Glass 0.7.8-1 com o volume sob demanda na miniatura da Dock, escolha de Fernando (docs/piloto-01-r10-resultado.md; ramo candidata-078). Nada publicado: espera a direção e o sim de Fernando
- Pure Glass 0.7.8-1 publicado em 29/12/2026, com a autorização de Fernando às 10h02, o mesmo pacote dos ensaios. Instalado no PC e aprovado por ele em todos os itens, sem ressalvas (docs/piloto-01-r11-resultado.md). Próximo componente: indicadores de volume, brilho e microfone, depois do parecer da direção
- Piloto 02, rodada 1, na VM em 29/12/2026: prova reversível dos indicadores de volume, brilho e microfone na janela nativa do Plasma, sobre a 0.7.8-1 (docs/piloto-02-r1-resultado.md; ramo indicadores-01). Pacote separado, nada publicado: espera a direção
- Piloto 02, rodada 2, no PC em 29/12/2026: brilho do Dell e jogo em tela cheia aprovados com a prova 0.1.0; mudo, microfone e sessão nova pendentes, por um conflito de nomes com o reprodutor de mídia, corrigido na 0.1.1 e ensaiado na VM (docs/piloto-02-r2-resultado.md; ramo indicadores-01). PC de volta à 0.7.8-1, nada publicado
- Piloto 02, rodada 3, na VM em 29/12/2026: indicadores integrados à candidata 0.7.9-1, sem ativação à parte; ordem de carga, microfone, atualização e volta conferidos, sem quedas (docs/piloto-02-r3-resultado.md; ramo candidata-079). Publicada em 29/12/2026 com a aprovação de Fernando; conferência no PC na rodada 4
- Piloto 02, rodada 4, no PC em 29/12/2026: 0.7.9-1 publicada, instalada e aprovada por Fernando (primeira tecla após reiniciar e mudo com o Firefox), sem quedas nem mudança de preferências (docs/piloto-02-r4-resultado.md). Na fila: o Plasma não avisou a troca de aparelho ao desconectar o receptor da Corsair
- Piloto 03, rodada 1, na VM em 29/12/2026: prova reversível dos avisos flutuantes e do histórico, nas janelas e nos modelos do Plasma, sobre a 0.7.9-1 (docs/piloto-03-r1-resultado.md; ramo avisos-01). Pacote separado, nada publicado: espera a direção
- Piloto 03, rodada 2, no PC em 29/12/2026: avisos e histórico aprovados por Fernando nos quatro momentos com a prova 0.1.0, PC de volta à 0.7.9-1. Três ajustes antes de integrar: seta de recolher confundida com a de detalhes, arraste do arquivo concluído e ordem do Tab (docs/piloto-03-r2-resultado.md; ramo avisos-01). Jogo em tela cheia pendente
- Piloto 03, rodada 3, na VM em 30/12/2026: candidata 0.7.10-1 com avisos e histórico integrados, os três ajustes, a regra de destaque conservadora e o gráfico do Plasma nos detalhes (docs/piloto-03-r3-resultado.md; ramo candidata-0710, revisão 033874d). Publicada em 30/12, às 4h42, com o sim do Fernando. No PC, tema claro e jogo aprovados; o anel da cópia sumiu com o Não perturbe, defeito do topo desde a 0.6, corrigido na candidata 0.7.11-1 (ramo correcao-0711, revisão 5730e6e, docs/piloto-03-r4-resultado.md), publicada em 30/12, às 7h28, com o sim do Fernando; falta conferir a sequência do topo no PC (rodada 5). Conferência da rodada 4: tema claro, Não perturbe com cópia e jogo em tela cheia. Ao atualizar o Spectacle, conferir se a ação 1 continua sendo Anotar
- Piloto 03, rodada 5, em 30/12/2026: Pure Glass 0.7.11-1 instalado e aprovado por Fernando no PC, com a sequência sino → Não perturbe → anel da cópia → Não perturbe → sino (docs/piloto-03-r5-resultado.md). Recomendada a consolidação do Piloto 03. Fernando gosta do progresso da cópia no ícone da Dock, que é do Plasma: manter nos próximos trabalhos
- Sugestão de Fernando, 30/12/2026: brilho em movimento no progresso da cópia na Dock, como no Windows 7. Verificado como viável pelo mesmo caminho das miniaturas; nada implementado, aguarda a direção (docs/dock-progresso-sugestao.md)
- Progresso na Dock, rodada 1, em 30/12/2026: Maré em jade, escolha de Fernando, viável na prova separada serraos-prova-mare 0.1.3 (ramo mare-01), só na VM. Aguarda a avaliação do vídeo por Fernando e a medida de custo no PC (docs/dock-progresso-r1-resultado.md)
- Progresso na Dock, rodada 2, em 30/12/2026: a Maré integrada na candidata Pure Glass 0.7.12-1 (ramo candidata-0712, revisão 64e5081), só na VM. Aguarda a avaliação da direção e a autorização de Fernando para publicar, e a medida de custo no PC (docs/dock-progresso-r2-resultado.md)
- Maré na Dock, rodada 3 (30/12): a 0.7.12-1 publicada deixava a barra do Plasma voltar quando outro aplicativo abria no meio de uma tarefa; corrigido na 0.7.13-1 (`docs/dock-progresso-r3-correcao.md`). Passou no PC, com jogo e tempos de quadro (`docs/dock-progresso-r3-resultado.md`).
- Controles da bandeja, piloto 04, rodada 1 (30/12): Volume, Bluetooth, Redes e Brilho com o desenho da Central, vestindo os controles nativos, viável na prova separada (ramo `controles-01`), só na VM. Aguarda a avaliação do Chat antes de integrar (`docs/piloto-04-r1-resultado.md`).
- Controles da bandeja, piloto 04, rodada 2 (30/12): integrados na candidata Pure Glass 0.7.14-1 (ramo `candidata-0714`), com a leitura corrigida no caso extremo e o aviso âmbar do volume, só na VM. Aguarda a avaliação do Chat e a autorização de Fernando para publicar (`docs/piloto-04-r2-resultado.md`).
- Pure Glass 0.7.14-1 publicado em 31/12, com autorização de Fernando: controles da bandeja com o desenho da Central, leitura corrigida e aviso âmbar do volume. Mesmo arquivo ensaiado na rodada 2 do piloto 04 (SHA-256 `0cbb0225…30305d`). Conferida no PC no mesmo dia, sem regressão, com duas ressalvas pequenas que também existem no Plasma nativo (`docs/piloto-04-r3-resultado.md`). Piloto 04 encerrado pelo diretor de design em 31/12.
- Pure Glass 0.7.15-1, publicação autorizada por Fernando em 31/12: linha do som na escala do volume e dicas da bandeja caladas com um painel aberto (`docs/controles-ajustes-r1-resultado.md`). Conferida no PC no mesmo dia (`docs/controles-ajustes-r2-resultado.md`). Pendência para a próxima versão do Pure Glass: a linha do som não some com o aplicativo pausado; em `Barra.qml`, tratar `som.corked` como silêncio e ensaiar pausa e retomada num tocador real.
- Piloto 05, R1, só na VM (31/12): Área de transferência e Notificações e status com o acabamento dos painéis, e a linha do som some na pausa. Candidata 0.7.16-1 no ramo `candidata-0716`, revisão `ae2de36`, aprovada por Fernando no visual (`docs/piloto-05-r1-resultado.md`). Publicada em 01/01/2027, commit `ef2ccd0`, SHA-256 `6c084bdd6b1ce07cccf455cffb2f8ee59015b1f23f3f945b9e640b579ee0f9fe`, com autorização de Fernando. Conferida no PC em 01/01: as três cenas passaram (`docs/piloto-05-r2-resultado.md`).
- Piloto 06, R1, só na VM (01/01/2027): Discos e dispositivos, Gerenciamento de energia e Configurações da tela com o acabamento dos painéis. Candidata 0.7.17-1 no ramo `candidata-0717`, revisão `fb10022`, à espera da avaliação visual (`docs/piloto-06-r1-resultado.md`)
- Piloto 06, R2, só na VM (01 e 02/01/2027): proposta B em Telas e Discos, com os desenhos das telas sem números. Candidata 0.7.17-1, revisão `7ede952`, bateria completa em 35 VMs (run 53235001996), à espera da avaliação e da autorização de Fernando (`docs/piloto-06-r2-resultado.md`). Na fila: som sem saída informada pelo Plasma e aviso de preferência que às vezes se perde
- Piloto 06, R3 no PC (02/01/2027): 0.7.17-1 publicada e aprovada por Fernando nas três cenas (`docs/piloto-06-r3-resultado.md`). Nos próximos ajudantes com pendrive, perguntar antes se ele já está conectado
- Piloto 07, R1 na VM (02/01/2027): Tempo com a serra e a faixa de horas, uma cidade só para o sistema e contorno da grade só com o teclado. Candidata 0.7.18-1 no ramo `candidata-0718`, à espera da avaliação visual de Fernando (`docs/piloto-07-r1-resultado.md`)
- Piloto 07, R2 (02/01/2027): serraos-pure-glass 0.7.18-1 e serraos-clima 0.1.2-1 publicados juntos com a autorização de Fernando. Na próxima manutenção do Tempo: cor do subtítulo da busca (4,47 no pior fundo) e o texto do código 45, que é nevoeiro e aparece como "névoa seca"; e o contorno dos botões, chaves e barras dos painéis, que não some ao mexer o mouse. Aprovada por Fernando no PC nas três cenas (`docs/piloto-07-r2-resultado.md`)
- Apps próprios como coração do projeto: o **escritório** (editor de textos primeiro, compatível com o Office)
- Backlog: cliente de APIs próprio (uso simples: GET/POST, JSON/SOAP), Central de Aparência v2
- Futuro: levar o SerraOS ao PC principal (RTX 5080 → driver NVIDIA, kernel próprio para aquele hardware, dual boot com o Windows), quando estiver completo no PC secundário
