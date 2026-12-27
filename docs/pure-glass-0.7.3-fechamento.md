# SerraOS · Pure Glass 0.7.3 · Fechamento

27/12/2026 · **0.7.3-2 publicada, instalada e aprovada por Fernando no PC**

## Resultado

> "Tudo funcionando conforme os testes e com as correções de tempo aplicadas. Ficou perfeito!"

Nenhuma regressão relatada e nenhuma reversão necessária. A 0.7.3 pode ser registrada como consolidada.

## Publicação

- Fernando autorizou a publicação em 27/12, às 17:57.
- Foi publicado **o mesmo pacote dos ensaios**, e não uma nova compilação: `serraos-pure-glass-0.7.3-2`, SHA-256 `414a703b57bdb6d4323627a5bdd4234df50d09b603b31eb97e1124a2cff51633`.
- Baixei o pacote do canal depois da publicação. A soma, o índice e a assinatura da fábrica conferem.
- O teste automático de instalação, que roda depois de cada publicação, passou.
- **Novidade na fábrica:** ela agora pode receber um pacote já ensaiado, conferir a soma e só assinar. Se a soma não bater, para sem publicar.

## Conferência no PC, depois de atualizar

| Ponto | Resposta |
|---|---|
| Atravessar a Dock sem parar: nada abre | OK |
| Parar num aplicativo: tempo da miniatura | OK |
| Passar entre imagens e sair: janelas e foco voltam | OK |
| Vídeo: pausar e retomar com o outro programa visível | OK |
| Dock sem o alto-falante | OK |
| Dica da hora com o tempo de sempre | OK |

**Versão instalada.** Fernando confirmou o tempo novo na Dock com a dica da hora no tempo antigo. Ele já tinha desfeito o teste manual do tempo, então essa combinação só existe na 0.7.3-2. O texto do comando de conferência não foi enviado.

## O que a 0.7.3 trouxe

- Miniaturas da Dock com o desenho Pure Glass e imagens ao vivo.
- Controles de mídia sob a janela certa; seletor compacto quando o destino é incerto.
- Ver a janela ao passar o mouse na imagem.
- Dock sem o alto-falante.
- Seletor abrindo com 350 ms.

## Volta, se um dia for preciso

Com a 0.7.3 ainda instalada, primeiro `serraos-pure-glass miniaturas voltar`; só depois reinstalar a 0.7.2. O caminho foi ensaiado na VM, e o pacote da 0.7.2 está guardado no PC e no canal.

## Fila

1. **Na VM:** releitura única de Anterior e Próximo, que faltam de vez em quando na abertura do seletor.
2. **Próxima alteração do topo:** realce branco a 12% para a hora branca.
3. **Para observar em uso normal:** miniaturas no tema escuro no PC (os testes físicos foram no claro), grupos com muitas janelas e jogo em tela cheia.

Nenhum desses itens impede o fechamento. **A direção define o próximo componente**; pelo registro, a harmonização dos popups de clima e bandeja.
