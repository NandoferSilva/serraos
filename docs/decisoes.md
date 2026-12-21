# Decisões do projeto

Resumo das decisões tomadas no planejamento (dezembro de 2026). Qualquer sessão de trabalho no SerraOS começa lendo este arquivo.

## Alvo

| Componente | Modelo | Observação |
| --- | --- | --- |
| CPU | AMD Ryzen 5 5600GT (Zen 3) | Compilação `-march=znver3`; sem AVX-512 |
| GPU | Radeon RX 7600, 8 GB | PCIe 3.0 ×8 (limite do CPU) |
| Vídeo integrado | Radeon Vega | Desativado na BIOS |
| Placa-mãe | MSI B550M PRO-VDH WIFI | CPPC e TPM 2.0 ativos |
| RAM | 2×8 GB DDR4-3200 | Dual channel |
| SSD | Samsung 980, 256 GB | Troca planejada |
| Rede | MediaTek MT7922 (Wi-Fi/BT), Realtek RTL8111 | |
| Áudio | Realtek ALC1220 | |
| Monitor | Dell S2721DGF | 1440p 165 Hz via DisplayPort, FreeSync 48–165 Hz |
| Periféricos | Logitech K270/M220, Corsair Virtuoso RGB Wireless, controle Xbox via Bluetooth, Epson L3210 | |

## Kernel

- Kernel próprio: `znver3`, LTO, só os drivers do hardware, 1000 Hz, preempção total, mitigations ligadas.
- Kernel reserva: `linux-lts` oficial do Arch.
- `sched_ext` com troca para `scx_lavd` em jogos; `amd-pstate` ativo; zram; `ntsync`; `binder` (Waydroid).
- Resto do sistema: pacotes do Arch sem recompilar.

## Sistema

- Só UEFI. Limine com snapshots no menu; Secure Boot com chaves próprias + Microsoft; hash dos kernels conferido pelo Limine. Partição EFI de 4 GB.
- Btrfs (zstd) com subvolumes: sistema (com snapshots), home, jogos, VMs (nocow), logs, cache. Sem snapshots da home.
- LUKS2 com TPM, frase-senha e chave de recuperação.
- systemd; firewall bloqueando entrada exceto IPP/mDNS na rede local.
- CUPS + Avahi compartilhando a Epson L3210.
- Plasma Login Manager.

## Interface

