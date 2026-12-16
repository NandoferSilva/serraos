# Etapas de construção

Cada etapa só começa quando o portão da anterior é cumprido e aprovado pelo Fernando.

| # | Etapa | Conteúdo | Portão | Situação |
| --- | --- | --- | --- | --- |
| 1 | Fundação | Repositório, fábrica de pacotes, assinatura e canal com atraso | Pacote assinado publicado | Concluída |
| 2 | Kernel e instalador | Kernel SerraOS e LTS, sistema base, instalador testado em VM | Instalador conclui numa VM | Concluída |
| 3 | Instalação no PC de testes | Medição da CachyOS, Secure Boot, criptografia TPM, snapshots | Volta de snapshot pelo boot funciona | Concluída |
| 4 | Interface | Tema, ilhas, fontes, papéis de parede, login, Central de Aparência, Claude Desktop | Tema e fontes aprovados | Concluída |
| 5 | Trabalho | VPN, DataGrip, Notepad Next, ONLYOFFICE, OneDrive, impressora | Um dia de trabalho completo | Em andamento |
| 6 | Jogos e mídia | Steam, Proton, Central de Jogos, MangoHud, ES-DE, codecs, Kdenlive | Benchmarks acima da CachyOS | — |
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
- [x] Três ilhas flutuantes; claro/escuro automático por São Paulo; cor de destaque do papel de parede; vidro fosco (estilo SerraOS)
- [x] Ícones Fluent + tema SerraOS (terminal por tema; bandeja escura no claro e clara no escuro)
- [x] Menu AppGrid (estilo Deepin), só com os apps que o Fernando usa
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

## Etapa 5 — Trabalho

Ordem combinada em 14/12/2026. Apps de outras empresas: baixados no próprio PC, do repositório oficial, com assinatura conferida (`serraos-app`); nada disso é redistribuído pelo SerraOS.

- [x] Chrome (`sudo serraos-app instalar chrome`; atualiza uma vez por dia) — instalado no PC, conta Google sincronizada (14/12/2026)
- [x] Conector VPN (serraos-vpn 0.1.2: openfortivpn + login SAML Microsoft 365 no Chrome) — conectado no PC de primeira, página interna ok, DNS volta ao desconectar, abre com o sistema (14/12/2026)
- [x] DataGrip (`sudo serraos-app instalar datagrip`; tipo jetbrains: soma SHA-256 oficial por HTTPS; sem atualizador interno) — instalado no PC, conexão Oracle pela VPN ok (14/12/2026)
- [x] Notepad Next (pacote da fábrica, v0.15; pt_BR completo; Cascadia Mono; editor padrão de textos) — validado no PC: macro, seleção em coluna, SQL (15/12/2026); servidores ficam para o app SSH próprio (backlog)
- [x] Impressora Epson L3210 — servidor de impressão no PC (CUPS + Avahi, compartilhada); driver oficial da Epson 202101w 1.0.3 (arquivo baixado pelo Fernando, SHA-256 a88f0701e3c44afa785029765677bcdf1a7bd7aa1d546b2c2fa1ea346085db1e): página de teste ok no PC (15/12/2026). Mac ok (Bonjour) com o PC na tela de login; botão do gabinete desliga certinho. Windows 11 do notebook da esposa ok (Microsoft IPP Class Driver, padrão) (15/12/2026)
- [ ] OneDrive pessoal e da empresa (serraos-onedrive + cliente abraunegg; Painel do OneDrive depois) — pessoal conectada e sincronizando, Painel do OneDrive validado no PC (bandeja, pausar/retomar, abrir pasta) (15/12/2026); empresa aguardando aprovação da TI da Quipux (pedido feito 15/12/2026), por enquanto pelo navegador
- [x] Escritório: ONLYOFFICE 10.0.0 (pacote da fábrica a partir do .deb oficial, barra de título do sistema, planilhas com "Planilha" em vez de "Folha") + fontes Aptos da Microsoft pelo serraos-app (tipo zip, soma fixa); app padrão de .docx/.xlsx/.pptx (serraos-desktop 0.1.18). Testado no PC em 15/12/2026 com ida e volta para o Office do Mac: .docx, .xlsx e .pptx ok; título com Aptos Display quebrando linha no slide: defeito do ONLYOFFICE (dá prioridade ao fontRef do estilo da forma sobre a fonte de título do lstStyle); contornado no modelo do Status Report com a fonte de título explícita no texto (idêntico no PowerPoint), confirmado no PC. Dois cliques abrem .docx/.xlsx/.pptx no ONLYOFFICE e aba nova sai "Planilha2" (15/12/2026). ArtCraft testada em 15/12/2026 e descartada por enquanto (rever quando amadurecer)
- [x] Teams: teams-for-linux 2.35.0 no Electron do Arch (electron 44; o app é feito para o 45) com padrões do SerraOS em /etc/teams-for-linux/config.json (notificações do sistema, tema do sistema, corretor pt-BR, ícone do SerraOS na bandeja; fechar = bandeja). O app no Chrome (serraos-teams) fica como reserva "Teams (navegador)": no teste de 16/12/2026 entrou direto, chat, vídeo, compartilhar tela e arquivos ok, mas sem segundo plano, sem foto nas notificações e sem lembrar o tamanho da janela — testado no PC em 16/12/2026: login, chat, notificações com foto, contador, fechar para a bandeja, reunião com vídeo, compartilhar tela e tamanho da janela ok; 2.35.0-2 com os menus em português, conferido no PC
- [x] Slack: oficial da Slack pelo serraos-app (tipo apt; repositório packagecloud com índice assinado, chave DB085A08…38651BD), 4.53.304; sem a tarefa cron que recadastra o repositório; bandeja e início com o sistema pelas opções do próprio Slack; testado no PC em 16/12/2026 (login, chat, notificações, bandeja, menus em português); barra de menus some em Janela > Sempre mostrar barra de menu
- [ ] Apidog (o Fernando não usa o Postman): oficial pelo serraos-app, tipo zipdeb novo (o .deb dentro do zip "latest" do site; sem assinatura publicada: só HTTPS, endereço fixo e MD5 do ETag; consulta diária só pelo cabeçalho) — 2.8.56; login com Google ok no PC (16/12/2026); ponte até o app próprio de APIs
- [ ] SQL Developer
- [ ] Da lista do Mac (14/12/2026): Outlook, OneNote e Microsoft 365 Copilot como apps web; AnyDesk; gerenciador SSH do Konsole (Termius descartado: interface própria em Electron, não segue o tema do sistema); Telegram
- [x] Equivalentes do KDE instalados com a área de trabalho: Okular, Merkuro, Marknote, KClock, KRecorder, Arianna, Kasts, Marble, Kamoso, Filelight, KWeather, Knights
- [ ] Portão: um dia de trabalho completo no SerraOS
- [ ] (Backlog) App SSH próprio no lugar do Termius: servidores salvos, chave .ppk, terminal e arquivos — depois de concluir a Etapa 5
- [x] Clima travado: o miniapp marcou 31 °C por horas (no PC e na VM) enquanto a BBC mostrava menos — fonte de observação da BBC parada? Resolvido: serraos-clima (Open-Meteo) no PC, trocado sozinho pelo ajuste de sessão; atualiza a cada 30 min, o mínimo do KDE (15/12/2026)
