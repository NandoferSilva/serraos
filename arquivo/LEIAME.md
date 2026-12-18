# Arquivo

Apps que saíram do SerraOS em 17/12/2026, quando o trabalho passou a ficar todo no Mac
(a TI da Quipux liberou a VPN só para máquinas da empresa). Ficam guardados como referência,
**sem manutenção e fora da fábrica** (a fábrica só constrói `pacotes/`).

| Pasta | O que era |
| --- | --- |
| `serraos-vpn` | Conector VPN (app Qt + openfortivpn com login SAML no navegador) |
| `serraos-teams` | Teams web numa janela do Chrome |
| `teams-for-linux` | Teams (teams-for-linux no Electron do Arch, menus traduzidos) |
| `onlyoffice-desktopeditors` | ONLYOFFICE remontado (barra do sistema, planilhas em pt-BR) |
| `serraos-app-apps/chrome` | Receita do Google Chrome (repositório apt oficial) |
| `serraos-app-apps/datagrip` | Receita do DataGrip (JetBrains, soma SHA-256) |
| `serraos-app-apps/slack` | Receita do Slack (repositório apt oficial) |
| `serraos-app-apps/apidog` | Receita do Apidog (tipo zipdeb) |

Para trazer um de volta: mover a pasta de volta para `pacotes/` (ou `pacotes/serraos-app/apps/`),
subir a versão e conferir se ainda constrói. As receitas do serraos-app usam os tipos `apt`,
`jetbrains` e `zipdeb`, que saíram do serraos-app em 18/12/2026: recuperar o trecho do
serraos-app 0.7.0 no histórico do git.