- Wayland, Mesa (RADV), decodificação de vídeo pela GPU.
- Três ilhas flutuantes: clima (esquerda), dock com menu Iniciar (centro), sistema/relógio (direita).
- Tema claro/escuro por horário, cor de destaque do papel de parede, desfoque translúcido, papéis de parede de natureza e montanhas em pares dia/noite.
- Fontes: renderização estilo ClearType, fontes Microsoft e equivalentes métricos, Selawik no lugar da Segoe UI, Inter no sistema, Cascadia Code no terminal.
- MangoHud escondido, alternado com Shift direito + F12.
- Logo: opção B, "Sol na serra" (paisagem num círculo: sol de dia, lua de noite). Escolhida em 13/12/2026.
- Papéis de parede: fotos realistas geradas pelo Fernando no Gemini (Nano Banana) a partir de prompts do projeto; o par de noite é feito editando a imagem de dia, para manter a mesma paisagem. O desenho em código (`arte/papel-de-parede.py`) fica como alternativa.
- Tela de boot com o logo do SerraOS (Plymouth).
- Menu de aplicativos: AppGrid (grade centralizada com categorias e pesquisa, no estilo do lançador do Deepin). Escolhido em 13/12/2026.
- Estilo do Plasma: "SerraOS", Breeze com fundos mais transparentes (vidro fosco, perto do macOS), blur forte.
- Ícones: Fluent (vinceliuice, GPL-3.0), variantes clara e escura. Escolhidos em 13/12/2026; só os ícones, a barra continua sendo as três ilhas. Por cima, o tema de ícones "SerraOS" (terminal escuro no claro e claro no escuro; ícones dos apps próprios).
- Central de Aparência v1 (`serraos-aparencia`, Qt 6 + Kirigami): tema claro/escuro/automático, papel de parede (paisagens dia/noite ou imagem própria, vale também para a tela de bloqueio) e tamanho do texto (9 a 12 pt). Aplica na hora. Linha de comando: `serraos-aparencia --tema/--papel/--texto`.
- Os temas globais Claro/Escuro não trazem papel de parede: a troca automática no pôr do sol não desfaz a paisagem escolhida.
- Claude Desktop: o app oficial da Anthropic (beta para Linux, .deb). Não é redistribuído pelo SerraOS: o `serraos-claude` baixa no próprio PC, confere a assinatura da Anthropic (chave 31DD DE24 DDFA B679 F42D 7BD2 BAA9 29FF 1A7E CACE → índice assinado → SHA256 do .deb) e instala como pacote do pacman; um timer confere versão nova todo dia. O Cowork usa QEMU/KVM (kernel com vhost_vsock; usuário no grupo kvm).
- Claude Desktop com "parede" (pedido do Fernando, 14/12/2026): roda isolado com bubblewrap e só enxerga `~/Claude` (anexos, projetos, downloads) e a própria configuração (`~/.local/share/serraos/claude-isolado`); sistema só leitura; D-Bus filtrado (portais, notificações, bandeja, chaveiro). Links saem pelo portal para o navegador. Desligável em `/etc/serraos/claude.conf`.
- Brilho do monitor pelo sistema: DDC/CI via ddcutil (slider de brilho do Plasma controla o Dell S2721DGF). Pedido em 13/12/2026.
- Ícones da bandeja: escuros no tema claro (base Fluent-light), claros no escuro (Fluent-dark).
- Clima e dia/noite: São Paulo (BBC Weather no widget — o Open-Meteo não existe no Plasma 6.8 do Arch, por isso o clima não aparecia; nascer/pôr do sol pela latitude/longitude).

## Apps próprios (Qt 6 + QML/Kirigami, C++)

WhatsApp, Conector VPN, Central do Sistema, Central de Aparência, Painel do OneDrive, Central de Jogos.

## Apps de terceiros

Chrome (trabalho), Firefox (pessoal), DataGrip, Notepad Next, ONLYOFFICE com as fontes Aptos (Microsoft 365 web como reserva), Steam, Heroic, Spotify, Bitwarden, Waydroid com Google Play, QEMU/KVM (Karton ou virt-manager), ES-DE com emuladores, DuckStation (AppImage oficial), Haruna, Elisa. Do KDE: Konsole, Dolphin, Ark, Plasma Vault, Monitor do Sistema, Centro de Informações, KCalc, Spectacle, Gwenview, KDE Partition Manager, Kdenlive (exportação de vídeo pela placa de vídeo via VA-API, prévias leves para edição). Claude Desktop (app oficial da Anthropic, beta para Linux: a fábrica reempacota o .deb oficial verificado). Sem loja de apps.

Navegadores (Chrome e Firefox) ficam na via rápida de segurança: a fábrica publica a versão nova no mesmo dia, sem o atraso de 7 dias.

## Fábrica e atualizações

- Repositório público; nenhum dado pessoal.
- Fábrica no GitHub Actions: compila, assina, testa em VM e publica.
- Canal com atraso de 7 dias; a Central do Sistema avisa e o usuário decide quando aplicar.
- Via rápida no mesmo dia para Chrome e correções de segurança.

## Ajustes desde o planejamento

- **Canal com atraso:** o Arch Linux Archive não é feito para uso diário e é lento. Em vez de usar o arquivo como espelho, a fábrica guarda uma foto diária só dos índices de pacotes (`core.db`, `extra.db`, `multilib.db`). O pacman lê o índice de 7 dias atrás e baixa os pacotes dos espelhos normais; o arquivo do Arch fica só como último recurso para versões que já saíram dos espelhos. A validar na Etapa 1.

