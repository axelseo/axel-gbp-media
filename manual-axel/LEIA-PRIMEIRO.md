# MANUAL COMPLETO: postagens no Google Business Profile dos clientes da Axel SEO

Você vai assumir a operação de postagens no Google Business Profile (GBP) dos clientes pagantes da Axel SEO: manter a fila publicando, produzir os próximos ciclos (textos e cards) e montar a automação no seu ambiente (VPS sempre ligada). Este manual é autossuficiente. Leia inteiro antes de agir.

- Fale sempre em português com o Daniel (dono da Axel SEO).
- Os textos dos posts são em inglês americano (en-US): os clientes estão nos EUA.
- Data deste manual: 02/12/2026.
- Tudo que você precisa está no repositório **https://github.com/axelseo/axel-gbp-media** (público, branch `main`). Este manual está em `manual-axel/LEIA-PRIMEIRO.md`, e os arquivos citados aqui estão em `manual-axel/` (seção 3).

**Escopo:** você assume daqui para frente. Não corrija o passado. Posts duplicados que já estão nas fichas ficam como estão. Posts que falharam entram na fila de reposição (seção 5.2) e saem em dias vagos.

---

## 1. Modelo do negócio

A Axel SEO é uma agência de SEO local. Um dos serviços pagos é a **gestão de postagens no Google Business Profile**. O cliente paga para ter a ficha sempre ativa, com posts de qualidade, sem precisar pensar nisso.

O que o serviço entrega:
1. **Frequência garantida:** no mínimo um post a cada dois dias (dia sim, dia não) em cada ficha. A ficha nunca pode ficar muda.
2. **Conteúdo com padrão de agência:** texto escrito para busca e para respostas de IA (SEO, AEO e GEO); imagem com foto real do cliente sempre que possível; identidade visual da marca; título e logo bem posicionados.
3. **Conversão medida:** cada post tem um botão (CTA) para o agendamento ou pedido do cliente, com UTM, para o Daniel medir no GA4 os cliques de cada post.
4. **Conformidade com a política do Google:** post rejeitado é post perdido.

Clientes pagantes deste serviço:

| Cliente | Fichas | Segmento | Local |
|---|---|---|---|
| Neptune Laundry | 5 lojas | Lavanderia, pickup & delivery | Greater Boston, MA |
| Adriana's Permanent Makeup | 2 lojas | Maquiagem definitiva | Salem NH e Wilmington MA |
| Best & Beyond Spa | 1 | Spa | Woburn, MA |
| WE Dental | 1 | Odontologia e estética facial | Boca Raton, FL |
| Spalenza | 1 | Spa | PAUSADO, não publicar |

Princípio do Daniel: **é preferível postar mais do que deixar de postar. O que não pode é ficar sem postar.**

---

## 2. Modelo da automação

### 2.1 Calendário
- Cada ficha tem um calendário (`schedule.json`) com um post a cada dois dias.
- Os dias sem post no calendário são **dias vagos**: servem para repor posts que falharam.
- Horário: **comercial de Nova York**, fixo, por volta de **10h30 America/New_York**, todos os dias, inclusive fim de semana.
- No máximo **um post por ficha por dia**.

### 2.2 Falha e reposição
1. Não existe post retroativo. Post que não saiu no dia dele não volta para aquela data.
2. Ele vai para a **fila de reposição** da ficha.
3. No próximo **dia vago**, publique o post mais antigo da fila de reposição.
4. Não peça autorização para repor. Informe no relatório diário.
5. Se a fila de reposição de uma ficha passar de 3 posts, avise o Daniel (é sinal de problema técnico).

### 2.3 Texto preso a data (antes de repor ou reaproveitar)
- **Atemporal** (explica serviço ou processo): publique como está.
- **Cita um dia que já passou** ("today", "this week", "tomorrow", "December starts today"): ajuste só essa frase para continuar verdadeira e grave a alteração no `schedule.json` antes de publicar.
- **Promoção ou evento encerrado** (Black Friday, cupom vencido, feriado que já passou): descarte.
- **Feriado ainda por vir** (Christmas antes de 25/12, New Year antes de 01/01): pode publicar até a data do feriado.

### 2.4 Por que a automação está saindo do GitHub Actions
Hoje a publicação roda no GitHub Actions (cron), que falha assim:
1. A fila do GitHub atrasa de 10 a 21 horas: posts caem de madrugada em Nova York.
2. O script usa a data do servidor em UTC: quando o atraso passa da meia-noite UTC, um post não sai e outro sai duas vezes.
3. Em alguns dias o GitHub não cria run nenhum (confirmado: Neptune em 28/11 e Adriana em um dos dias 28/11 ou 29/11). Um run criado antes do horário do cron daquele dia pertence ao cron do dia anterior, atrasado.
4. Run "verde" não quer dizer post publicado: o script termina com sucesso quando não acha a entrada do dia.

Auditoria completa dos runs de 18/11 a 02/12/2026 (horário, ficha, data usada, resultado): `manual-axel/auditoria/runs-2026-11-18-a-2026-12-02.txt`. Nesse período: 0 erros de API, 0 tracebacks, todas as perdas explicadas pelos itens 1 a 3.

No seu ambiente, com fuso de Nova York e horário fixo, esses problemas acabam.

---

## 3. Onde está cada coisa

### 3.1 Repositório `axelseo/axel-gbp-media`

