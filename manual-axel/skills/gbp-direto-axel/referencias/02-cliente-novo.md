# Cliente novo — do zero ao robo rodando

Tempo: ~25 minutos, sendo ~3 de clique do Daniel.

Antes de comecar, **pergunte ao Daniel** e anote:

1. Nome do cliente e cidade/estado de cada loja
2. **Qual e-mail Google gerencia a ficha** (padrao da agencia: `<cliente>axel@gmail.com`)
3. **Qual botao e qual link** — ver `04-cta-botoes.md`. Um link por loja
4. As duas lojas recebem o mesmo texto ou textos diferentes?
5. Onde estao os cards e as descricoes (pasta no Drive)

Defina o **slug**: minusculo, sem acento, sem espaco. `bestbeyond`, `adriana-salem`.

**Quando criar um slug por loja:** sempre que o texto **ou o link do botao**
mudar entre as lojas. O script guarda um CTA por post, entao lojas com UTM
diferente precisam de pastas diferentes — mesmo que o texto seja identico.
So use `location_ids` (lista) quando texto E link forem iguais nas duas.

**Varias lojas com o mesmo conteudo:** nao publique o mesmo card no mesmo dia em
todas as fichas — e conteudo repetido da mesma marca na mesma regiao. Gire a
ordem: com N cards e 5 lojas, cada loja comeca num ponto diferente da lista e da
a volta (loja 1 no card 1, loja 2 no card 7, loja 3 no 13...). Mesmo esforco,
nenhuma coincidencia. Ver o exemplo da Neptune em `07-estado-atual.md`.

---

## Passo 1 — Pasta de autenticacao

```bash
BASE="$HOME/Documents/AXEL identidade visual/JSON API GMB/gbp-auth"
mkdir -p "$BASE/<slug>"
cp "$BASE/adriana/client_secret_997590535932-axel-gbp.json" "$BASE/<slug>/"
cp "$BASE/adriana/autenticar.py"            "$BASE/<slug>/"
cp "$BASE/adriana/listar_contas.py"         "$BASE/<slug>/"
cp "$BASE/adriana/extrair_refresh_token.py" "$BASE/<slug>/"
```

Edite o `autenticar.py` copiado e troque o e-mail que aparece nas mensagens.

**Confira o client antes de rodar** — este e o erro que mais custou tempo:

```bash
python3 -c "import json;d=json.load(open('$BASE/<slug>/client_secret_997590535932-axel-gbp.json'));k=list(d)[0];print(d[k]['client_id'])"
```
Tem que comecar com `997590535932-41vlcbi2`. Se vier `qelbliv`, esta errado.

## Passo 2 — Login (o Daniel participa)

Peca para ele deixar aberto **so** o Chrome logado no Gmail do cliente. Entao:

```bash
cd "$BASE/<slug>" && python3 -u autenticar.py
```

Oriente na tela:
1. Se abrir outra conta -> "Usar outra conta" -> o Gmail do cliente
2. "O Google nao verificou este app" -> **Avancado** -> **Acessar (nao seguro)**.
   Isso e normal e permanente; o escopo e sensivel e o app nao passou pela
   verificacao formal. Nao afeta o token
3. Aceitar a permissao do Business Profile

O navegador abre sozinho. Se nao abrir, o log imprime a URL — passe para ele colar.

Espere o `token.json` ser reescrito:
```bash
T="$BASE/<slug>/token.json"; N=$(date +%s)
until [ "$(stat -f %m "$T" 2>/dev/null || echo 0)" -gt "$N" ]; do sleep 3; done
```
**Use o epoch de agora como limite.** Comparar com numero chutado da falso positivo
no arquivo antigo.

## Passo 3 — Descobrir account_id e location_id

```bash
cd "$BASE/<slug>" && python3 listar_contas.py
```

Ou direto pela API, que ja confirma que o token enxerga as lojas:

```bash
RT=$(python3 -c "import pickle;print(pickle.load(open('$BASE/<slug>/token.json','rb')).refresh_token)")
AT=$(curl -s -X POST https://oauth2.googleapis.com/token \
  -d grant_type=refresh_token -d "refresh_token=$RT" \
  -d "client_id=997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com" \
  -d "client_secret=<ver 06-credenciais.md>" \
  | python3 -c 'import sys,json;print(json.load(sys.stdin)["access_token"])')

curl -s -H "Authorization: Bearer $AT" \
  "https://mybusinessaccountmanagement.googleapis.com/v1/accounts" | python3 -m json.tool

curl -s -H "Authorization: Bearer $AT" \
  "https://mybusinessbusinessinformation.googleapis.com/v1/accounts/<ID>/locations?readMask=name,title,storefrontAddress" \
  | python3 -m json.tool
```

