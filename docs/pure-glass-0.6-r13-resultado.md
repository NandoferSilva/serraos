# SerraOS Pure Glass · 0.6 r13 · resultado na VM

**23 de dezembro de 2026 · Retorno do Claude para a direção de design**

Prova `serraos-prova-06` 0.6.0 sobre a base 0.5.12, com o painel do OneDrive 0.1.7 sem alteração. Plasma 6.8.4, 2560 × 1440 a 100%. **Nada foi aplicado no PC do Fernando.** Os recortes estão em `VM/recortes`.

## 1 · Resumo

| Pedido | Resultado |
|---|---|
| Dock sem o fio de luz, borda de 30% e 18% | **Feito** nos dois temas; o alto se integra aos lados |
| Grafite 2,15 sem reflexo, branco em 1,85 | **Feito**; segue a cor exibida, não o tema |
| Cápsula com borda #061527 | **Comparada. Recomendo manter como estudo** |
| Volta do `plasmarc` | **Feito**; 8 casos conferidos |
| Contatos | Fora da r13, como pedido |

## 2 · Dock

Material, luz vertical, sombra, raio, máscara e níveis são os do acabamento 2. Só mudou o contorno. O modo sólido não foi alterado e o nível salvo voltou ao religar.

**Contraste da borda superior com o próprio vidro (mediana)**

| Cena | r12 (acabamento 2) | r13 | Sua estimativa |
|---|---|---|---|
| Escuro, Mantiqueira | 4,34 | **1,73** | 1,71 |
| Claro, Mantiqueira | 1,72 | **1,22** | 1,22 |
| Escuro, listras | 2,95 | 1,50 | – |
| Claro, listras | 1,30 | 1,09 | – |

Para referência, a Central escura mede 1,89 na mesma cena. Nos cantos ampliados (recorte 2), os degraus claros da r12 não aparecem mais, e não foi preciso mexer no raio nem no desfoque.

**Largura.** De 512 para 584 px e de volta, com troca de tema no meio: desfoque mantido. O maior salto de brilho entre pixels vizinhos no vidro foi 1,2, contra 221 no papel.

## 3 · Bandeja

- **Desenhos.** Os 17 vetores do pacote foram usados sem alteração de traçado. O volume médio usa o mesmo desenho de uma onda.
- **Peso.** Medi cerca de 1,95 px no traço do monitor. A haste do "1" da hora tinha a mesma medida no PC, na r12.
- **Cor.** Testada com tema e papel opostos: céu claro no tema escuro usa o grafite novo, e fundo escuro no tema claro usa o branco 1,85.
- **Leitura a 18 px.** Prancheta, nuvem, sino e volume ficaram abertos. No mudo, o X ficou mais cheio com 2,15, mas ainda se lê como X.
- **Só em amostra.** Bluetooth, sino com aviso e cinco dos estados do OneDrive (recorte 9). Na VM a nuvem ficou no estado desconhecido, sem conta.
- **Nativos.** Os ícones sem correspondência, como contatos e Não Perturbe, ficam mais finos ao lado do grafite novo.

**O clima tem o mesmo defeito do reflexo.** A nuvem do clima e o traço separador usam o mesmo reflexo previsto a 39%, que na tela sai quase branco. Isso já aparece nos prints do PC. Como a direção pede para manter os dois, **não mudei o padrão**. O recorte 6 compara a nuvem com e sem o reflexo, e há um comando para alternar.

## 4 · Cápsula

| Papel | Limpa, contra o vidro | Com borda, contra o vidro |
|---|---|---|
| Habitual | **7,4** | borda 1,2 · azul 7,4 |
| Branco, tema escuro | **2,4** | borda **3,75** · azul 2,4 |

- **No branco**, a borda cumpre a meta de 3∶1 e separa bem a forma.
- **No papel habitual**, a borda some no vidro escuro. A cápsula parece menor, com 15 × 7 px de azul em vez de 17 × 9, e perde presença justamente na cena aprovada.
- **Detalhe.** Com a borda, um pixel do traço nativo aparece no canto inferior direito. Na versão limpa ele tem a mesma cor e não se nota.
- **Tarefa de uma janela.** O traço azul dela tem o mesmo 2,4 no branco, então a borda na cápsula resolveria só parte do caso.

**Recomendação:** manter a cápsula limpa, aprovada no PC, e guardar a borda como estudo. Ela está pronta na prova, por comando.

## 5 · Volta do `plasmarc`

A prova agora anota se a chave existia e qual era o valor. Só remove o que ela mesma escreveu e não substitui o arquivo.

| Antes da prova | Durante | Depois |
|---|---|---|
| Ausente, no claro (o caso do PC) | – | ausente, arquivo idêntico |
| Ausente, no escuro | – | ausente, arquivo idêntico |
| Ausente | tema trocado | ausente, arquivo idêntico |
| `breeze-light` | – | `breeze-light`, arquivo idêntico |
| `breeze-light` | tema trocado | `breeze-light`, arquivo idêntico |
| `default`, no claro | – | `default`, arquivo idêntico |
| `default`, no claro | tema trocado para escuro | `breeze-dark` |
| Ausente | usuário escolhe outro estilo | a escolha dele fica |

O penúltimo caso é a única exceção. Devolver `default` com o tema já escuro deixaria a base com painéis claros, então a chave continua presente com o padrão do tema em uso.

Na volta completa, o arranjo da base ficou idêntico, sem restos da prova, e a troca de tema continuou funcionando.

## 6 · Observações

- O primeiro ensaio reprovou um caso do `plasmarc` por erro do meu teste, que usava um tema inexistente na VM. Repeti os oito casos corrigidos e todos passaram. As cenas visuais são do primeiro ensaio, com a mesma versão da prova.
- Não repeti teclado, conta real nem jogos, como combinado. Também não testei escala fracionada nem a troca automática de tema.

## 7 · Decisões para a direção de design

1. **Clima e separador:** retirar o reflexo do grafite também neles? Recomendo que sim, porque é o mesmo defeito.
2. **Cápsula:** confirma a versão limpa como definitiva da 0.6?
3. **Próximo passo:** recomendo uma conferência final de uns 5 minutos no PC, só com a borda da Dock e a bandeja nos dois temas. Se o Fernando aprovar, a 0.6 pode ser consolidada.

## 8 · Recortes

1 Dock por tema · 2 cantos 5× · 3 fundo contrastante, sólido e largura · 4 topo a 100% · 5 bandeja 3× · 6 clima com e sem reflexo · 7 e 8 cápsula · 9 amostra dos vetores

O recorte 9 é uma amostra renderizada. Todos os outros são capturas da VM.