```
axel-gbp-media/
├── post_gbp_action.py          MOTOR: lê o calendário e publica o post do dia (não reescreva)
├── verificar_posts.py          lê os últimos posts de uma ficha (LIVE / REJECTED)
├── .github/workflows/          automação antiga no GitHub (um .yml por cliente)
├── <slug>/<YYYY-MM>/           FILA DE PUBLICAÇÃO
│   ├── schedule.json           calendário do mês: data, texto, imagem, botão
│   └── CARD01.png ...          imagens (também INV04.jpg, JAN01.jpg etc.)
└── manual-axel/                ESTE MANUAL E TUDO QUE ENSINA A PRODUZIR
    ├── LEIA-PRIMEIRO.md        este arquivo
    ├── skills/                 as skills (instruções detalhadas) que a Axel usa
    │   ├── gbp-direto-axel/        automação: como funciona, cliente novo, ciclo mensal, CTA, erros
    │   │   ├── SKILL.md
    │   │   ├── referencias/01-como-funciona.md ... 05-troubleshooting.md
    │   │   ├── scripts/gerar_schedule.py   monta o schedule.json a partir dos cards e textos
    │   │   ├── scripts/checkup.py          confere um mês de um cliente
    │   │   ├── scripts/autenticar.py, listar_contas.py   login OAuth (só com o Daniel)
    │   │   └── templates/schedule.exemplo.json, workflow.yml
    │   ├── gbp-social-content/SKILL.md     COMO ESCREVER os textos (10 técnicas AEO, layouts L1/L2/L3, prompts de imagem)
    │   ├── gbp-card-builder-ratos/         COMO MONTAR o card (texto aplicado por código sobre a foto)
    │   │   ├── SKILL.md, brand-template.json
    │   │   └── scripts/compose.py (montador genérico), batch.py, mosaic.py (folha de contato), gen.py
    │   └── gpt-image2-ratos/               geração de imagem com gpt-image-2 (SKILL.md, scripts/gen.py)
    ├── ferramentas/neptune/    montadores REAIS dos cards da Neptune (use como modelo para todos)
    │   ├── ciclo-inv-nov-dez-2026/   build_lote.py, cards_cfg.json, fontes Barlow, logo-site.png/svg, prompts/
    │   └── ciclo-jan-dez2026-jan2027/ build_jan.py, cards_jan.json, prompts/
    └── exemplos/               ciclos reais aprovados pelo Daniel (texto, mapa, prompts)
        ├── neptune/      neptune-posts-nov-dez-2026.md, neptune-posts-dez-jan-2027.md, cards-inv.json, cards-jan.json
        ├── wedental/     we-dental-posts-agosto-2026.md, we-dental-image-prompts-agosto-2026.md, cards.json, brand.json, pauta-dezembro-2026.md
        ├── bestbeyond/   mapa-cards.txt (30 cards: data, pilar, título, origem da imagem), descricoes.txt
        └── adriana/      MAPA-EMBARALHAMENTO-nov-dez-2026.md, descrições das duas lojas
```

As imagens publicadas ficam acessíveis em `https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/<slug>/<YYYY-MM>/<arquivo>`. O Google baixa por essa URL. Por isso o repo é público e **nunca** pode receber senha ou token.

### 3.2 Google Drive da Axel (material bruto, fotos, entregas)
Raiz: Google Drive da conta da agência (`info@axelseo.com`). Se você tiver acesso ao Drive (conector ou rclone), os caminhos são:

| Cliente | Onde ficam as postagens | Fotos reais e marca |
|---|---|---|
| Neptune | `Meu Drive/CLIENTES Nov2026/Neptune Laundry/03 REDES SOCIAIS NEPTUNE/` → `Neptune postagens novembro a dezembro 2026/` e `Neptune postagens dezembro 2026 a janeiro 2027/` (cada uma com `cards/`, `cards.json`, `descricoes.txt`, plano `.md`, `prompts/`, `assets/`, `amostras/`) | Mesma pasta do cliente: `10 MARCA E MIDIA`, `Neptune Mídias`, `logo.png`; leia `_ONDE_ESTA_CADA_COISA.md` na raiz do cliente |
| Adriana | `Meu Drive/CLIENTES Nov2026/Adriana PMU/Postagens Adriana NOV-DEZ 2026/` (mapa, descrições, `UPLOAD GitHub adriana-salem/` e `adriana-wilmington/`) | `Meu Drive/CLIENTES Nov2026/Adriana PMU/FOTOS NOVAS MAIO 2026/FOTOS/FOTOS P POSTS` |
| Best & Beyond | `Outros computadores/Rachel Mac/CLIENTES/best beyond spa/Best Beyond Spa postagens NOVEMBRO 2026/` (`cards para validar/`, `imagens para validar/`, `descricoes.txt`, `mapa-cards.txt`) e `Meu Drive/CLIENTES Nov2026/Best Beyond Spa/03 Postagens GBP/` | Manual de marca em PDF: `.../best beyond spa/2- Manual`. Fotos reais: biblioteca de mídia do site (seção 8.3) |
| WE Dental | `Meu Drive/CLIENTES Nov2026/We Dental/04 POSTAGENS GBP/` (uma pasta por mês: `2026-07 Julho` ... `2026-09 Setembro`; `Pauta dezembro 2026.md`) | `Outros computadores/Rachel Mac/CLIENTES/we dental/Identidade Visual We Dental/` (fontes Barlow) |
| Spalenza | `Meu Drive/CLIENTES Nov2026/Spalenza/` | `Spalenza/brand-kit.json` |

**Como o Daniel organiza o Drive (regra da casa):**
- O Drive da empresa tem a pasta de **clientes** (hoje `Meu Drive/CLIENTES Nov2026/`; parte do material antigo ainda está em `Outros computadores/Rachel Mac/CLIENTES/`).
- **Cada cliente tem a sua pasta.** O material de postagem fica **sempre na pasta do cliente**, nunca numa pasta geral da Axel.
- Dentro da pasta do cliente há uma subpasta de **postagens**, e dentro dela uma pasta por ciclo: `<Cliente> postagens <período inicial> a <período final>` (um ciclo cobre 1 ou 2 meses).
- Dentro da pasta do ciclo ficam as **imagens que vão ser postadas** e as **descrições de cada card**: cada imagem e sua descrição formam um conjunto que anda junto. Pode haver também arquivos de memória ou instrução criados pelo Claude que produziu o ciclo (plano `.md`, `cards.json`, mapa, prompts): **leia-os antes de agir**.
- O fluxo do Daniel: ele diz "a pasta do cliente é tal"; o Claude entra, analisa o que está lá e, a partir disso, monta a automação e os posts.
- Estrutura padrão de um ciclo novo: `cards/`, `cards.json` (número, data, texto, arquivo), `descricoes.txt`, o plano `.md`, `prompts/`, `assets/` (montador e config) e `amostras/` (folha de contato).

