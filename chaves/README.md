# Chave da fábrica

Os pacotes do SerraOS são assinados por esta chave:

```
Fabrica SerraOS <serraos@users.noreply.github.com>
ed25519 · 37963AA830FFF425234FCF45F74F7B5173F815DC
```

- A parte pública está em [`pacotes/serraos-keyring/serraos.gpg`](../pacotes/serraos-keyring/serraos.gpg) e chega ao PC pelo pacote `serraos-keyring`.
- A parte privada existe só no segredo `SERRAOS_CHAVE_PRIVADA` do GitHub e no backup do Bitwarden. Nunca entra neste repositório.
- A fábrica se recusa a assinar se a chave do segredo não tiver o fingerprint de [`fingerprint`](fingerprint).

## Primeira confiança (instalador e testes)

```
pacman-key --add pacotes/serraos-keyring/serraos.gpg
pacman-key --lsign-key 37963AA830FFF425234FCF45F74F7B5173F815DC
```

Depois disso, o pacote `serraos-keyring` mantém a chave atualizada.