- 14/12/2026 — Apps KDE enxugados: saem Arianna, Kasts, Marble, Knights/GNU Chess e Kamoso (serraos-desktop 0.1.10); KWeather fica.
- 14/12/2026 — SSH: gerenciador SSH do Konsole no lugar do Termius (Termius tem interface própria e não se integra ao visual do SerraOS).
- 14/12/2026 — Conector VPN (serraos-vpn): openfortivpn --saml-login como serviço do sistema (serraos-vpn.service, KillMode=mixed para o openfortivpn desfazer rotas e DNS); quem está no wheel liga e desliga sem senha (regra polkit só para esse serviço); o servidor é gravado em /etc/serraos/vpn.conf pelo vpn-ajuda via pkexec (senha uma vez). O app abre o login no Chrome, mostra o estado, avisa quedas e reconecta sozinho (até 3 tentativas). DNS: o openfortivpn escreve no /etc/resolv.conf do NetworkManager (sem systemd-resolved) — observar no dia de trabalho. Reserva: FortiClient oficial.
- 14/12/2026 — serraos-app confere atualizações uma vez por dia (antes a cada 6 h), a pedido do Fernando.
- 15/12/2026 — Clima: pacote serraos-clima = fonte Open-Meteo oficial do KDE (kdeplasma-addons master, chega no Plasma 6.9) trazida para o 6.8, em português, com a direção do vento corrigida; id serraos_openmeteo. Preso a kdeplasma-addons<6.9 (a estrutura de dados muda no 6.9): quando o 6.9 chegar ao canal, remover o pacote e trocar para a fonte "openmeteo" do KDE com um ajuste de sessão. O ajuste 20-clima-open-meteo.js troca a BBC pela nova fonte uma vez por usuário.
- 15/12/2026 — Notepad Next: pacote da fábrica (v0.15), com a tradução pt_BR completada (66 textos) e fonte padrão Cascadia Mono (no lugar da Consolas, que é proprietária); é o editor padrão de textos e código (/etc/xdg/kde-mimeapps.list no serraos-desktop). Servidores: sem Dolphin/sftp; ficam para o app SSH próprio.
- 15/12/2026 — Impressora Epson L3210 (USB): o PC de testes vira servidor de impressão. CUPS + Avahi como serviços do sistema (funcionam sem ninguém entrar na sessão; o disco abre sozinho pelo TPM), impressora compartilhada na rede local e anunciada como AirPrint/IPP (Mac e Windows sem driver). Desligar pelo botão do gabinete na tela de login = desligamento normal. Driver: o ESC/P-R livre da Epson (escpr 1.8.10, GPL) tem L3250/L3260 mas não a L3210 (Epson trata a L3210 num pacote próprio fechado, 202101w); antes de decidir, conferir no PC se a L3210 tem IPP-USB (impressão sem driver).
- 15/12/2026 — L3210: o escpr livre (perfil da L3250) imprimiu página em branco — a L3210 não entende o ESC/P-R genérico. Passa a usar o driver oficial da Epson (202101w, com parte fechada): o site da Epson recusa download por programa, então o Fernando baixa o .deb no navegador e o serraos-app (tipo novo "arquivo") monta o pacote; serraos-impressora prefere esse driver quando presente. Sem atualização automática desse driver.
- 15/12/2026 — OneDrive: cliente abraunegg (2.5.12, fábrica) com duas configurações (~/.config/serraos-onedrive/{pessoal,empresa}), pastas "OneDrive - Pessoal" (~3 GB) e "OneDrive - Quipux" (~5 GB), tudo sincronizado (sem arquivos sob demanda; o Fernando prefere tudo no PC). Serviço de usuário serraos-onedrive@<conta>; ícones próprios de pasta (nuvem; a da empresa com maleta), sem usar o logotipo da Microsoft. Painel do OneDrive (app próprio) depois do login das duas contas validado.
- 15/12/2026 — Escritório: WordCraft/GridCraft/DeckCraft (ArtCraft, MIT/Apache, Rust; versões 0.2x, jovens) pelo serraos-app tipo github: o projeto publica pacote do Arch assinado (GPG, chave ArtCraft Linux Release Signing Key 2B76741B414AAD6CD33E631213A005C0B9D7C3ED, presa na receita) e SHA256SUMS assinado; vai direto ao pacman e atualiza uma vez por dia.
- 15/12/2026 — ArtCraft descartada no teste com arquivos reais (compatibilidade ok na ida e volta com o Office do Mac, mas apps inacabados: DeckCraft inteiro em inglês, GridCraft com barra de título própria e datas 9/9/2026, textos de diálogo em inglês). No lugar: ONLYOFFICE Desktop Editors (AGPL-3.0, interface parecida com a do Office, traduzido, OOXML nativo). A fábrica remonta o .deb oficial do GitHub com SHA-256 fixa (atualização = subir pkgver); ajustes: --system-title-bar (tema do sistema), menu em português, não pega .txt/.md/PDF, dicionários só pt/en/es. Fontes Aptos (padrão do Office desde 2023; sem elas o texto troca de largura e quebra linha) pelo serraos-app tipo zip: download oficial da Microsoft, soma fixa na receita, não redistribuídas.
- 15/12/2026 — Teams: a Microsoft não tem app de Teams para Linux. Escolhido app do SerraOS que abre a versão web numa janela própria do Chrome (--app), no perfil normal (SSO com a conta da Quipux já usada pela VPN), em vez do teams-for-linux (Electron da comunidade, login separado) ou de um app Qt WebEngine (risco em chamadas e compartilhamento de tela). Ícone próprio (sem o logo da Microsoft). Não inicia com o sistema.
- 16/12/2026 — Teams revisto: o Fernando quer segundo plano (fechar para a bandeja). O Chrome não permite isso; adotado o teams-for-linux (comunitário, GPL-3.0, versões semanais) rodando no Electron do Arch para que a segurança do motor venha pelo pacman. Um app 100% próprio foi descartado (refazer anos de correções para as mudanças do Teams web). O app no Chrome continua como reserva.
- 16/12/2026 — Rumo dos apps de terceiros: o SerraOS existe para ter apps próprios com interface única. Na Etapa 5 os apps oficiais (ONLYOFFICE, Apidog, SQL Developer, AnyDesk, Telegram…) servem de ponte para o dia de trabalho completo; depois serão trocados por apps próprios, um a um, por ordem de incômodo. Candidatos já levantados: SSH (Termius), cliente de APIs (Apidog: uso só individual, GET/POST com JSON ou SOAP, URLs digitadas, sem ambientes/scripts/testes) e escritório (ONLYOFFICE). O Fernando usa muitos programas, mas de forma simples: o que atrai são as facilidades e a interface.

