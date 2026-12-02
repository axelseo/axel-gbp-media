# Troubleshooting

Comece sempre lendo o log real. Nao adivinhe:

```bash
gh run list --repo axelseo/axel-gbp-media --limit 10
gh run view <id> --repo axelseo/axel-gbp-media --log-failed
```

E rode o diagnostico:
```bash
python3 scripts/checkup.py <slug> <YYYY-MM>
```

---

## `unauthorized_client` (HTTP 401)

**Causa:** o refresh token foi emitido por um OAuth client diferente do que esta
em `GBP_CLIENT_ID`. Sao dois clients vivos no mesmo projeto.

**Conserto:** alinhar os dois. O padrao e o `41vlcbi2`:
```bash
gh secret set GBP_CLIENT_ID --repo axelseo/axel-gbp-media \
  --body "997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com"
gh secret set GBP_CLIENT_SECRET --repo axelseo/axel-gbp-media --body "<ver 06>"
```
Depois confira que o `client_secret_*.json` do cliente e o `41vlcbi2` e refaca o
login se tiver sido emitido pelo outro.

Aconteceu em 10/08/2026, na estreia da Adriana.

---

## `invalid_grant`

**Causa:** token expirado ou revogado.

Se o app estiver **In production**, token nao expira por tempo. Entao suspeite de:
senha do Gmail trocada, acesso removido da ficha, ou o app foi devolvido para
Testing.

Confira o status: Console -> projeto **997590535932** -> Google Auth Platform ->
Audience -> Publishing status. Tem que estar **In production**.

**Conserto:** refazer o login (`02-cliente-novo.md`, passo 2) e regravar o secret.

---

## `invalid_client`

O `GBP_CLIENT_SECRET` esta errado, ou o client foi deletado no Console.

Diferenca util: `invalid_client` = credencial do app errada. `invalid_grant` =
credencial certa, token ruim.

---

## HTTP 403 ao postar

Token valido, mas sem permissao naquela ficha. Ou o `account_id`/`location_id`
esta errado.

```bash
curl -s -H "Authorization: Bearer $AT" \
  "https://mybusinessbusinessinformation.googleapis.com/v1/accounts/<ID>/locations?readMask=name,title"
```
Se a loja nao aparece, a conta que autenticou nao gerencia essa ficha. Autentique
com o Gmail certo.

---

## Post saiu sem imagem

**Sintoma:** post na ficha, sem foto. Ou `Fetching image failed` no log.

**Causa quase sempre:** a URL da imagem nao responde 200. O script **nao** faz
URL-encode, entao espaco ou acento no nome quebra.

```bash
curl -s -o /dev/null -w "%{http_code}\n" \
  "https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/<slug>/<mes>/CARD01.png"
```

- **404** — nome errado no `schedule.json`, arquivo nao subiu, ou espaco no nome
- **200 mas post sem foto** — pode ser so processamento. Reconsulte em 5 min

Renomear para `CARD01.png` resolve a maioria.

---

## `schedule.json nao encontrado` / run verde sem postar

Nao existe conteudo do mes. Nao e erro tecnico — desde 10/08/2026 sai `::warning::`
e exit 0, sem e-mail. Suba o conteudo (`03-ciclo-mensal.md`).

---

## Nenhum post agendado para hoje

Normal quando o mes acabou. Se **nao** deveria estar acabado, procure data faltando
ou duplicada no `schedule.json`. Data duplicada faz o segundo post nunca sair.

---

## O cron nao disparou

1. Workflow desativado? `gh workflow list --repo ... --all`
2. Atraso do GitHub — o cron e melhor esforco, 5-20 min de atraso e comum
3. Repositorio sem commit ha 60 dias: o GitHub **suspende** schedules automaticamente.
   Um commit qualquer reativa
4. Confira o UTC: `0 13 * * *` = 9h EDT no verao, **8h EST no inverno**

---

## Post publicado errado — como apagar

Nao ha delete pela automacao. O Daniel apaga na ficha: Google Business Profile ->
Novidades -> o post -> Excluir. Ou pela API:
```bash
curl -X DELETE -H "Authorization: Bearer $AT" \
  "https://mybusiness.googleapis.com/v4/<account>/<location>/localPosts/<id>"
```

---

## E-mail de falha mas o post saiu

Provavelmente houve duas execucoes: uma falhou, a seguinte funcionou. Confira a
ordem por horario:
```bash
gh run list --repo axelseo/axel-gbp-media --workflow "post-<slug>-daily.yml" \
  --limit 5 --json databaseId,conclusion,createdAt
```
Aconteceu em 10/08/2026: 02:15 falhou, 02:16 passou, o e-mail era da primeira.

---

## Diagnostico por sintoma

| Sintoma | Olhe primeiro |
|---|---|
| Todos os clientes falhando | `GBP_CLIENT_ID` / `GBP_CLIENT_SECRET`, ou status do app |
| Um cliente so falhando | `GBP_REFRESH_TOKEN_<SLUG>` daquele cliente |
| Falha desde o dia 1 do mes | Conteudo do mes nao subiu |
| Post sem imagem | Nome do arquivo, HTTP 200 no raw |
| Botao errado ou sem link | `cta` ausente -> caiu em `CALL` |
| Parou depois de exatamente 7 dias | App voltou para Testing |
