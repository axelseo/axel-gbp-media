# CTA — o botao do post

**Pergunte sempre. Nunca assuma. Nunca herde do mes anterior sem confirmar.**

Sem `cta` definido o script usa `{"actionType": "CALL"}`, que mostra "Ligar" e
**descarta qualquer URL**. O post sai, parece certo na ficha, e nao leva ninguem
para o site. E a falha mais silenciosa do sistema.

## As perguntas

**1. Qual acao?**

| actionType | Botao | Usa URL? | Quando |
|---|---|---|---|
| `BOOK` | Reservar / Book | sim | agendamento: spa, clinica, salao, dentista |
| `LEARN_MORE` | Saiba mais | sim | conteudo, servico, pagina institucional |
| `ORDER` | Fazer pedido | sim | delivery, pedido online |
| `SHOP` | Comprar | sim | loja, catalogo, e-commerce |
| `SIGN_UP` | Inscrever-se | sim | lista, evento, newsletter |
| `CALL` | Ligar | **nao** | so telefone. Usa o numero da ficha |

**2. Qual URL?** Com UTM. Se o cliente usa plataforma de agendamento (Fresha,
Booksy, Square), o link e o da plataforma, nao o do site.

**3. Uma loja ou varias?** Se o link tem a cidade/unidade embutida, **cada loja
tem o seu**. Um link de Salem em post de Wilmington manda o cliente para a loja
errada.

**4. Muda ao longo do mes?** Promocao, campanha sazonal. Se sim, quais dias.

## Padrao de UTM

```
?utm_source=gbp
&utm_medium=post
&utm_campaign=<slug>-<ano>-<mes>
&utm_content=card-<N>
```

Exemplo real em producao:
```
https://www.fresha.com/pt/a/adrianas-permanent-makeup-salem-nh-.../all-offer
  ?menu=true&share=true&entryPoint=venue_choose_location&pId=727586
  &utm_source=gbp&utm_medium=post
  &utm_campaign=adriana-salem-nh-2026-08
  &utm_content=card-10
```

`utm_content=card-N` por post permite ver **qual card converteu**. O
`gerar_schedule.py` gera isso automaticamente.

Evite data fixa no `utm_campaign` (`post_published_14_08_2026`): ela vai igual em
todos os 31 posts e mente sobre a data de cada um. Use `<slug>-<ano>-<mes>`.

## Como fica no JSON

Padrao do mes, no topo:
```json
"cta": { "actionType": "BOOK", "url": "https://...&utm_campaign=cliente-2026-09" }
```

Por post, sobrescreve:
```json
{ "date": "2026-09-01", "card": 1, "filename": "CARD01.png",
  "description": "...",
  "cta": { "actionType": "BOOK", "url": "https://...&utm_content=card-1" } }
```

`CALL` nao leva `url`:
```json
"cta": { "actionType": "CALL" }
```

## Antes de fechar

```bash
curl -s -o /dev/null -w "%{http_code}\n" -A "Mozilla/5.0" "<a url completa>"
```

200 = ok. 404/500 = link errado, **pare e pergunte**. 301/302 pode ser normal
(encurtador, redirect da plataforma), mas confira para onde vai.

Isso testa se o servidor responde. **Nao** testa se a pagina e a certa nem se o
fluxo de agendamento funciona — peca ao Daniel para clicar no botao do primeiro
post publicado e confirmar.