## 17/12/2026 — Vidro fosco nas janelas: Darkly com ajustes do SerraOS
- Pedido: lateral e topo translúcidos como no macOS. O Breeze pinta tudo sólido, sem opção.
- Escolha: Darkly (derivado do Breeze, GPL), compilado pela fábrica com ajustes nossos (pacote `darkly`), em vez de um estilo do zero (dezenas de milhares de linhas e o mesmo limite abaixo).
- Limite conhecido: só apps de janela clássica (QtWidgets: Dolphin, Konsole, Notepad Next, Okular…) ficam com o topo translúcido. Apps em QML/Kirigami (Configurações, Haruna, Merkuro) e apps que desenham a própria janela (Firefox, Telegram) ficam sólidos.
- Ajuste nosso (`titulo-por-app.py`): título translúcido só nos apps da lista `TranslucentTitleBarApps` (darklyrc), para não ficar um título de vidro em cima de um cabeçalho sólido.
- Manutenção: a decoração depende da versão do Plasma; a cada Plasma novo, subir o pkgrel do `darkly`.
- Lição: o KDE guarda os padrões do tema aplicado em ~/.config/kdedefaults; mudar /etc/xdg não basta num PC já em uso — é preciso reaplicar o tema global.

## 18/12/2026 — Volta ao KDE puro e limpeza do código
- O Fernando não gostou do resultado (ícones da bandeja grandes, barras altas) e teve medo de as mudanças em série estarem sujando o código e quebrando o que funcionava (a troca claro/escuro tinha parado: o `plasma-apply-lookandfeel` manual desliga o automático).
- Decisão: KDE puro, ajustando só o que o próprio KDE oferece nas Configurações. Breeze em estilo de apps, decoração, estilo do Plasma, ícones e tela de carregamento; menu Kickoff; ilhas todas com 44. Escolhas dele para ícones, menu e tela de carregamento.
- Saíram da fábrica: `darkly`, `fluent-icon-theme`, `plasma6-applets-appgrid`, o estilo do Plasma "serraos", os ícones SerraOS e os "ajustes de sessão" (scripts rodando a cada login).
- Ficam (opções do KDE): papel de parede, fontes, cor de destaque, troca claro/escuro pelo sol, três ilhas, clima Open-Meteo, notificações no canto, apps fixados, perfil do Konsole. Os temas globais SerraOS Claro/Escuro ficam só como pacote dessas escolhas.
- Limpeza junto: conta da empresa e Chrome fora do OneDrive (login no navegador padrão), tipos de receita da Quipux fora do serraos-app, restos de diagnóstico na prévia e na sondagem.
- Regra daqui em diante: antes de mexer no visual, conferir se o KDE já oferece a opção; código nosso só para o que não existe.
- Esclarecimento do Fernando (18/12/2026): a meta de interface igual em todos os apps continua. O que mudou é só a referência: em vez de um visual nosso, o do próprio KDE (Breeze). App que destoar do Breeze continua sendo problema a corrigir.