Se você **não** tiver acesso ao Drive, trabalhe só com o repositório (fila e imagens já estão nele) e peça ao Daniel as fotos quando for produzir.

---

## 4. Como o motor publica

### 4.1 `post_gbp_action.py`
Variáveis de ambiente: `GBP_CLIENTE` (slug), `GBP_REFRESH_TOKEN`, `GBP_CLIENT_ID`, `GBP_CLIENT_SECRET` e, opcional, `DATE_OVERRIDE=YYYY-MM-DD`.

1. Data = `DATE_OVERRIDE` ou a data de hoje no fuso do processo (rode com `TZ=America/New_York`).
2. Abre `<slug>/<YYYY-MM da data>/schedule.json` e procura em `posts[]` a entrada com `date` igual. Não achou: sai sem publicar.
3. Troca o refresh token por access token (`POST https://oauth2.googleapis.com/token`).
4. Confere os últimos 10 posts da ficha: se já existe um com o mesmo texto, não publica (trava anti-duplicado).
5. Publica: `POST https://mybusiness.googleapis.com/v4/{account_id}/{location_id}/localPosts` com `languageCode`, `summary` (texto), `topicType: STANDARD`, `media` (`sourceUrl` = URL raw da imagem) e `callToAction`.
6. Espera 15s e confere se o post ficou com imagem.

Para repor um post atrasado, rode com `DATE_OVERRIDE` igual à **data original** dele.

### 4.2 Formato do `schedule.json`

```json
{
  "nome": "We Dental",
  "account_id": "accounts/113986905587764446733",
  "location_id": "locations/3282000275023594819",
  "language": "en-US",
  "github_username": "axelseo",
  "repo": "axel-gbp-media",
  "data_inicio": "2026-12-01",
  "data_fim": "2026-12-30",
  "total_posts": 15,
  "cta": { "actionType": "BOOK", "url": "https://..." },
  "posts": [
    {
      "date": "2026-12-03",
      "card": 15,
      "filename": "CARD15.png",
      "description": "Texto do post em inglês...",
      "cta": { "actionType": "BOOK", "url": "https://wedentalboca.com/?utm_source=gbp&utm_medium=post&utm_campaign=wedental-2026-12&utm_content=card-15" }
    }
  ]
}
```

- `date` (`YYYY-MM-DD`) é a chave. Data repetida: o segundo nunca sai. Data inválida (ex.: `2026-11-BF`): nunca dispara.
- A entrada fica na pasta do **mês da própria data** (02/01/2027 vai em `<slug>/2027-01/`).
- `filename` sem espaço e sem acento (o motor não faz URL-encode). A imagem fica na mesma pasta.
- `cta` do post sobrescreve o do topo. Sem `cta`, o Google mostra "Ligar" e descarta a URL.
- `card` pode ser número ou texto ("INV04"): trate como string.
- `offer` (opcional) transforma em post de oferta (`title`, `start`, `end`, `coupon`, `redeem_url`, `terms`).
- O `scripts/gerar_schedule.py` da skill `gbp-direto-axel` gera esse arquivo a partir de uma pasta de cards e textos.

---

## 5. Automação no seu ambiente (passo a passo)

### 5.1 Estrutura sugerida
```
/opt/axel-gbp/
├── .env                    credenciais (chmod 600, nunca no repo)
├── axel-gbp-media/         clone do repo (git pull antes de cada execução)
├── state/
│   ├── publicados/<slug>/<YYYY-MM-DD>.json   registro de cada post (localPosts/<id>, data original, card)
│   └── reposicao.json      fila de reposição por ficha
├── logs/<YYYY-MM-DD>.log
└── run_daily.py            orquestrador (chama o post_gbp_action.py)
```

### 5.2 O orquestrador, todo dia às 10h30 America/New_York
Para cada ficha ativa: `neptune-saratoga`, `neptune-bennington`, `neptune-lynn`, `neptune-malden`, `neptune-revere`, `adriana-salem`, `adriana-wilmington`, `bestbeyond`, `wedental`.

1. `git pull` no repo.
2. `hoje` = data em America/New_York.
3. Já existe `state/publicados/<slug>/<hoje>.json`? Pula.
4. **Calendário tem entrada para hoje:** publique com o motor (sem DATE_OVERRIDE). Falhou: mande a entrada para a fila de reposição.
5. **Dia vago:** pegue o post mais antigo da fila de reposição, aplique a regra 2.3, publique com `DATE_OVERRIDE=<data original>` e retire da fila.
6. Grave `state/publicados/<slug>/<hoje>.json`.
7. **Varredura de perdidos:** toda entrada com data anterior a hoje (desde que você assumiu) sem registro em `state/publicados` e sem post de mesmo texto na ficha (`GET .../localPosts?pageSize=100`) vai para a fila de reposição.
8. Fichas em sequência, alguns segundos entre elas. Uma falha não impede as outras.

Comando do motor:
```bash
cd /opt/axel-gbp/axel-gbp-media
TZ=America/New_York GBP_CLIENTE=neptune-saratoga \
  GBP_REFRESH_TOKEN="$GBP_REFRESH_TOKEN_NEPTUNE" \
  GBP_CLIENT_ID="$GBP_CLIENT_ID" GBP_CLIENT_SECRET="$GBP_CLIENT_SECRET" \
  python3 post_gbp_action.py
# reposição: acrescente DATE_OVERRIDE=2026-11-28 (data original do post)
```

### 5.3 Verificação (obrigatória)
- Uns 5 minutos depois: `GET https://mybusiness.googleapis.com/v4/{account_id}/{location_id}/localPosts?pageSize=10`.
- O post do dia tem que estar `state: LIVE` e com `media`. `PROCESSING`: consulte de novo depois.
- `REJECTED`: avise o Daniel na hora. O Google não diz o motivo. Não republique o mesmo texto e imagem.

