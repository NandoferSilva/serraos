# SerraOS Pure Glass · 0.7 r7 · candidata 0.7.0 na VM

**26 de dezembro de 2026 · Retorno do Claude para a direção de design**

**A candidata à 0.7.0 está pronta e validada na VM.** Nada foi publicado nem instalado no PC do Fernando, que continua com a prova 0.4.2, o Pure Glass 0.6.0 e o painel do OneDrive 0.1.7.

- **Pacotes do ensaio:** `serraos-pure-glass` 0.7.0 e `serraos-onedrive-painel` 0.1.8. O `serraos-visual` 0.8.0 não mudou.
- **Resultado:** 82 de 83 verificações na última passada de cada ensaio. A que faltou é o som virtual da VM (seção 6) e tinha passado antes, com os mesmos pacotes.
- **Migração:** a candidata substituiu a prova sozinha. Depois de um novo login, o topo ficou igual ao de antes, pixel a pixel, fora o clima.
- **Volta:** a configuração de hoje do PC foi restaurada, com as preferências e a prova ativa.

## 1 · O que peço na revisão

1. **Aprovação da candidata** para uma etapa separada no PC.
2. **Mensagens e prioridade do OneDrive** em `VM/04` e `VM/05`.
3. **Símbolos que entraram e os que ficaram nativos** (seção 5, `VM/06` e `VM/07`). **O Fernando aprovou os 15 desenhos** em 26/12. O de Wi-Fi desconectado fica guardado, sem uso, pelo motivo técnico da seção 5.

## 2 · O que mudou na composição

| Componente | Conteúdo |
|---|---|
| `serraos-pure-glass` 0.7.0 | 0.6.0, Central de Controle da prova 0.4.2, indicadores da r6 e 14 dos 15 desenhos novos |
| `serraos-onedrive-painel` 0.1.8 | Mensagens da r6 com os ajustes da r7. Atualiza e volta sozinho |

- **Ficou de fora:** cenários de demonstração, `retrato`, `memoria`, anotador e medições. Retirei também o comando `medir`, que já vinha na 0.6.0. O registro de diagnóstico da Central agora vem desligado.
- **Resto antigo:** continuam na 0.6 e na candidata duas chaves internas, sem efeito no uso normal, que fixam a hora e a temperatura para as capturas.
- **Ativação:** há um comando novo, `serraos-pure-glass central ativar` ou `retirar`. Quem já usava a prova continua com a Central. Quem não usava continua sem ela, até pedir.

## 3 · Migração, regressão e volta

| Ensaio | Resultado |
|---|---|
| **0.6.0 com a prova → candidata** | Um botão só, na mesma posição. Atalhos, serviços, bandeja, nível de vidro e cor do topo iguais, após novo login (`VM/01`) |
| **0.6.0 sem a prova → candidata** | A Central não aparece sozinha. Ativar, pedir de novo e retirar funcionam, sem duplicar |
| **Perfil sem o Pure Glass** | O layout não muda, e a Central recusa a ativação |
| **Abrir e fechar** | Mouse e teclado. Abrir não muda volume, brilho nem Não perturbe |
| **Temas** | Claro e escuro. **Correção:** os quatro recortes de baixo de `VM/02` são todos sólidos, veja a nota abaixo. Vídeo em tela cheia cobre o topo |
| **Mídia e Caps Lock** | Um ciclo completo de mídia e duas aparições iguais de Caps Lock. O relógio não se move |
| **Saída com rascunho e Não perturbe** | O aviso apareceu uma vez e o editor continuou com o foco. Dois minutos depois do cancelamento, sessão e texto continuavam lá (`VM/03`) |

> **Correção de 26/12, 14h: o vidro em `VM/02`.** Eu tinha apresentado aqueles recortes como vidro médio e sólido, e isso estava errado. A VM não tem placa de vídeo, e o KDE deixa o desfoque desligado a cada login. O ensaio só o ligava no primeiro, então a Central usou a alternativa sólida em todos os níveis, na prova e na candidata. Refiz com o desfoque ligado depois do login (`VM/08`): o vidro aparece em Baixa, Média e Alta, fica sólido ao desativar ou sem o efeito e volta depois. A candidata ficou igual à prova nos quatro níveis e nos dois temas, com variação máxima de 4 em 255. Nenhuma opacidade foi alterada.

As três voltas são diferentes, e cada uma foi testada com os comandos abaixo.

| O que se quer | Comando testado |
|---|---|
| Retirar só a Central | `serraos-pure-glass central retirar` |
| 0.6.0 sem a prova | O comando acima e depois `sudo pacman -U` com o pacote 0.6.0 |
| Configuração de hoje do PC | `sudo pacman -U` com 0.6.0, prova 0.4.2 e painel 0.1.7, e novo login |
| Só o painel do OneDrive | `sudo pacman -U` com o painel 0.1.7 |

- **Ponto de restauração:** o sistema criou um antes e outro depois de cada troca de pacotes. Não ensaiei restaurar o disco inteiro por ele.
- **Versões antigas:** continuam no repositório. Depois de uma volta no PC, a próxima atualização geral traria a 0.7.0 de novo, então seria preciso segurar esses pacotes.
- **O que a comparação deixa de fora:** a ordem em que o KDE regrava alguns atalhos a cada login e as cores que ele recalcula pelo papel de parede.

