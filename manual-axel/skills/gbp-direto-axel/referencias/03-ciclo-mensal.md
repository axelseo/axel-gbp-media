# Ciclo mensal — o mes que vem

Rodar entre o **dia 25 e o dia 30** do mes anterior. Se virar o mes sem conteudo,
o robo fica verde com aviso e nao posta nada, em silencio.

## Antes: pergunte

1. **Quais clientes** entram neste mes? (a lista muda todo mes)
2. Para cada um: **o CTA muda?** Promocao, link sazonal, campanha nova?
   Nunca reaproveite o CTA do mes passado sem perguntar.
3. Os cards ja estao prontos? Onde?

## De onde vem o conteudo

```
~/Library/CloudStorage/GoogleDrive-info@axelseo.com/Outros computadores/
  Rachel Mac/CLIENTES/<Cliente>/Postagens <Cliente> <Mes>/
    ├── <loja>/cards/Card 01.png ... Card 31.png
    ├── <loja>/cards.json          <- n, description, keyword, pillar
    └── <loja>/descricoes.txt      <- os mesmos textos, formato #N
```

O `cards.json` e a fonte preferida: tem numero e descricao no mesmo registro.
O campo `file` dentro dele costuma **nao** bater com o nome real do arquivo —
case a imagem pelo indice `n`, nao pelo `file`.

Se nao existir, use `gbp-social-content` para gerar os textos.

## Passo 1 — Conferir o material

```bash
python3 scripts/gerar_schedule.py --conferir \
  --origem "<pasta da loja>" --cards "<pasta dos cards>"
```

Confere: quantos cards, quantas descricoes, se batem, se algum texto passa de
1500 caracteres, se algum arquivo tem espaco no nome.

**Faltando card?** Pergunte ao Daniel antes de improvisar. As opcoes sao: esperar,
publicar so os dias que tem, ou reaproveitar card de outra loja — e reaproveitar
so vale se o card **nao** tiver o nome da cidade impresso. Confira olhando a
imagem e comparando o md5 entre as lojas.

## Passo 2 — Perguntar o CTA

Ver `04-cta-botoes.md`. Nao pule, nao herde do mes anterior sem confirmar.

## Passo 3 — Gerar

```bash
python3 scripts/gerar_schedule.py \
  --slug adriana-salem --mes 2026-09 \
  --origem "<pasta da loja>" --cards "<pasta dos cards>" \
  --account "accounts/106..." --location "locations/270..." \
  --cta-tipo BOOK --cta-url "https://...?utm_source=gbp&utm_medium=post&utm_campaign=adriana-salem-nh-2026-09" \
  --destino <clone do repo>/adriana-salem/2026-09
```

O script renomeia para `CARD01.png`, monta o `schedule.json`, poe
`utm_content=card-N` em cada post e valida tudo antes de escrever.

## Passo 4 — Subir

```bash
cd <clone> && git add -A && git commit -m "..." && git push
```

Depois confirme que o Google vai conseguir baixar as imagens:
```bash
curl -s -o /dev/null -w "%{http_code}\n" \
  "https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/<slug>/<mes>/CARD01.png"
```
Tem que ser **200**.

## Passo 5 — Checkup

```bash
python3 scripts/checkup.py <slug> <YYYY-MM>
```
Zero falhas antes de considerar o mes pronto.

## Passo 6 — Confirmar que o robo esta ligado

```bash
gh workflow list --repo axelseo/axel-gbp-media --all
```
Cliente do mes tem que estar `active`. Quem nao tem conteudo, `disabled_manually`.

## Alinhamento das datas

Card N no dia N. Simples, e o dia do mes vira conferencia visual.

Se o mes ja comecou quando o conteudo ficou pronto, **pergunte** — nao decida:

| Opcao | Efeito |
|---|---|
| Comecar de hoje, card = dia | Mantem o alinhamento, perde os cards dos dias que passaram |
| Comecar de hoje com o card 1 | Usa tudo, mas vaza para o mes seguinte e colide com o proximo conteudo |
| Postar os atrasados de uma vez | Rajada de posts no mesmo dia. Fica artificial na ficha |

## Fim do mes

Nada a fazer. Acabaram os posts, o run fica verde dizendo que nao havia post para
o dia. O conteudo antigo fica no repositorio como historico.

## Checklist

- [ ] lista de clientes do mes confirmada com o Daniel
- [ ] **CTA perguntado por cliente/loja** (mudou? promocao?)
- [ ] cards e descricoes conferidos, quantidades batendo
- [ ] nomes sem espaco/acento
- [ ] schedule gerado e validado
- [ ] push feito, imagens respondendo 200
- [ ] checkup 0 falhas
- [ ] workflow `active`

## Reaproveitar conteudo de um ciclo antigo

Quando o mes reusa descricoes/imagens de um ciclo anterior em ordem embaralhada:

- **O titulo costuma estar gravado dentro do PNG.** Descricao e imagem andam
  juntas no embaralhamento, nunca separadas.
- **Cheque as ancoras do titulo**: "Saturday", "Friday", "Sunday", "close the
  month", feriado. Elas obrigam o card a cair no dia certo da semana.
- **Descarte o que esta preso a data do mes original** (feriado, data
  comemorativa) em vez de reescrever.
- **Liste os posts reprovados da ficha antes de reaproveitar:**
  `GET /v4/{account}/{location}/localPosts?pageSize=100`, filtre `state == REJECTED`.
  Card reprovado uma vez reprova de novo. O Drive nao registra reprovacao, so a API.
  Caso real: "A Date That Slows You Down" do Best Beyond, rejeitado em 17/07 e
  de novo em 05/09 ao ser reaproveitado.
- **Guarde cards de reserva.** Servem para tapar buraco quando um card e
  rejeitado ou quando o mes comeca atrasado.