### 5.4 Avisos e relatório: pelo Telegram
Os avisos chegam ao Daniel pelo **Telegram**, usando a automação de avisos que já roda na Ratoeira (a mesma que entrega os outros relatórios). Não crie canal novo.
- **Na hora:** falha de publicação (com o erro), post REJECTED, token inválido, fila de reposição com mais de 3 posts numa ficha.
- **Aviso de fim de conteúdo:** todo dia, a partir de 14 dias antes do último post de um cliente (seção 10), até o ciclo novo estar no repo.
- **Resumo:** um resumo curto do que saiu (por ficha: publicado, reposição publicada, dia vago). Comece semanal; o Daniel ainda não definiu se quer diário.
- Dia sem problema não precisa de mensagem.

### 5.5 Agendamento
systemd timer ou cron com `CRON_TZ=America/New_York`, 10h30, todos os dias. Se a máquina reiniciar depois das 10h30, rode ao subir (o passo 3 evita repetir).

### 5.6 Convivência com o GitHub e desligamento
Enquanto você valida, o GitHub continua rodando. A trava anti-duplicado do motor e o horário (você publica antes) evitam repetição. Depois de 2 a 3 dias sem erro, **peça o OK do Daniel** e desative os workflows de postagem:
```bash
gh workflow disable post-neptune-daily.yml -R axelseo/axel-gbp-media
gh workflow disable post-adriana-daily.yml -R axelseo/axel-gbp-media
gh workflow disable post-bestbeyond-daily.yml -R axelseo/axel-gbp-media
gh workflow disable post-wedental-daily.yml -R axelseo/axel-gbp-media
```
O `verificar-posts.yml` pode ficar: ele nunca publica.

---

## 6. Credenciais

App OAuth do Google: projeto `997590535932` (`axel-seo-gbp-agency`), status In production (o token não expira por tempo).

- `GBP_CLIENT_ID` = `997590535932-41vlcbi2qq45hhfqh6mprktmlhicl2as.apps.googleusercontent.com` (sempre o client **41vlcbi2**).
- `GBP_CLIENT_SECRET` e os refresh tokens: **o Daniel te entrega por canal seguro**. Não estão neste manual nem no repo.

| Variável | Fichas |
|---|---|
| `GBP_REFRESH_TOKEN_NEPTUNE` | as 5 lojas Neptune |
| `GBP_REFRESH_TOKEN_ADRIANA` | adriana-salem, adriana-wilmington |
| `GBP_REFRESH_TOKEN_BESTBEYOND` | bestbeyond |
| `GBP_REFRESH_TOKEN_WEDENTAL` | wedental |
| `GBP_REFRESH_TOKEN_SPALENZA` | spalenza (pausado) |

- Para push no repo (subir ciclos novos) você precisa de acesso de escrita a `axelseo/axel-gbp-media` (peça ao Daniel).
- **Nunca faça login nas contas Google dos clientes.** Login novo é sempre com o Daniel.
- Erros: `unauthorized_client` = token de outro client OAuth. `invalid_grant` = token revogado (avise o Daniel). `403` = conta sem acesso à ficha. Imagem `404` = arquivo errado ou não subiu. Detalhes em `manual-axel/skills/gbp-direto-axel/referencias/05-troubleshooting.md`.

---

## 7. Fichas e fila atual

### 7.1 Fichas
| Slug | Ficha | account_id | location_id |
|---|---|---|---|
| neptune-saratoga | Neptune Laundromat, 489 Saratoga St, East Boston MA | accounts/103061672225238659659 | locations/14250475751944313403 |
| neptune-bennington | Neptune Laundromat, 944 Bennington St, East Boston MA | accounts/103061672225238659659 | locations/17135877005086118725 |
| neptune-lynn | Neptune Laundromat, 822 Western Ave, Lynn MA | accounts/103061672225238659659 | locations/11324395197921717004 |
| neptune-malden | Neptune Laundromat, 46 Broadway, Malden MA | accounts/103061672225238659659 | locations/13858429171732557048 |
| neptune-revere | Neptune Laundromat, 151 VFW Pkwy, Revere MA | accounts/103061672225238659659 | locations/12288246167292034111 |
| adriana-salem | Adriana's Permanent Makeup, Salem NH | accounts/106913209167624384186 | locations/2706262564975577739 |
| adriana-wilmington | Adriana's Permanent Makeup, Wilmington MA | accounts/106913209167624384186 | locations/6762723975425587498 |
| bestbeyond | Best & Beyond Spa, Woburn MA | accounts/115888258733027607828 | locations/8603876297154705446 |
| wedental | We Dental, Boca Raton FL | accounts/113986905587764446733 | locations/3282000275023594819 |
| spalenza | Spalenza Spa (PAUSADO) | accounts/103317715284012066682 | locations/14823087540895669183 |

### 7.2 Fila programada (em 02/12/2026), tudo já no repo
**Neptune, 5 lojas:** mesmo post no mesmo dia nas 5 fichas. Fim **27/01/2027**.
`12-04 INV04, 12-06 INV05, 12-08 INV06, 12-10 INV07, 12-12 INV08, 12-14 INV09, 12-16 INV10, 12-18 INV11, 12-20 INV12, 12-22 INV13, 12-24 INV14, 12-26 INV15, 12-28 INV16, 12-30 JAN01, 01-01 JAN02, 01-03 JAN03, 01-05 JAN04, 01-07 JAN05, 01-09 JAN06, 01-11 JAN07, 01-13 JAN08, 01-15 JAN09, 01-17 JAN10, 01-19 JAN11, 01-21 JAN12, 01-23 JAN13, 01-25 JAN14, 01-27 JAN15`
Pastas `neptune-<loja>/2026-12/` e `neptune-<loja>/2027-01/`.

