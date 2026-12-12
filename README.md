# SerraOS

Distribuição Linux pessoal, baseada no Arch Linux e no KDE Plasma, feita sob medida para um PC específico (Ryzen 5 5600GT + Radeon RX 7600), com apps próprios e visual coerente em todo o sistema.

> Projeto pessoal. Não é uma distro de uso geral e não há suporte para outros computadores.

## Diretrizes

- Rápido, sem abrir mão da segurança, usando o que há de mais moderno no kernel Linux.
- Tudo o que hoje é feito no Windows, feito no Linux.
- Interface coerente: nenhum app destoa do tema do sistema.
- Nenhuma atualização pode exigir formatar o PC.

## Estrutura

| Pasta | Conteúdo |
| --- | --- |
| `docs/` | Decisões do projeto e andamento das etapas |
| `pacotes/` | Receitas (PKGBUILD) de todos os pacotes que a fábrica compila |
| `chaves/` | Chave pública que assina os pacotes |
| `.github/workflows/` | A fábrica de pacotes e o canal de atualização com atraso |

## Como os pacotes chegam ao PC

1. Uma receita nova ou alterada em `pacotes/` dispara a **fábrica** (`fabrica.yml`).
2. A fábrica compila dentro de um contêiner Arch limpo, assina cada pacote e publica no release `repo`.
3. O PC usa esse release como repositório do pacman e só aceita pacotes com a assinatura da fábrica.

Todo dia o **canal** (`canal.yml`) guarda uma foto dos índices de pacotes do Arch. O PC lê a foto de 7 dias atrás, então só recebe versões que o mundo já usou por uma semana.

## Dados pessoais

Nenhum dado pessoal entra neste repositório. Endereço da VPN, e-mails, senhas e chaves privadas ficam só no PC ou nos segredos do GitHub.

## Andamento

Veja [`docs/etapas.md`](docs/etapas.md).
