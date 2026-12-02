# Como funciona, e por que funciona assim

## A ideia em uma frase

O GitHub tem um relogio. Todo dia ele acorda, le um arquivo que diz "hoje e dia 12,
o post do dia 12 e esse texto com essa imagem e esse botao", e manda isso para a API
do Google. O Mac nao participa.

## O caminho completo de um post

```
1. GitHub Actions acorda as 13h UTC
       |
2. Faz checkout do repo axelseo/axel-gbp-media
       |
3. Roda: python post_gbp_action.py
   com GBP_CLIENTE=adriana-salem no ambiente
       |
4. O script monta o caminho: adriana-salem/2026-08/schedule.json
   (cliente / ano-mes / arquivo)
       |
5. Procura dentro dele o post com "date" igual a hoje
   nao achou -> sai em silencio, run verde
       |
6. Troca o refresh token por um access token
   POST oauth2.googleapis.com/token
       |
7. Monta a URL publica da imagem:
   raw.githubusercontent.com/axelseo/axel-gbp-media/main/
     adriana-salem/2026-08/CARD12.png
       |
8. POST mybusiness.googleapis.com/v4/{account}/{location}/localPosts
   com summary + media.sourceUrl + callToAction
       |
9. O Google baixa a imagem daquela URL e publica na ficha
```

## Por que o repositorio e publico

O passo 9 e a razao. O Google precisa baixar a imagem sozinho, sem autenticacao.
Se o repo fosse privado, `raw.githubusercontent.com` devolveria 404 para o Google
e o post sairia sem imagem — a API aceita o post e descarta a midia em silencio.

Consequencia: **nunca comitar segredo nesse repositorio.** Credencial vai em
GitHub Secrets, nunca em arquivo.

## Anatomia do schedule.json

```json
{
  "nome": "Adriana's Permanent Makeup - Salem NH",
  "account_id": "accounts/106913209167624384186",
  "location_id": "locations/2706262564975577739",
  "language": "en-US",
  "github_username": "axelseo",
  "repo": "axel-gbp-media",
  "data_inicio": "2026-08-01",
  "data_fim": "2026-08-31",
  "total_posts": 31,
  "cta": { "actionType": "BOOK", "url": "https://...?utm_..." },
  "posts": [
    {
      "date": "2026-08-01",
      "card": 1,
      "filename": "CARD01.png",
      "description": "Texto do post...",
      "cta": { "actionType": "BOOK", "url": "https://...&utm_content=card-1" }
    }
  ]
}
```

| Campo | Regra |
|---|---|
| `date` | `YYYY-MM-DD`. E a chave de busca. Data duplicada = o segundo post nunca sai |
| `filename` | Sem espaco, sem acento. Tem que existir na mesma pasta |
| `description` | Ate ~1500 caracteres. Emoji funciona |
| `cta` no topo | Padrao para todos os posts |
| `cta` no post | Sobrescreve o padrao. Use para `utm_content` por card |
| `location_id` | Uma loja |
| `location_ids` | Lista, varias lojas com **o mesmo** post |

Se nao houver `cta` em lugar nenhum, o script usa `{"actionType": "CALL"}`, que
mostra o botao "Ligar" e **ignora qualquer URL**.

## Uma loja ou varias

**Mesmo conteudo nas duas lojas** -> um slug so, com `location_ids`:
```json
"location_ids": ["locations/111...", "locations/222..."]
```

**Conteudo diferente por loja** (cada texto citando sua propria cidade) -> dois
slugs, duas pastas, dois `schedule.json`, e a matriz do workflow com os dois:
```yaml
strategy:
  fail-fast: false          # uma loja falhar nao derruba a outra
  matrix:
    cliente: [cliente-loja1, cliente-loja2]
```
As imagens podem ser as mesmas nas duas pastas. Git deduplica: 31 PNGs repetidos
em duas pastas ocupam o espaco de 31, nao de 62.

## OAuth: por que teve tanto problema

O app OAuth vive no projeto **997590535932** (`axel-seo-gbp-agency`). Enquanto o
status de publicacao era **Testing**, o Google expirava todo refresh token em
**7 dias** — a automacao morria toda semana. Desde 10/08/2026 o status e
**In production** e o prazo acabou.

Dentro do mesmo projeto existem **dois** OAuth clients:

| Client | Uso |
|---|---|
| `997590535932-41vlcbi2...` | **o correto** — e o que esta nos secrets do GitHub |
| `997590535932-qelbliv...` | antigo, ainda vivo, causa `unauthorized_client` |

O refresh token so funciona com o client que o emitiu. Token emitido pelo
`qelbliv` + `GBP_CLIENT_ID` do GitHub (que e o `41vlcbi`) = erro 401
`unauthorized_client`. Foi exatamente o que aconteceu em 10/08/2026.

## Estado dos runs

| Cor | Significado |
|---|---|
| Verde | Postou, ou nao havia post agendado para o dia (normal em mes que acabou) |
| Verde com aviso | Nao existe `schedule.json` do mes. Nao postou nada. **Nao manda e-mail** |
| Vermelho | Erro real: token, permissao, imagem. Manda e-mail |

O "verde com aviso" foi uma decisao: antes o mes sem conteudo dava vermelho e
disparava e-mail todo dia, o que fez o Daniel parar de olhar os e-mails. O preco
e que a falta de conteudo virou silenciosa — por isso o `03-ciclo-mensal.md`
manda checar o mes seguinte antes do dia 1.

## Verificacao dupla da imagem

A API do GBP as vezes aceita o post e descarta a imagem. Por isso, depois de
postar, o script consulta o post criado e confere se tem `media`. Se o estado
ainda for `PROCESSING`, a checagem e inconclusiva — nao e falha. Reconsulte
alguns minutos depois:

```bash
curl -s -H "Authorization: Bearer $AT" \
  "https://mybusiness.googleapis.com/v4/{account}/{location}/localPosts/{id}" \
  | python3 -m json.tool
```

`state: LIVE` + `media` preenchido = post bom.