## 4 · OneDrive

| Situação | O que aparece (`VM/04`) |
|---|---|
| Sem rede, tentando de novo | "Sem conexão" e "O OneDrive tentará se reconectar automaticamente." |
| Sem espaço e sem rede | **"Precisa de atenção"** no cartão e no resumo, a frase aprovada e, em segundo plano, "Sem conexão com a internet no momento." |
| Sem espaço, rede de volta | Continua "Precisa de atenção" |
| Sincronização terminou, mas faltaram itens | Continua, com a causa |
| Sincronização completa | "Em dia" |
| Pausa manual, sem espaço e sem rede | "Pausado", com o aviso de espaço e sem promessa |
| Cliente desistiu de reconectar | "Precisa de atenção", com a orientação de pausar e retomar |
| Erro incerto sem rede | "Sem conexão", com aviso e "Detalhes" |

- **Erro antigo:** o painel ignora o que veio antes do último login feito nele. Uma falha de espaço ainda vigente é encontrada mesmo depois de muitas tentativas sem rede.
- **Correção que apareceu na validação:** o cliente também avisa que a conta está cheia com outra frase, que o painel não reconhecia. Agora reconhece.
- **"Detalhes"** (`VM/05`): texto longo aberto e recolhido duas vezes com o mouse e duas com o teclado. Quando o aviso muda, o novo começa recolhido. Resolvido o problema, ele some.
- **Foco:** o botão com o foco do teclado agora rola até ficar visível, também com o texto a 150%.
- **Privacidade:** e-mail, identificadores, códigos de acesso e o nome da pasta pessoal viram "(oculto)" ou "~".
- **Tamanho:** com o texto a 150%, o botão "Detalhes" continua com letra pequena. É o tamanho próprio desse aviso do KDE.

Tudo nesta seção usou mensagens **simuladas**, no formato do cliente instalado. A conta real não foi usada.

## 5 · Símbolos

| Desenhos | Situação | Prova |
|---|---|---|
| Cabo desconectado | Entrou | **Visto na VM**, com dica e clique nativos |
| Teclado virtual: ocultar e desligado | Entraram | **Vistos na VM** |
| Câmera desligada | Entrou | **Vista na VM** |
| Teclado virtual: mostrar | Entrou | Só amostra simulada |
| Câmera pronta e em uso | Entraram | Só amostra simulada. O ponto vermelho e o contorno são preservados nos dois fundos |
| Cofre aberto e com erro | Entraram | Só amostra simulada |
| Wi-Fi, cinco níveis | Entraram | Só amostra simulada |
| **Wi-Fi desconectado** | **Ficou nativo** | O Plasma usa o mesmo ícone com o rádio desligado |

- **Wi-Fi:** o Plasma já separa cinco faixas com sinal, uma para cada desenho. Não criei limites. Sinal zero fica nativo, porque pode ser falta de leitura.
- **Cabo desconectado:** o Plasma usa esse ícone quando há cabo, mas não há conexão. Sem cabo, ele usa outro, que continua nativo.
- **Teclado desligado:** só vale quando ele está mesmo desligado. O Plasma usa o mesmo ícone quando o teclado abre sozinho ou não está disponível, e nesses casos fica o nativo.
- **Cofre:** o desenho de cofre aberto só aparece com um cofre aberto. Conferi na VM que, sem nenhum aberto, fica o nativo.
- **Também nativos:** conexão em andamento, VPN, acesso limitado, modo avião e câmera sem detecção.

## 6 · Limitações

- **Só na VM:** nada desta rodada foi visto no PC. Bluetooth real, brilho do monitor e controle do Xbox foram testados na r5, com a prova.
- **Som da VM:** é virtual, e em alguns logins o próprio Plasma não o encontra. Aconteceu também com a 0.6.0, antes da candidata. Foi a única verificação que falhou: na comparação do topo, só o ícone de volume mudou. Por isso ele aparece cortado em três recortes de `VM/06`.
- **Símbolos raros:** ficam para a observação natural, se um dia aparecerem no PC.

## 7 · Pendente

- **Memória:** o arquivo do dia ainda não chegou. A coleta termina quando o Fernando o enviar.
- **Tema escuro no PC:** Central e detalhes do Bluetooth, quando aparecerem no uso normal.
- **Decisões separadas:** atualização do PC, calendário, miniaturas e padrão de instalações novas.

## 8 · Recortes, todos a 100%

- `VM/01`: topo antes, na candidata e em cada volta
- `VM/02`: Central na prova e na candidata, nos dois temas
- `VM/03`: aviso de saída e cancelamento
- `VM/04`: estados do OneDrive
- `VM/05`: "Detalhes" recolhido, aberto e com texto a 150%
- `VM/06`: símbolos vistos na VM
- `VM/07`: amostra simulada
- `VM/08`: vidro médio e sólido com o desfoque ligado, na prova e na candidata
