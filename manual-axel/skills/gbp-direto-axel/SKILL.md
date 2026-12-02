---
name: gbp-direto-axel
description: Automacao de postagem diaria no Google Business Profile via API, para os clientes da Axel SEO. Use SEMPRE que mencionar postar no GBP, posts Google, ficha do Google, cards do mes, calendario de postagens, agendar posts GBP, botao de agendamento, call to action do post, schedule.json, refresh token GBP, secrets do GitHub, GitHub Actions GBP, cliente novo no GBP, virada de mes, post nao saiu, run vermelho. Cobre o ciclo inteiro: cadastrar cliente novo, autenticar OAuth, montar o calendario mensal, subir cards, ativar o robo diario e diagnosticar falhas. Funciona como template para qualquer cliente da agencia.
---

# GBP Direto — Axel SEO

Posta um card por dia na ficha do Google de cada cliente, sozinho, sem o Mac ligado.
GitHub Actions roda um script Python todo dia; o script le o calendario do mes e
publica o post do dia via API do Google Business Profile.

**Fale sempre em portugues com o Daniel.**

## Antes de qualquer coisa

Rode o diagnostico. Ele responde em 20 segundos onde o sistema esta:

```bash
python3 scripts/checkup.py <cliente-slug> <YYYY-MM>
```

Se o slug for desconhecido, liste o que existe:
`gh api "repos/axelseo/axel-gbp-media/git/trees/main?recursive=1" --jq '.tree[].path' | cut -d/ -f1 | sort -u`

## Escolha a rota

| O Daniel quer | Va para |
|---|---|
| Cliente novo entrando na automacao | `referencias/02-cliente-novo.md` |
| Conteudo do mes de um cliente que ja roda | `referencias/03-ciclo-mensal.md` |
| "O post nao saiu", run vermelho, e-mail de falha | `referencias/05-troubleshooting.md` |
| Entender/explicar como a engrenagem funciona | `referencias/01-como-funciona.md` |
| Decidir o botao do post | `referencias/04-cta-botoes.md` |
| Onde ficam senhas, contas, acessos | `referencias/06-credenciais.md` |

## Regras que nao se quebram

**1. Sempre pergunte o CTA antes de montar o calendario.**
Nunca assuma o botao. Pergunte qual acao (`BOOK`, `LEARN_MORE`, `CALL`, `ORDER`,
`SHOP`, `SIGN_UP`) e qual URL com UTM. Se o cliente tem mais de uma loja, o link
costuma ser diferente por loja — pergunte um por loja. Sem CTA definido o script
cai em `CALL`, que ignora URL e desperdica o post. Detalhes em
`referencias/04-cta-botoes.md`.

**2. Nomes de arquivo sem espaco e sem acento.**
O script monta a URL da imagem por concatenacao simples, sem URL-encode. Um espaco
no nome faz o post sair sem imagem. Padrao: `CARD01.png` ... `CARD31.png`.

**3. Um slug por conteudo, nao por cliente.**
Se duas lojas do mesmo cliente recebem textos diferentes (cada uma citando sua
cidade), sao dois slugs: `cliente-loja1` e `cliente-loja2`, cada um com sua pasta
e seu `schedule.json`. Use `location_ids` (lista) so quando as duas lojas recebem
exatamente o mesmo post.

**4. Todo cliente autentica pelo client OAuth `41vlcbi2...`.**
Existe um client antigo (`qelbliv...`) ainda vivo no mesmo projeto. Token emitido
por ele + `GBP_CLIENT_ID` do GitHub = `unauthorized_client`. Sempre confira qual
`client_secret_*.json` o `autenticar.py` esta lendo.

**5. Nunca postar sem validacao do Daniel na estreia de um cliente.**
Post no GBP e publico e ele apaga na mao. No primeiro cliente/mes: publique UM
post, mostre o link, espere o "validado", so entao ative o cron.

**6. Conteudo do mes seguinte tem que subir antes do dia 1.**
Sem `schedule.json` do mes o run fica verde com aviso e nao posta nada — nao
falha, mas tambem nao avisa por e-mail. E silencioso. Ver `03-ciclo-mensal.md`.

## Mapa rapido do sistema

```
Repo publico: github.com/axelseo/axel-gbp-media

axel-gbp-media/
├── post_gbp_action.py                  motor (nao precisa editar)
├── .github/workflows/post-<cliente>-daily.yml
└── <cliente-slug>/<YYYY-MM>/
    ├── schedule.json                   calendario + textos + CTA
    └── CARD01.png ... CARD31.png       imagens

Secrets no GitHub:
  GBP_CLIENT_ID        compartilhado (client 41vlcbi2...)
  GBP_CLIENT_SECRET    compartilhado
  GBP_REFRESH_TOKEN_<SLUG>   um por cliente

Cron: '0 13 * * *' = 13h UTC
  verao  (EDT, UTC-4) -> 9h da manha
  inverno(EST, UTC-5) -> 8h da manha
  O GitHub atrasa o cron em horario de pico. 9h-9h20 e normal.
```

## Ferramentas ja disponiveis

O `gh` esta autenticado como `axelseo` com escopo `repo` + `workflow`. Nao crie PAT
novo, nao peca token ao Daniel — use `gh` direto:

```bash
gh secret set NOME --repo axelseo/axel-gbp-media --body "valor"
gh workflow enable|disable "post-<cliente>-daily.yml" --repo axelseo/axel-gbp-media
gh workflow run "post-<cliente>-daily.yml" --repo axelseo/axel-gbp-media -f date_override=YYYY-MM-DD
gh run list|view|watch --repo axelseo/axel-gbp-media
```

Para subir arquivos, clone o repo e faca push — e mais rapido que a API para muitos
arquivos. Imagens identicas em pastas diferentes nao pesam: o git deduplica blobs.

## Onde ficam as coisas no Mac

```
Scripts de autenticacao por cliente:
  ~/Documents/AXEL identidade visual/JSON API GMB/gbp-auth/<slug>/

Cards e textos produzidos (Google Drive sincronizado):
  ~/Library/CloudStorage/GoogleDrive-info@axelseo.com/Outros computadores/
    Rachel Mac/CLIENTES/<Cliente>/
```

## Skills vizinhas

- `gbp-social-content` — gera os 30 textos do mes
- `gbp-card-builder-ratos` — monta as imagens dos cards

Fluxo do mes: `gbp-social-content` (textos) -> cards -> **esta skill** (publicar).