## 18/12/2026 — Jogos e Waydroid (antes Etapa 6 e parte da 7)
- Só a Steam (com Proton); Epic fica para depois. A própria Steam faz o papel de central de jogos (a Central de Jogos própria sai do plano por enquanto).
- Agendador scx_lavd sempre ligado, no modo automático (o GameMode foi descartado no mesmo dia: só liga com opção digitada em cada jogo); MangoHud escondido (Shift direito + F12).
- Controle do Xbox por Bluetooth do PC e por cabo: kernel ganha uhid e hid_microsoft (e perde os módulos da VPN).
- Emuladores agora: ES-DE (tela de console, em tela cheia) com núcleos do RetroArch para Mega Drive, Super Nintendo, Nintendo 64 e PS1; ROMs e BIOS por conta do Fernando.
- Waydroid com Google Play e tradução ARM; sem lista de apps definida (ele vai testando).
- Fortnite: roda no Linux em beta desde 02/12/2026, mas o antitrapaça (EAC Linux v2) exige kernel assinado por chaves reconhecidas pela Epic; com chaves e kernel próprios, provavelmente não funciona. Fica para investigar depois, se ele quiser.
- 18/12/2026: Bitwarden (app oficial, pacote do Arch) entra no sistema a pedido do Fernando: é onde ficam as senhas dele. Visual próprio (Electron), como o Telegram; no Firefox, a extensão oficial faz o preenchimento nos sites.
- 18/12/2026: qBittorrent (pacote oficial do Arch, Qt: segue o Breeze) para torrent/magnet, no lugar do Free Download Manager que o Fernando usa no Windows (código fechado, fora dos repositórios). Padrão para .torrent e links magnet.

## 19/12/2026 — NTSync ligado no boot e MangoHud pela variável

O SotTR rodava 8,7% abaixo da CachyOS com o processador como gargalo: o módulo `ntsync` (o kernel tem, como módulo) não carregava, e o Proton 11 voltava ao método antigo de sincronização. O `serraos-jogos` agora carrega o módulo pelo `modules-load.d`; o acesso ao `/dev/ntsync` o systemd já libera. Resultado: empate com a CachyOS. O scx_lavd ficou ligado durante o teste e não era a causa.

O MangoHud aparecia ligado nos jogos da Steam porque o contêiner da Steam não enxerga `/usr/share` do sistema e ignorava o arquivo de configuração. A configuração passou para a variável `MANGOHUD_CONFIG`, que entra no contêiner. Ele continua carregado em todo app Vulkan, mas escondido; não incomoda.