Anote `accounts/...` e `locations/...` de cada loja.

## Passo 4 — Secret do refresh token

```bash
gh secret set GBP_REFRESH_TOKEN_<SLUG_MAIUSCULO> \
  --repo axelseo/axel-gbp-media --body "$RT"
```

Sufixo em maiusculo, sem hifen: `adriana-salem` -> `GBP_REFRESH_TOKEN_ADRIANA`.
Lojas do mesmo cliente compartilham o mesmo secret (mesma conta Google).

`GBP_CLIENT_ID` e `GBP_CLIENT_SECRET` ja existem e servem todos os clientes.

**Confira se o cliente nao tem secrets proprios de um app OAuth antigo:**
```bash
gh secret list --repo axelseo/axel-gbp-media | grep -i <slug>
```
Se aparecer `GBP_CLIENT_ID_<SLUG>` ou `GBP_CLIENT_SECRET_<SLUG>`, sao sobra de
quando aquele cliente tinha app proprio. O workflow tem que usar os secrets SEM
sufixo. Apontar para os antigos da `unauthorized_client` com o token novo.

## Passo 5 — Conteudo do mes

Ver `03-ciclo-mensal.md`. Volte aqui depois.

## Passo 6 — Workflow

Copie `templates/workflow.yml`, troque `<CLIENTE>`, `<SLUG>`, `<SECRET_SUFIXO>`.
Salve em `.github/workflows/post-<slug>-daily.yml` e faca push.

**Ja nasce desativado?** Nao — workflow novo nasce ativo. Desative ate validar:
```bash
gh workflow disable "post-<slug>-daily.yml" --repo axelseo/axel-gbp-media
```

## Passo 7 — Estreia: um post so

```bash
python3 scripts/checkup.py <slug> <YYYY-MM>     # tem que dar 0 falhas
gh workflow enable  "post-<slug>-daily.yml" --repo axelseo/axel-gbp-media
gh workflow run     "post-<slug>-daily.yml" --repo axelseo/axel-gbp-media \
    -f date_override=<data de hoje>
gh run watch <run-id> --repo axelseo/axel-gbp-media
```

Extraia o `localPosts/<id>` do log, confirme `state: LIVE` + `media` pela API,
e **mande o `searchUrl` para o Daniel validar**. Peca que ele clique no botao e
confirme que cai na pagina certa — isso so da para testar como usuario.

**Nao ative o mes inteiro antes do "validado".** Se ele nao for responder na hora,
desative o workflow para o cron nao disparar sozinho no dia seguinte.

### ARMADILHA: post duplicado no dia do teste

Se o teste usar `date_override` = **hoje** e voce reativar o workflow **no mesmo
dia antes do cron rodar**, o cron posta o mesmo card de novo. Ficam dois posts
identicos na ficha.

O cron sai atrasado — na pratica por volta das **14h20 UTC**, nao as 13h. Entao
reativar as 10h da manha ainda pega o disparo do dia.

Aconteceu em 10/08/2026 com a Adriana: teste as 06:16 UTC, cron as 14:22 UTC,
card 10 publicado duas vezes.

Como evitar, em ordem de preferencia:

1. **Teste com a data de ontem** (`date_override` = D-1). O cron de hoje posta o
   card de hoje e nao repete
2. Reative so **depois** que o cron do dia ja tiver rodado (confira em `gh run list`)
3. Reative so no dia seguinte

## Passo 8 — Soltar o mes

Depois do "validado", e respeitando a armadilha acima:
```bash
gh run list --repo axelseo/axel-gbp-media --workflow "post-<slug>-daily.yml" --limit 3
# se o cron de hoje JA rodou, pode ativar agora; se nao, espere ou aceite o duplicado
gh workflow enable "post-<slug>-daily.yml" --repo axelseo/axel-gbp-media
```

## Checklist

- [ ] slug definido, sem espaco/acento
- [ ] `client_secret` confirmado como `41vlcbi2`
- [ ] login feito com o Gmail do cliente
- [ ] token enxerga os `location_id` certos
- [ ] `GBP_REFRESH_TOKEN_<SLUG>` gravado
- [ ] cards sem espaco no nome, respondendo 200 no raw
- [ ] **CTA perguntado e gravado** (nao assumido)
- [ ] workflow criado e desativado
- [ ] checkup com 0 falhas
- [ ] 1 post publicado e validado pelo Daniel
- [ ] workflow ativado
