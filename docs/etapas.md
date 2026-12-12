# Etapas de construção

Cada etapa só começa quando o portão da anterior é cumprido e aprovado pelo Fernando.

| # | Etapa | Conteúdo | Portão | Situação |
| --- | --- | --- | --- | --- |
| 1 | Fundação | Repositório, fábrica de pacotes, assinatura e canal com atraso | Pacote assinado publicado | Concluída |
| 2 | Kernel e instalador | Kernel SerraOS e LTS, sistema base, instalador testado em VM | Instalador conclui numa VM | Concluída, aguardando aprovação |
| 3 | Instalação no PC de testes | Medição da CachyOS, Secure Boot, criptografia TPM, snapshots | Volta de snapshot pelo boot funciona | — |
| 4 | Interface | Tema, ilhas, fontes, papéis de parede, login, Central de Aparência | Tema e fontes aprovados | — |
| 5 | Trabalho | VPN, DataGrip, Notepad Next, ArtCraft, OneDrive, impressora | Um dia de trabalho completo | — |
| 6 | Jogos e mídia | Steam, Proton, Central de Jogos, MangoHud, ES-DE, codecs | Benchmarks acima da CachyOS | — |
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

Pendências menores para a Etapa 3: identidade do sistema (o boot ainda diz "Arch Linux"); Secure Boot, TPM e snapshots no menu.