## 19/12/2026 — Interface: o plano é do ChatGPT

A regra do "KDE puro" (18/12) deixa de valer. A identidade visual (Pure Glass) e o plano de implementação vêm do ChatGPT, que já mapeou o que o KDE oferece e o que precisa ser desenvolvido. O papel do Claude: validar tecnicamente, chegar a um consenso com ele quando algo não for viável (explicando o motivo e propondo alternativa) e implementar. Modificações no KDE e apps próprios estão liberados quando forem o caminho para chegar no visual desejado.

## 19/12/2026 — Pure Glass 0.4: protótipo da barra, dock e Central de Aplicativos

Pacote `serraos-pure-glass` (fora do serraos-desktop enquanto for protótipo). `serraos-pure-glass ativar` guarda os painéis e monta a barra de 36 px no topo (símbolo da Serra, relógio no centro, bandeja) e a dock flutuante de 64 px; `desativar` devolve os arquivos guardados.

- Central de Aplicativos: programa próprio (C++/QML) que fica carregado e abre pelo D-Bus (`org.serraos.Central`). Duas superfícies layer-shell: o escudo (tela inteira, transparente, fecha ao clique) e a central (área útil, teclado exclusivo enquanto aberta). Lista pelo KApplicationTrader, abertura pelo KIO ApplicationLauncherJob, vidro pelo KWindowEffects (opaca sem desfoque), atualização da lista pelo KSycoca.
- Tecla Super: a primeira tentativa (ModifierOnlyShortcuts no kwinrc) não funciona mais — desde o Plasma 6 o Super sozinho é um atalho do kglobalaccel, e o do Plasma aciona o widget do painel que se declara lançador. Por isso o símbolo da Serra é um widget próprio que se declara `org.kde.plasma.launchermenu`: o Super segue sendo do Plasma e nenhum atalho é alterado.
- Relógio no centro: dois espaçadores flexíveis; o próprio espaçador do Plasma calcula o tamanho para centralizar o item do meio.
- VM (software, sem GPU): todos os critérios passaram, menos a primeira letra digitada 60 ms depois de soltar o Super (foi para o editor). A abertura é medida (`serraos-pure-glass estado`) para decidir no PC.
- 20/12/2026 — teste no PC: digitação rápida após o Super toda na busca; Enter, setas, Tab, Esc, Super e clique fora aprovados. O símbolo da Serra não aparecia (o widget ficava sem tamanho no painel); corrigido na 0.4.5 com a mesma estrutura do widget "Mostrar área de trabalho" do Plasma, conferido na VM. O `estado` agora acha a Central pelo D-Bus.

## 20/12/2026 — Sessão começa limpa

O KDE reabria os apps da sessão anterior (o Konsole aparecia sozinho ao ligar). Escolha do Fernando: começar sem nenhum app. `serraos-visual` instala `/etc/xdg/ksmserverrc` com `loginMode=emptySession`.

## 20/12/2026 — Pure Glass 0.5: visual da Central pelos tokens da direção criativa

`qml/Tokens.qml` concentra geometria (Central 1600 × 960, cantos 32, ícones 112, busca 64/32/24, filtros 40/20/18, nomes 20), cores Pure Glass Dark/Light (vidro com opacidade só no fundo; fundo sólido sem desfoque) e a duração de abertura (150 ms × fator de animação do KDE). Escala pelo tamanho do texto do sistema (10 pt = 1) e encolhe se a área útil não comportar. Filtro Jogos (categoria Game tem prioridade, porque a Steam também se declara Network). `serraos-pure-glass medir [N]` mede do Super solto (teclado virtual uinput, com sudo) até o primeiro quadro da Central, e a memória antes/depois. Ocultar apps da grade fica para uma etapa separada.
- 20/12/2026 — 0.5 aprovada no PC (latência Super→Central 1,7 ms em média, memória estável em 84 MB). Super em jogo minimiza o jogo: Fernando prefere assim. Pedido dele para a próxima rodada: Central menor, entre a 0.4 e a 0.5.

