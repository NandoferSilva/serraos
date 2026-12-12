# Medições: SerraOS × CachyOS

Mesmo PC (Ryzen 5 5600GT, RX 7600, 16 GB, Samsung 980), mesmos testes.
Ferramenta: `ferramentas/medir-referencia.sh`. Jogos: benchmark embutido, 3 rodadas.

## Configurações dos jogos

| Jogo | Configuração |
| --- | --- |
| Cyberpunk 2077 | Proton; opção de inicialização `%command% --launcher-skip`; 2560×1440 em janela sem borda; V-Sync off; limite de quadros off; predefinição Alto (o jogo mostra "Personalizado"); texturas Alta; ray tracing off; FSR/upscaling off; geração de quadros off; resolução dinâmica off |
| Shadow of the Tomb Raider | Proton forçado (não a versão nativa Linux); DirectX 12; 2560×1440 tela cheia exclusiva; V-Sync off; predefinição Alto; FidelityFX/upscaling off; anotar também o FPS de CPU (jogo) |

Forza Horizon 5 e Borderlands 3 (planejados antes) foram trocados: pedem 177 GB e 140 GB e não cabem no SSD de 256 GB do PC de testes.

## Sistema

| Medida | CachyOS (12/12/2026) | SerraOS |
| --- | --- | --- |
| Kernel | 7.3.8-1-cachyos | — |
| Boot: firmware (BIOS) | 12,3 s | — |
| Boot: loader + kernel + initrd + userspace | 1,9 + 2,3 + 1,6 + 3,4 = 9,2 s | — |
| RAM usada em repouso (KDE) | 1634 MB | — |
| 7-Zip total (MIPS, média de 3) | 76 561 | — |
| 7-Zip compressão (MIPS, média de 3) | 65 064 | — |
| 7-Zip descompressão (MIPS, média de 3) | 88 057 | — |
| SSD leitura sequencial (hdparm) | 1722 MB/s | — |
| sched_ext em repouso | nenhum | — |
| amd-pstate / EPP | active / balance_performance | — |

## Jogos (FPS médio, 3 rodadas)

| Medida | CachyOS (12/12/2026) | SerraOS |
| --- | --- | --- |
| Cyberpunk 2077: FPS médio (59,73 / 59,82 / 59,85) | 59,8 | — |
| Cyberpunk 2077: FPS mínimo (51,53 / 51,09 / 50,86) | 51,2 | — |
| Cyberpunk 2077: FPS máximo (71,83 / 72,60 / 72,71) | 72,4 | — |
| Shadow of the Tomb Raider: FPS médio (99 / 100 / 100) | 99,7 | — |
| SotTR: CPU jogo, média (136 / 136 / 137) | 136,3 | — |
| SotTR: CPU jogo, 95% (100 / 99 / 101) | 100 | — |
| SotTR: CPU render, média (254 / 255 / 257) | 255,3 | — |
| SotTR: GPU, média (102 / 102 / 102) | 102 | — |
| SotTR: limite da GPU | 99% | — |

Versões na medição CachyOS: Cyberpunk 2.51; SotTR v1.0 build 492.0_64. Rodada de aquecimento descartada antes das 3 válidas.
Os dois jogos ficaram limitados pela placa de vídeo (SotTR: 99% limitado pela GPU), então o FPS médio deve mudar pouco entre os sistemas; a diferença do kernel aparece mais nos números de CPU e nos mínimos.

Observação: os 12,3 s de firmware são da BIOS (antes do sistema). Não dependem do sistema operacional.