**Adriana, Salem e Wilmington:** mesmo card no mesmo dia, cada texto cita a sua cidade. Fim **30/12/2026**.
`12-04 card17, 12-06 18, 12-08 19, 12-10 20, 12-12 21, 12-14 22, 12-16 23, 12-18 24, 12-20 25, 12-22 26, 12-24 27, 12-26 28, 12-28 29, 12-30 30`
Pastas `adriana-salem/2026-12/`, `adriana-wilmington/2026-12/`.

**Best & Beyond Spa:** fim **31/12/2026**.
`12-03 card16, 12-05 17, 12-07 18, 12-09 19, 12-11 20, 12-13 21, 12-15 22, 12-17 23, 12-19 24, 12-21 25, 12-23 26, 12-25 27, 12-27 28, 12-29 29, 12-31 30`
Pasta `bestbeyond/2026-12/`. Os textos de Natal e Ano Novo estão nas datas certas.

**WE Dental:** ímpares até 23/12, pares a partir de 26/12. Fim **06/01/2027**.
`12-03 card15, 12-05 16, 12-07 17, 12-09 18, 12-11 19, 12-13 20, 12-15 21, 12-17 22, 12-19 23, 12-21 24, 12-23 25, 12-26 26, 12-28 27, 12-30 28, 01-02 29, 01-04 30, 01-06 31`
Pastas `wedental/2026-12/`, `wedental/2027-01/`.

**Spalenza:** pausado.

### 7.3 Fila de reposição inicial (saem nos primeiros dias vagos, sem pedir autorização)
| Ficha | Post | DATE_OVERRIDE | Observação |
|---|---|---|---|
| adriana-salem | card 14 | 2026-11-28 | Atemporal |
| adriana-salem | card 15 | 2026-11-30 | Atemporal |
| adriana-wilmington | card 14 | 2026-11-28 | Atemporal |
| adriana-wilmington | card 15 | 2026-11-30 | Atemporal |
| bestbeyond | card 15 | 2026-12-01 | O texto começa com "December starts today". Troque por "December is here" no `bestbeyond/2026-12/schedule.json` e publique ainda em dezembro |

**Descartar:** a entrada `"date": "2026-11-BF"` (card 99, BF-BLACK20.jpg) em `adriana-salem/2026-11` e `adriana-wilmington/2026-11`. Black Friday já passou.
**Não mexer:** os duplicados que já estão nas fichas.

---

## 8. Como produzir: textos e cards