## 20/12/2026 — Pure Glass 0.5.2 r3: transparência por nível

- Tabela única em `/usr/share/serraos/pure-glass/materiais.json` (pacote serraos-pure-glass), lida pela Central de Aplicativos e pela Central de Aparência. Preferência por usuário: `~/.config/serraos-pure-glassrc`, `[Materiais] Transparencia=off|low|medium|high` (sem chave = Média). Gravada com aviso do KConfig (Notify); a Central acompanha pelo KConfigWatcher, sem consultas periódicas. `serraos-aparencia --transparencia <nível>` na linha de comando.
- Desativada ou KWin sem desfoque: fundo sólido e nenhum pedido de desfoque; a preferência não muda.
- Apoio de leitura no claro (mancha clara difusa sob nomes, filtros inativos, mensagem e páginas): ajustado para 0.24 (Média) e 0.36 (Alta) para os nomes ficarem em ~4,4–5,0:1 sobre preto. Texto principal claro #152029; busca branca a 30% no claro com Média/Alta; texto secundário vira o principal onde o contraste cai.
- Medido na VM: no escuro sobre fundo branco, Alta fica em ~3,7:1 (Média ~4,7:1). Correção proposta à direção criativa (apoio escuro); a tabela já aceita, valores zerados.

## 20/12/2026 — MangoHud só nos jogos

O Spectacle caía ao gravar vídeo: o backtrace mostra o MangoHud (camada Vulkan, ligado no sistema todo por MANGOHUD=1) quebrando no vkCreateDevice que o Qt Multimedia chama para a prévia do vídeo. Agora o MangoHud só liga pela Steam: o serraos-jogos 0.1.5 cria `/usr/local/share/applications/steam.desktop` (cópia do atalho com `env MANGOHUD=1`), refeita por gancho do pacman a cada atualização da Steam; os jogos herdam a variável. A configuração (escondido, Shift direito + F12) continua global em MANGOHUD_CONFIG.
- 20/12/2026 — central opaca logo depois do login, mesmo com Média: o KWindowSystem só se conecta ao KWin na primeira consulta e respondia "sem desfoque" na primeira abertura (o KWin tinha o efeito carregado). Correção (0.5.8): a consulta é feita já ao iniciar a central e, se ainda disser que não, pergunta ao KWin pelo D-Bus (isEffectLoaded blur).
- 20/12/2026 — confirmado no PC: com o MangoHud só pela Steam, Shift direito + F12 continua mostrando o medidor nos jogos.

## 21/12/2026 — Pure Glass 0.5.2 r4: leitura da Central de Aplicativos

- `materiais.json` passa a ter valores por tema, nível e componente: fundo e dica da busca, filtro ativo (pílula grafite #202B34 com texto #F5F7F9 no claro; clara #EDF2F6 com texto #152029 no escuro), filtros inativos e apoios separados para nomes, fileira de filtros e páginas. A Central de Aparência lê as mesmas chaves para a amostra.
- Seleção e foco separados: só o filtro escolhido é preenchido; o foco do teclado é um anel de 2 px na cor de destaque, 3 px fora da pílula.
- Apoio de leitura: uma faixa difusa sob a fileira inteira de filtros e uma por fileira da grade cobrindo as duas linhas do nome (largura das células ocupadas, não do texto). Sem apoio por nome.
- Escuro, Média e Alta: dica e campo da busca com a cor principal (#EDF2F6) sobre campo escurecido (preto 20% na Média, 35% na Alta). Apoio escuro: nomes 0,12 na Média (o nome do item selecionado ficava em 4,17:1 sobre fundo branco; 0,12 é o mínimo que resolve com folga) e 0,30 na Alta; filtros e páginas 0,30 só na Alta.
- Teste: `[Materiais] SemTextoTeste=true` deixa os textos da Central invisíveis (mesma posição, apoio e seleção) para medir o fundo atrás dos traços em pares idênticos.