### 8.0 Sazonalidade e datas comemorativas (vale para todos os clientes)
- Sempre considere a **estação** e as **datas comemorativas dos EUA** do período do ciclo. Os clientes estão em Massachusetts e New Hampshire: de dezembro a março é **inverno** (frio, neve, dias curtos, aquecimento ligado, festas de fim de ano, Valentine's Day em fevereiro). Use isso como contexto nos títulos, textos e cenas.
- Exceção de clima: WE Dental fica em Boca Raton, Florida (sol o ano todo); lá use as datas comemorativas, não a neve.
- Post de data comemorativa sai **antes ou no dia**, nunca depois (ver regra 2.3).
- Publica-se também no fim de semana, sempre em horário comercial, com o estabelecimento aberto (10h30 ET serve para todos).

### 8.1 Fluxo de um ciclo novo (15 posts por mês, dia sim, dia não)
1. Pergunte ao Daniel: CTA (mudou? promoção?), período, temas do mês. **Nunca assuma o CTA.**
2. Descubra de que mês veio o ciclo anterior (reaproveitar exige mês de origem diferente) e liste os posts REJECTED da ficha (`localPosts?pageSize=100`, `state == REJECTED`).
3. **Textos primeiro.** Monte a tabela do ciclo (número, data, pilar, título do card, query âncora), escreva as descrições, mostre ao Daniel. Só depois do OK, faça imagens. Isso economiza geração de imagem.
4. **Imagens.** Foto real primeiro. Imagem gerada só onde não houver cena real.
5. **Montagem dos cards** por código (Pillow), com a fonte e as cores da marca. O texto do card nunca é desenhado pela IA.
6. **Folha de contato** de todos os cards (`skills/gbp-card-builder-ratos/scripts/mosaic.py`), revisão card por card, aprovação do Daniel.
7. **Entrega no Drive** (seção 3.2) e **publicação no repo**: imagens em `<slug>/<YYYY-MM>/` como `CARD01.png`..., `schedule.json` por slug e por mês (`skills/gbp-direto-axel/scripts/gerar_schedule.py`), commit, push.
8. Confira que cada imagem responde 200 na URL raw.
9. Publique o **primeiro** post, mostre ao Daniel, espere "validado". O resto sai pelo orquestrador.

Instruções detalhadas: `manual-axel/skills/gbp-direto-axel/referencias/03-ciclo-mensal.md`.

### 8.2 Como escrever a descrição
Guia completo: `manual-axel/skills/gbp-social-content/SKILL.md`. O essencial:

**Receita (300 a 600 caracteres; máximo 1500):**
1. **Primeira frase responde a pergunta que o cliente faria** (os primeiros ~100 caracteres aparecem na prévia).
2. **Corpo com fato concreto** do negócio: o que é, como funciona, por quê. Pelo menos uma frase que funcione sozinha como resposta ("X is Y because Z").
3. **Nome do negócio + cidade e estado** (uma ou duas vezes) e cidades vizinhas atendidas.
4. **Uma pergunta retórica** cuja resposta implícita é sim.
5. **Contexto da estação ou da data comemorativa** quando couber (seção 8.0).
6. **Fechamento com a ação do botão** ("Tap Book to schedule.", "Book your appointment.").

**Proibido:** telefone, e-mail, link, endereço de site no meio do texto (exceção: Adriana fecha com "at adrianaspmu.com"), @ de rede social, hashtag, data específica, superlativo sem prova, promessa de resultado, alegação médica, serviço que o cliente não presta, dado numérico não confirmado. Nunca use a palavra h.o.n.e.s.t e derivados (inglês ou português). Sem travessão no meio da frase: use vírgula, ponto ou dois pontos.

**Exemplos reais publicados:**

> **Neptune** (INV04, 04/12/2026): "More cozy hours at home start with one less chore. For many families in Greater Boston, laundry eats a whole evening of loads, drying and folding. Neptune Laundry gives that time back: we pick up at your door, wash, dry and fold everything, and bring it back. Every order is handled by our own staff in our own stores, never sent out. Pickup and delivery runs from 489 Saratoga Street in East Boston, MA, and is free in 14 cities and towns, including Revere, Everett, Malden, Melrose and Saugus. Would you rather spend winter evenings with your family than at the washer? Tap Book to schedule."
> Imagem: `https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/neptune-saratoga/2026-12/INV04.jpg`

> **Adriana Salem** (card 17): "A hairstroke brow is drawn one line at a time, following the direction your own brow hair grows, with stroke length and curve varied so no two lines are identical. Uniform strokes are what make a brow tattoo look drawn on. The Salem, New Hampshire studio works from the same twenty year practice and the same standards as the original location. Does your brow shape follow your face or a trend from a few years back? Clients from Nashua, Hudson and Andover book to have it redrawn. Book a consultation."
> Imagem: `https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/adriana-salem/2026-12/CARD17.jpg`

> **Best & Beyond** (card 16): "The Together Glow plan is the couple version of the Best & Beyond Spa membership: two people, treatments through the year, at a member rate rather than one at a time. At the spa in Woburn, MA it is taken mostly by couples who already come a few times a year and worked out that booking separately costs more. A membership does not make you relax more. It makes you actually go. How many times did the two of you say you would book something and then not? See the Couple Plans at Best & Beyond Spa in Woburn."
> Imagem: `https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/bestbeyond/2026-12/CARD16.jpg`

> **WE Dental** (card 15): "An empty space does not stay still. Neighboring teeth drift toward the gap, the opposing tooth drops down looking for contact and the bite gradually redistributes force onto teeth that were never meant to carry it. What began as one missing tooth becomes a bite problem involving several. Replacing early is usually the smaller treatment, not the bigger one. We Dental in Boca Raton, Florida will show you where your bite is heading. Book your appointment."
> Imagem: `https://raw.githubusercontent.com/axelseo/axel-gbp-media/main/wedental/2026-12/CARD15.png`

Mais exemplos completos (ciclos inteiros com título, pilar e texto): `manual-axel/exemplos/`.

### 8.3 Como fazer a imagem

**Ordem de preferência:**
1. **Foto real do cliente** (Drive, seção 3.2). Para sites WordPress, a biblioteca de mídia traz as originais em alta: `curl -s "https://<site>/wp-json/wp/v2/media?per_page=100&page=1&_fields=id,source_url,alt_text,media_details"` (o Best & Beyond tem 246 imagens assim).
2. **Imagem gerada** (gpt-image-2 ou equivalente) só onde não houver cena real. A imagem é gerada **sem texto e sem pessoas** (ou com pessoas inteiras e vestidas), já deixando a **área vazia** onde o título vai entrar.

**Modelo de prompt de imagem** (o que a Axel usa; exemplos reais em `manual-axel/ferramentas/neptune/*/prompts/` e `manual-axel/exemplos/wedental/we-dental-image-prompts-agosto-2026.md`):
```
[Cena concreta, local e estação: o que aparece, onde, com que luz.]
The entire [upper-left | upper-right | left | right] third of the frame is a calm,
empty, softly lit [wall | sky | background] for a headline added later.
Photorealistic editorial photograph, 4:3 landscape composition, authentic and natural,
not stock-photo, not AI-glossy, 35mm lens, shallow depth of field.
No people, no pets, no text, no logos, no brand names, no signs, no house numbers,
no packaging with words.
```
Exemplo real (Neptune JAN01): "A dining table the morning after a holiday dinner in a Boston home: a neatly folded stack of white cloth napkins and a folded linen tablecloth on a wooden sideboard, a window behind with soft winter daylight and snow on the sill. The entire upper-left third of the frame is a calm, empty, softly lit wall for a headline added later. ..."

**Regras invioláveis da imagem:**
- 1200x900 (4:3), JPG ou PNG, nome sem espaço e sem acento (`CARD01.png`).
- **Cabeça nunca cortada**, mesmo de costas. Ninguém cortado pela borda. Enquadramento centralizado.
- Nada de pele nua ou pouca roupa (o Google rejeita).
- Nada de logo inventado, fachada, placa, uniforme com marca, rótulo virado para a câmera.
- Foto real: olhe cada uma. Descarte foto deitada, girada ou de ponta-cabeça (não há metadado que acuse, só olhando).

### 8.4 Como montar o card (título + logo sobre a foto)
O texto é aplicado **por código (Pillow)**, nunca pela IA. Modelo de referência: `manual-axel/ferramentas/neptune/ciclo-inv-nov-dez-2026/build_lote.py` com `cards_cfg.json` (a versão de janeiro, `build_jan.py` + `cards_jan.json`, é igual). Montador genérico por marca: `manual-axel/skills/gbp-card-builder-ratos/scripts/compose.py` + um `brand.json`.

**Como o montador da Neptune funciona** (adapte para os outros clientes trocando fonte, cores e logo):
- Cada card tem uma entrada no `cards_cfg.json`:
  ```json
  "02": { "src": "s010", "crop": [0.0667, 0, 0.662, 0.8015], "blur": [],
          "lines": ["$20 Off", "Your First", "Pickup"], "accent": "$20 off",
          "side": "left", "logo": "left", "maxw": 400, "ytop": 170 }
  ```
  - `src`: foto de origem; `crop`: recorte em frações (x0, y0, x1, y1) antes de redimensionar para 1200x900; `blur`: áreas da foto a desfocar (ex.: um número de casa, uma marca de terceiro).
  - `lines`: o título em 2 ou 3 linhas curtas (Title Case); `accent`: palavra(s) em destaque na cor de acento.
  - `side`: lado do título (`left`/`right`), sempre o lado **vazio** da foto; `logo`: lado do selo do logo; `maxw`: largura máxima do título em px; `ytop`: altura onde começa o título.
- O script: recorta e redimensiona; desenha um **scrim** (sombra) na cor principal da marca, com desfoque gaussiano, saindo da borda do lado do texto; aplica o **logo** num selo arredondado no canto (230px de largura, margem 56px); escreve o título na fonte da marca, começando em 112px e diminuindo até caber em `maxw`; palavra de acento na cor de acento, resto em branco, sombra leve; desenha um traço curto na cor de acento abaixo do título.
- **Antes de fixar `side`, `ytop` e `crop`, olhe a foto:** mapeie rostos, mãos, a sacola, a roupa, o produto. O título e o logo vão para a área vazia (parede, céu, porta), em coluna estreita se precisar, mesmo que a fonte fique menor. O scrim também não pode escurecer rosto.
- **Depois de montar, olhe o card pronto.** O Daniel já reprovou cards com texto sobre o entregador e sobre um bebê, e com cabeça cortada no topo.

### 8.5 Checklist de aceite de cada card
```
[ ] título escrito certo, só as linhas do título, nenhum texto extra
[ ] só a palavra de acento na cor de acento
[ ] título e logo fora de rosto, cabeça, mãos, sacola, roupa e produto
[ ] cabeça inteira, ninguém cortado pela borda
[ ] sem pele nua, sem logo inventado, sem fachada ou placa
[ ] foto na orientação certa
[ ] cores da marca só no scrim, no título e no selo
[ ] 1200x900, nome sem espaço e sem acento
```

---

### 8.6 Ferramentas: o que usar e o que está descontinuado
- **Publicação:** o motor deste repo (`post_gbp_action.py`). Quem publica é sempre a Axel; o cliente às vezes posta por conta própria (ex.: os 4 posts de aniversário da Best Beyond em 12/11/2026 foram do cliente). Não apague nem duplique o que o cliente postou.
- **Local Falcon** (plataforma paga, já conectada): usada para análise da ficha, de concorrência e de posicionamento (grid de ranking), e para responder reviews. **Também pode publicar posts** (`manageLocalFalconGbpPosts`) se o motor estiver fora do ar ou se for necessário.
- **Metricool e Publer: DESCONTINUADOS.** A Axel não assina mais. Ignore qualquer menção a `metricool-gbp-scheduler`, `publer-gbp-scheduler` ou ao formato "descricoes.txt no padrão do Metricool" dentro das skills (ex.: `gbp-social-content`): o destino dos textos é o `schedule.json` deste repo.

## 9. Regras por cliente

### 9.1 Neptune Laundry (5 lojas)
- **Mesmo post, no mesmo dia, nas 5 fichas** (decisão do Daniel em 27/11/2026: valida na Saratoga, replica nas outras). Os comentários antigos no workflow falam em ordens diferentes por loja: isso não vale mais.
- **Só a Saratoga (489 Saratoga Street, East Boston) faz pickup & delivery.** Todos os textos citam esse endereço como origem do serviço. Pickup grátis em 14 cidades (Revere, Everett, Malden, Melrose, Saugus e outras).
- Pilares: pickup & delivery, conforto no inverno (frio, neve, não carregar sacola), tempo com a família, lavagem feita pela própria equipe nas próprias lojas, edredons e peças grandes, sem precisar separar roupa, oferta de primeiro pedido.
- Oferta: FIRST20, $20 off no primeiro pickup (confirme validade com o Daniel antes de cada ciclo).
- CTA: BOOK → `https://app.trycents.com/order/business/OGoy/home?utm_source=gbp&utm_medium=post&utm_campaign=neptune-<loja>-<YYYY-MM>&utm_content=card-N`.
- Marca: **Barlow Semi Condensed ExtraBold**, navy `#0D2A5B` (scrim e selo), amarelo `#FEE600` (acento e traço), branco no título. Logo do site (`logo-site.png`). Tudo em `manual-axel/ferramentas/neptune/ciclo-inv-nov-dez-2026/`.
- Fotos reais: sessão de fotos de 2023, sacolas, anúncios, fotos das lojas (Drive, pasta do cliente).

### 9.2 Adriana's Permanent Makeup (Salem NH e Wilmington MA)
- Dois slugs porque o link do botão muda por loja. Mesmo card no mesmo dia; cada texto cita a sua cidade e cidades vizinhas (Salem: Nashua, Hudson, Andover; Wilmington: cidades de MA ao redor).
- Pilares: microblading, powder brows, hairstroke, lip blush, neutralização de lábios escuros, delineado, escolha de pigmento por tom de pele, cicatrização, retoque, mapeamento da sobrancelha.
- Imagens: fotos reais do estúdio e de trabalhos. O ciclo atual (nov e dez) reaproveita artes de agosto com o título gravado na imagem. Ciclos anteriores usaram a foto inteira em 1200x900 sobre fundo desfocado dela mesma, sem título, pareando por assunto (lábios com lábios, sobrancelha com sobrancelha). Pergunte ao Daniel qual estilo usar no próximo ciclo. Nunca corte rosto nem o lado "antes" das comparações antes/depois.
- CTA: BOOK → `https://adrianaspmu.com/services/` +
  - Salem: `?utm_source=gbp&utm_medium=organic&utm_campaign=main_link_to_website_localo-salem-nh&utm_content=post-N`
  - Wilmington: `?utm_source=gbp&utm_medium=organic&utm_campaign=main_link_to_website_localo-wilmington-ma&utm_content=post-N`
  (padrão de UTM próprio deste cliente, definido pelo Daniel; não mude sem ele)
- Textos fecham com "Book a consultation" ou "Book ... at adrianaspmu.com". Não citar Fresha.
- Inventário de reaproveitamento: julho usado 2 vezes, agosto usado no ciclo atual, **junho disponível** para o próximo (detalhes em `manual-axel/exemplos/adriana/MAPA-EMBARALHAMENTO-nov-dez-2026.md`).

### 9.3 Best & Beyond Spa (Woburn MA)
- Identidade oficial (manual em PDF no Drive): paleta `#64645C`, `#857C64`, `#b8ab99`, `#DDD5C3`, `#fce6c7`. Título em **Playfair Display**, texto de apoio em **Inter**. Título gravado no PNG com a palavra-âncora em champanhe, logo com cor adaptativa ao fundo, scrim no topo, botão contornado. Referência visual: os 30 cards em `bestbeyond/2026-11/` e `bestbeyond/2026-12/` do repo. (O montador desse ciclo não foi preservado: use o `build_lote.py` da Neptune como base, trocando fonte, cores e logo.)
- Imagem e texto andam juntos (o título está na imagem).
- Pilares: gift card, head spa japonês, casal, grupo, serviços novos, aniversário de 6 anos e equipe, sazonal. Nunca o mesmo pilar em dois posts seguidos. Mapa do ciclo atual: `manual-axel/exemplos/bestbeyond/mapa-cards.txt`.
- Fotos reais: biblioteca de mídia do site `https://bestbeyondspa.com/wp-json/wp/v2/media?per_page=100&page=N`.
- **Nunca reutilizar:** o card "A Date That Slows You Down" (rejeitado duas vezes) e o post de Thanksgiving de 23/11/2026 (rejeitado). Close de pele e corpo são rejeitados.
- CTA: BOOK com URL por post (ex.: `https://bestbeyondspa.com/membership/?utm_source=gbp&utm_medium=post&utm_campaign=bestbeyond-<YYYY-MM>&utm_content=card-N`).

### 9.4 WE Dental (Boca Raton FL)
- Clínica odontológica com estética facial (We Glow). **Sem telefone no texto** (um post foi rejeitado por isso em 07/10/2026). Sem promessa de resultado e sem alegação médica. Não confirmar que alguém é paciente.
- Pilares: implantes, full mouth implants, veneers de porcelana, bonding, smile makeover, coroas, clareamento, Botox e estética facial (We Glow), membership.
- Marca (`manual-axel/exemplos/wedental/brand.json`): verde escuro `#3C4D32` (scrim), acento `#92A67D`, texto branco, principal `#647D50`, fonte **Barlow ExtraBold**.
- CTA: BOOK → `https://wedentalboca.com/?utm_source=gbp&utm_medium=post&utm_campaign=wedental-<YYYY-MM>&utm_content=card-N`.
- Imagens de verão no inverno são aceitas (Boca Raton tem sol o ano todo).
- O ciclo atual reaproveita **agosto** reordenado; o próximo deve usar outro mês de origem (julho ou setembro, no Drive). Pauta pensada para dezembro: `manual-axel/exemplos/wedental/pauta-dezembro-2026.md`.

### 9.5 Spalenza
Pausado. Sem ordem do Daniel, não publique. Se voltar: login novo no OAuth (com o Daniel) e conteúdo novo.

---

## 10. Quando o conteúdo acaba: prazos dos próximos ciclos

| Cliente | Último post atual | Próximo ciclo começa | Ciclo aprovado e no repo até | Começar a avisar o Daniel em |
|---|---|---|---|---|
| Adriana (2 lojas) | 30/12/2026 | 01/01/2027 | 22/12/2026 | 16/12/2026 |
| Best & Beyond | 31/12/2026 | 02/01/2027 | 22/12/2026 | 17/12/2026 |
| WE Dental | 06/01/2027 | 08/01/2027 | 28/12/2026 | 23/12/2026 |
| Neptune (5 lojas) | 27/01/2027 | 29/01/2027 | 18/01/2027 | 13/01/2027 |

Regra: quando faltarem **14 dias** para o último post de um cliente, avise o Daniel todo dia até o ciclo novo estar no repo. O Daniel vai pedir depois uma automação específica para esse aviso.

---

## 11. Regras gerais que não se quebram
1. Nunca publique sem saber qual cliente. "Pode postar" sem nome: pergunte.
2. Ciclo novo: primeiro post validado pelo Daniel antes de soltar o resto.
3. Nunca publique post idêntico a um já publicado (política de conteúdo repetitivo). Reaproveitar = imagem com título e texto novos, de mês de origem diferente.
4. Antes de reaproveitar, cheque os REJECTED da ficha: card rejeitado uma vez é rejeitado de novo.
5. Sempre pergunte o CTA antes de montar ciclo. Teste a URL (`curl -s -o /dev/null -w "%{http_code}" -A "Mozilla/5.0" "<url>"`, esperado 200).
6. Remover post da ficha é sempre com o Daniel, pela ficha.
7. Nunca senha ou token no repo. Nunca login nas contas dos clientes.
8. Texto primeiro, aprovado; imagem depois. Não gere imagens antes do OK dos textos.
9. Olhe sempre o card montado (folha de contato) antes de subir.
10. Confirme o post na ficha (LIVE com imagem). Run "verde" ou script sem erro não prova publicação.

---

## 12. Checklist do primeiro dia
- [ ] Repo clonado; leu este manual e `manual-axel/skills/gbp-direto-axel/SKILL.md`.
- [ ] `.env` com `GBP_CLIENT_ID`, `GBP_CLIENT_SECRET` e os 4 refresh tokens, `chmod 600`, fora do repo.
- [ ] Teste de token sem publicar: liste 5 posts de cada ficha. Tem que listar.
- [ ] Orquestrador pronto (post do dia, reposição em dia vago, varredura de perdidos, registro em `state/`).
- [ ] Fila de reposição inicial carregada (seção 7.3), com o ajuste do texto do Best & Beyond card 15 e a entrada BF descartada.
- [ ] Agendamento às 10h30 America/New_York, todos os dias.
- [ ] Verificação LIVE + imagem depois de cada post.
- [ ] Avisos no Telegram pela automação que já existe na Ratoeira (falhas e rejeições na hora, fim de conteúdo, resumo semanal).
- [ ] Depois de 2 a 3 dias sem erro e com OK do Daniel: desativar os workflows de postagem do GitHub.
- [ ] Planejar com o Daniel os ciclos de janeiro (seção 10).
