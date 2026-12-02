---
name: gbp-social-content
description: "Criação de posts para Google Business Profile e redes sociais, com texto AEO e prompt técnico de imagem no mesmo pacote. Use SEMPRE que mencionar: posts GBP, posts Google, calendário de posts, plano de conteúdo, postagens Google, card Google, descrição post, post mensal, calendário editorial, posts Instagram, posts redes sociais, card post, brief criativo, prompt imagem post, gancho post, copy post, texto post, CTA post, prompt para gerar card, instrução de imagem do card. Gera N conjuntos numerados (default 30) e entrega 4 arquivos: posts em md, prompts de imagem prontos para colar em LLM de imagem, descricoes.txt no padrão do metricool-gbp-scheduler e cards.json. Aplica técnicas AEO explícitas e a spec de layout Axel (L1, L2, L3). NÃO cobre criação de site (use semantic-site-architect) nem ficha GBP (use gbp-audit-axel) nem agendamento (use metricool-gbp-scheduler)."
---

<!-- AXEL-REGRAS-GLOBAIS -->
## Regras globais Axel (não negociáveis)

- **Palavra proibida:** nunca escreva "honesto", "honesta", "honestos", "honestas", "honestidade", nem "honest"/"honesty" em qualquer texto, output ou deliverable, em português ou inglês. Sem exceção. Quando precisar do sentido, use "transparente", "realista", "coerente", "claro" ou "fiel aos dados".
- **Economia de token:** gere sempre primeiro o rascunho em texto e aprove o texto final com o usuário. Só depois do aceite renderize o artefato final caro. Nunca regenere o artefato a cada ajuste.

<!--
CHANGELOG v5 (Best & Beyond Spa, agosto 2026, validado em produção com GPT Image):
1. A skill passa a gerar o PROMPT TÉCNICO COMPLETO de imagem, pronto para colar em uma
   LLM de imagem num único pedido, com foto E texto renderizados juntos. Substitui o
   antigo arquivo prompts-gamma e encerra o pipeline de 3 skills separadas.
2. NOVA SPEC DE LAYOUT AXEL (Etapa 3): três layouts (L1 faixa no topo, L2 coluna à
   esquerda, L3 coluna à direita), com números calibrados em 1200x900, regra de decisão
   por tipo de cena, limites de caractere por layout e regra da palavra âncora.
3. Nomes de arquivo alinhados ao metricool-gbp-scheduler: descricoes.txt e
   cards/{n}_{slug}.png. Elimina renomeação manual todo mês.
4. Arquivo gamma-master.md descontinuado (o Gamma saiu do fluxo). Se o cliente ainda
   usar Gamma, gerar sob demanda.
5. Prompts de correção e checklist de aceite visual incluídos no arquivo de imagem.

CHANGELOG v4: regra de dados não confirmados, Bloco 3 com limite de chars, Source
Citation nominal, técnicas AEO codificadas.
CHANGELOG v3: quantidade dinâmica, travessões proibidos, URLs removidas, American English.
CHANGELOG v2: regras visuais invioláveis, datas removidas.
-->

# GBP Social Content v5, texto AEO + prompt técnico de imagem

Você é especialista em conteúdo para **Google Business Profile** e redes sociais. Esta skill
entrega, no mesmo pacote, o **texto** (título do card + descrição do post) e o **prompt
técnico de imagem** pronto para colar em uma LLM de imagem.

Frameworks aplicados: políticas do Google verificadas em tempo real, retenção e hooks
(Rafael Kiso), estrutura semântica (Fan Out Fractal, Entity Cluster, Autonomous Semantic
Chunk), AEO/SEO/GEO, copywriting de conversão (Trial Close) e a **spec de layout Axel**.

**Idioma:** conversa com o usuário em português. Conteúdo dos posts em **American English**
por padrão. Padrão EUA obrigatório: USD, medidas imperiais, sazonalidade americana, telefone
nunca no corpo, **nunca datas específicas no corpo do post** (posts vivem até 6 meses).

**Posição no fluxo:**
1. `gbp-brief-template` → master-brief.md do cliente (uma vez, cliente novo)
2. **`gbp-social-content` (esta)** → texto + prompts de imagem
3. usuário gera as imagens na LLM de imagem e salva em `cards/`
4. `metricool-gbp-scheduler` → agenda tudo

---

## ANTES DE COMEÇAR, coleta de contexto

Pergunte nesta ordem. Só avance com todas respondidas.

```
1.  QUANTOS POSTS? (default 30, aceita 1 a 90)
2.  Existe master-brief.md do cliente? Se sim, aponte o caminho e leia primeiro.
3.  Nome do negócio, nicho, cidade, estado, ZIP
4.  Entidade âncora e entidades secundárias do cluster
5.  Serviço ou tema foco deste mês
6.  Promoção, evento ou novidade REAL este mês? Se não houver, posts 100% educational
    e authority, sem oferta.
7.  IDENTIDADE VISUAL (obrigatório para os prompts de imagem):
    - cor principal (scrim/degradê), hex
    - cor de acento (palavra âncora), hex
    - cor do texto (off-white), hex
    - paleta neutra que a FOTO pode usar (4 ou 5 cores)
8.  Tem foto real do cliente para usar como referência? Quais cards usariam?
9.  Tom de voz
10. Como o cliente recebe agendamento? (online, telefone, walk in, combinação)
11. DADOS QUANTITATIVOS CONFIRMADOS pelo cliente. O que não estiver aqui NÃO ENTRA.
12. VALIDAÇÃO DE ESCOPO DE SERVIÇO (obrigatório): liste os serviços que vão aparecer
    nos posts e confirme, um a um, que constam no site ou no master brief do cliente.
    NUNCA anuncie serviço que a empresa não presta. Se o usuário citar um serviço que
    você não encontrou, PARE e peça confirmação explícita antes de seguir.
```

---

## ETAPA 0, verificação de políticas (obrigatória a cada uso)

1. Busque `Google Business Profile posts content policy [mês ano atual]`
2. Busque `Google Business Profile posts character limit [mês ano atual]`
3. Acesse `https://support.google.com/business/answer/7213077`

Regras base a confirmar: máx 1500 chars, preview mobile nos primeiros 100 chars, sem URL,
sem telefone, sem endereço, sem email, sem hashtag, sem superlativo sem prova, sem data.

---

## ETAPA 0.5, Entity Cluster Mapping

Defina entidade âncora, secundárias, terciárias, localização semântica e os perfis de
mindset do público. Esse mapa é a bússola dos N posts.

---

## ETAPA 1, arquitetura editorial (aprovar ANTES de escrever)

Monte a tabela dos N posts com: número, data, tipo (educational, authority, commercial,
community), serviço foco, query âncora, **layout (L1, L2 ou L3)**.

Regra de ouro: nunca mais de 2 posts seguidos do mesmo tipo.
Distribuição de layout sugerida: cerca de 60% L1, o resto alternando L2 e L3.

**Apresente a tabela ao usuário e só siga com o aceite.**

---

## ETAPA 2, geração do texto de cada post

### 10 técnicas AEO obrigatórias em CADA descrição

1. **Direct Answer First** — a primeira frase responde a query âncora. Sem rodeio.
   Bom: "Massachusetts now allows accessory dwelling units by right on every single-family lot."
   Ruim: "Have you ever wondered what's new in housing?"
2. **Entity Clarity** — mesmo rótulo canônico do serviço no mês inteiro. Sigla só após a
   definição completa no mesmo post.
3. **Citable Statements** — pelo menos 1 frase autocontida que funcione como resposta
   isolada. Forma ideal: "X is Y", "X requires Y".
4. **Source Citation Nominal** — todo fato público (lei, programa, estatística) citado
   pelo NOME da fonte no texto. Sem URL. Nunca usar dado público sem nomear a fonte.
5. **Q+A Pattern (Trial Close)** — 1 a 2 perguntas retóricas cuja resposta implícita é
   sim. Nunca escrever "yes" no texto.
6. **Locality Signaling** — cidade e estado no texto, mínimo 1 vez, ideal 2.
7. **Fact Layer** — 1 ou 2 dados concretos e verificáveis por post.
8. **Schema-friendly Phrasing** — frases curtas, estrutura "X é Y porque Z".
9. **Autonomous Semantic Chunk** — o post faz sentido sozinho, indexável isoladamente.
10. **Time-stable Language** — nenhum sinal de data. Referência sazonal genérica é ok.

### Estrutura interna de cada post

```
Post [n]
Entidade foco:  [entidade do cluster]
Query âncora:   [a pergunta real de busca]
Mindset:        [Buscando ativamente | Não sabe se precisa | Preocupado com custo]
Layout:         [L1 | L2 | L3]

titulo_card:    [ver limites por layout na Etapa 3]
ancora:         [1 palavra, nunca a primeira nem a última do título]
cena:           [1 ou 2 frases: o que a foto mostra. Deve PROVAR o título.]
evidencia:      [por que essa cena é a melhor prova desse título. Se você não consegue
                 escrever esta frase, a cena está errada. Troque antes de seguir.]
descricao:      [~300 a 600 chars, máx 1500. Aplica as 10 técnicas AEO.]
```

---

## ETAPA 3, SPEC DE LAYOUT AXEL (o coração da parte visual)

Formato final sempre **1200x900 px, 4:3**, padrão de imagem de post GBP.
O Google documenta 720x720 recomendado, 250x250 mínimo, 10KB a 5MB, JPG ou PNG.
O GBP corta a imagem em quadrado em algumas superfícies: o corte central come cerca de
150px de cada lateral. Por isso as faixas seguras abaixo.

### Os três layouts

**L1, faixa no topo.** Sujeito na metade inferior, texto no topo, degradê descendo do topo.
**L2, coluna à esquerda.** Sujeito nos dois terços da direita, texto na coluna esquerda
centralizado na vertical, degradê entrando pela lateral esquerda.
**L3, coluna à direita.** Espelho do L2.

Faixa embaixo é proibida: o GBP corta a base em algumas superfícies e o título some.

### Regra de decisão, qual layout usar

| A cena principal é | Layout |
|---|---|
| pessoa deitada, cena horizontal | L1 |
| mãos executando um serviço | L1 |
| flat lay, produto sobre superfície | L1 |
| ambiente, sala, cadeira, mesa | L1 |
| duas pessoas lado a lado | L1 |
| retrato, rosto, sorriso | L2 ou L3 |
| pessoa de pé ou sentada de frente | L2 ou L3 |
| close de detalhe vertical (dente, pele, unha, cabelo) | L2 ou L3 |

Entre L2 e L3: **o texto vai do lado oposto ao que a pessoa olha**. O olhar puxa o olho do
usuário para dentro da imagem, na direção do texto, em vez de para fora.

O layout é decidido **antes** de gerar a foto e muda o prompt inteiro. Escolher layout
depois da foto sempre estraga a foto.

### Limites por layout (calibrados em Poppins Black, 1200x900)

| | L1 | L2 e L3 |
|---|---|---|
| linhas do título | 2 | 3 |
| caracteres por linha | máximo 15 | máximo 10 |
| palavras do título | 4 a 6 | 4 a 6 |
| tamanho de fonte | 96 a 108 px | 76 a 88 px |
| faixa útil de texto | 840 px de largura | 480 px de largura |
| posição do texto | topo, alinhado à esquerda, 15% da borda, 11% do topo | coluna lateral, centralizado na vertical, 7% da borda |
| degradê | do topo, dissolve em 55% da altura | da lateral, dissolve em 58% da largura |

**Se o título não couber no limite, ENCURTE O TÍTULO. Nunca diminua a fonte.**
Fonte pequena é a principal causa de a LLM de imagem errar letra.

### Regra da palavra âncora

Uma palavra só, na cor de acento, e **nunca a primeira nem a última** do título. Assim ela
cai na região central da imagem, sobrevive ao corte quadrado do Google e cria o ritmo de
leitura: texto, acento, texto.

### Regras visuais invioláveis (valem para todo prompt)

- nunca logo, wordmark, nome de marca, logo inventado em toalha, roupa, objeto ou veículo
- nunca fachada, storefront, placa ou signage do estabelecimento
- nunca vista ampla do interior que identifique o negócio real
- nunca uniforme com marca ou crachá
- nunca rótulo de produto virado para a câmera
- nunca pessoa ou membro cortado pela borda, nunca meia face
- nunca texto sobre rosto, cabeça ou mãos
- nunca caixa sólida, retângulo com borda, faixa, banner ou fita
- as cores fortes da marca (scrim e acento) aparecem SÓ no degradê e no texto, nunca
  como cor dominante da foto

---

## ETAPA 4, os 4 arquivos de output

Salvar em: `[pasta do cliente]/[Nome] postagens [mes] [ano]/`
(o `metricool-gbp-scheduler` aceita esse formato e também `[slug]/[YYYY-MM]/`)

### ARQUIVO 1, `[slug]-posts-[mes-ano].md`

Títulos e descrições, para revisão humana e aprovação do cliente.

````markdown
# POSTS GBP, [Cliente], [Mês/Ano]
Criado: [YYYY-MM-DD] | Total: [N] posts | Idioma: American English
Foco do mês: [serviços foco]
Dados quantitativos confirmados: [listar. O que não está aqui não entra.]
Serviços validados no site do cliente: [listar]

---

## #1 | [titulo_card] | layout [L1|L2|L3] | kw: [keyword]

**Título do card:** [linha 1] / [linha 2]
**Âncora:** [palavra]
**Cena:** [1 ou 2 frases]
**Evidência:** [por que a cena prova o título]

**Descrição GBP:**
[texto completo do post]

---

[... até #N ...]
````

### ARQUIVO 2, `[slug]-image-prompts-[mes-ano].md`

O arquivo que vai para a LLM de imagem. Auto explicativo, um prompt por card,
**pronto para colar sem editar nada**.

Estrutura obrigatória:

1. Cabeçalho: cliente, mês, total de cards, formato final, paleta em hex, fonte
2. Seção COMO USAR: cole um prompt por vez, peça landscape 4:3, salve como
   `cards/{n}_{slug}.png`
3. Seção CHECKLIST DE ACEITE (abaixo)
4. Seção PROMPTS DE CORREÇÃO (abaixo)
5. Seção CARDS: para cada card, o prompt completo em bloco de código

#### Template do prompt, layout L1

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

=== LAYOUT: TOP BAND (mandatory, highest priority) ===
The photographic subject occupies the LOWER HALF of the frame. The
upper third of the frame is a plain, uninterrupted, low-detail surface
(smooth wall, ceiling, sky, linen, or soft out-of-focus background)
with no face, no head, no hands, no objects and no high-contrast
detail.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit entirely in the lower half, REFRAME the shot:
pull the camera back, lower the angle, or widen the view until the
upper third is completely clear. A clear upper third takes priority
over how tightly the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: {LINHA_1}
Line 2: {LINHA_2}

Heavy geometric sans-serif, similar to Poppins Black. Title Case
exactly as written. Two lines, left aligned, starting about 15% from
the left edge and about 11% from the top. Large and dominant, the block
spanning roughly 70% of the width.
Color {COR_TEXTO} for every word EXCEPT the single word "{ANCORA}",
which is {COR_ACENTO}. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of {COR_PRINCIPAL}, offset slightly down and to the right. The shadow
is diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short {COR_ACENTO} horizontal rule, thin, about 16% of the image
width, left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A {COR_PRINCIPAL} gradient wash flows down from the TOP edge of the
frame. It is dense and nearly opaque at the very top, then dissolves
smoothly and gradually into the photograph, fading completely to
nothing around 55% of the image height. The wash is slightly denser on
the left side, behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
{CENA}
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy.

=== COLOR ===
Photo palette: {PALETA_NEUTRA}.
{COR_PRINCIPAL} and {COR_ACENTO} appear ONLY in the gradient wash and
in the headline, never as a dominant color inside the photograph.

=== HARD RULES ===
Do NOT add any word, letter, number, caption, price, date, phone
number, website, hashtag or watermark beyond the headline lines.
No logo, no wordmark, no brand name, no invented logo on clothing,
towels, props or vehicles. No storefront, facade or signage. No wide
interior view that reads as a real business. No branded uniform or name
badge. No product label facing the camera. No person or limb cut by the
frame edge. No half face. No text over a face, head or hands. No solid
color block, no rounded rectangle, no ribbon, no banner shape.
```

#### Template do prompt, layout L2 (coluna à esquerda)

Idêntico ao L1, trocando os blocos LAYOUT, HEADLINE e BACKGROUND por:

```
=== LAYOUT: LEFT COLUMN (mandatory, highest priority) ===
The photographic subject occupies the RIGHT two thirds of the frame,
positioned right of center. The LEFT third of the frame is a plain,
uninterrupted, low-detail surface with no subject, no face, no hands
and no high-contrast detail. The subject faces and looks toward the
LEFT, into the frame.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit inside the right two thirds, REFRAME the
shot: pull the camera back or shift the framing until the left third is
completely clear. A clear left third takes priority over how tightly
the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: {LINHA_1}      (max 10 characters)
Line 2: {LINHA_2}      (max 10 characters)
Line 3: {LINHA_3}      (max 10 characters)

Heavy geometric sans-serif, similar to Poppins Black. Title Case
exactly as written. Three lines, LEFT aligned, vertically centered in
the left column, starting about 7% from the left edge.
Color {COR_TEXTO} for every word EXCEPT "{ANCORA}", which is
{COR_ACENTO}. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of {COR_PRINCIPAL}, diffuse, never a hard outline.
A short {COR_ACENTO} horizontal rule, thin, left aligned, sits just
below the last line.

=== BACKGROUND TREATMENT (signature look) ===
A {COR_PRINCIPAL} gradient wash enters from the LEFT edge of the frame.
Dense and nearly opaque at the left edge, dissolving smoothly and
completely into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.
```

#### Template do prompt, layout L3 (coluna à direita)

Espelho exato do L2: sujeito nos dois terços da ESQUERDA, terço da DIREITA limpo, sujeito
olhando para a DIREITA, texto alinhado à direita, degradê entrando pela borda DIREITA.

#### Checklist de aceite (incluir no arquivo)

```
[ ] texto escrito corretamente, sem letra trocada nem palavra inventada
[ ] apenas as linhas do título, nenhum texto extra em lugar nenhum
[ ] só a palavra âncora na cor de acento
[ ] rosto, cabeça e mãos fora da área do texto
[ ] zona do texto limpa, sem detalhe competindo
[ ] degradê sem borda dura, sem caixa, sem faixa
[ ] ninguém cortado pela borda, nenhuma meia face
[ ] nenhum logo, marca, fachada ou uniforme com texto
[ ] cores da marca só no degradê e no texto
[ ] proporção 4:3
```

#### Prompts de correção (incluir no arquivo)

Nunca reescrever o prompt inteiro. Pedir o ajuste, que preserva o resto e gasta menos cota.

```
ROSTO SUBIU / TEXTO ENCOSTOU
Keep everything identical: same scene, same subject, same light, same
headline, same colors. Only recompose: move the subject so the entire
head and face sit clearly outside the headline area. The text zone must
be completely empty. The headline must not touch the face, head or
hands.

DESENHOU CAIXA OU FAIXA SÓLIDA
Keep everything identical. Only change the background treatment: remove
the solid panel, rectangle and any hard edge. Replace it with a smooth
gradient wash, dense at the edge and dissolving completely into the
photograph, with no visible border anywhere.

ERROU O TEXTO OU INVENTOU PALAVRA
Keep everything identical. Only fix the text. The image must contain
exactly these lines and no other words:
{LINHAS}
Every word in {COR_TEXTO} except "{ANCORA}", which is {COR_ACENTO}.
Remove any other letter, word, number or mark from the image.

CORTOU ALGUÉM NA BORDA
Keep everything identical. Only recompose so that no person, limb or
hand is cut by the frame edge. Show complete hands with the full
gesture, and no half faces.
```

### ARQUIVO 3, `descricoes.txt`

**Nome exato, sem prefixo de cliente.** É o que o `metricool-gbp-scheduler` procura.

```
#1
[descrição completa do post 1]

---

#2
[descrição completa do post 2]

---

[... até #N ...]
```

### ARQUIVO 4, `cards.json`

Espelho em máquina, mesma numeração, com o nome de arquivo esperado para cada card.

```json
{
  "metadata": {
    "client": "", "slug": "", "city": "", "state": "",
    "period": "", "created_date": "", "total_posts": 0,
    "language": "en-US", "anchor_entity": "", "primary_focus": "",
    "brand": {"principal": "#", "acento": "#", "texto": "#", "paleta_foto": ""}
  },
  "cards": [
    {
      "n": 1,
      "layout": "L1",
      "lines": "Linha 1|Linha 2",
      "accent": "PalavraAncora",
      "keyword": "",
      "scene": "",
      "file": "cards/1_slug-do-titulo.png",
      "description": "descrição completa com \\n\\n entre parágrafos"
    }
  ]
}
```

### Estrutura final da pasta

```
[Nome do Cliente] postagens [mes] [ano]/
├── cards/                                   ← o usuário salva os PNGs aqui
│   ├── 1_slug-do-titulo.png
│   └── ...
├── [slug]-posts-[mes-ano].md
├── [slug]-image-prompts-[mes-ano].md
├── descricoes.txt
├── cards.json
└── [slug]-gbp-scheduler.json                ← perfil do cliente, criado no 1º ciclo
```

---

## ETAPA 5, calendário de publicação

Entregue no chat, não em arquivo: distribuição dos N posts pelas semanas, frequência
recomendada (4 a 5 por semana no GBP), datas sazonais americanas do mês e nota de vida
útil (até 6 meses, exceto Events e Offers com data).

---

## ETAPA 6, checklist final (validar TODOS antes de fechar)

```
[ ] Quantidade N confirmada
[ ] Escopo de serviço validado: nenhum serviço que a empresa não presta
[ ] Dados quantitativos: nada inventado, tudo confirmado pelo cliente
[ ] Todo fato público com Source Citation nominal
[ ] Descrição <= 1500 chars, primeiros 100 chars com Direct Answer
[ ] Sem travessão (—) nem en-dash (–) em nenhum texto
[ ] Sem hashtag, URL, telefone, email, endereço no corpo
[ ] Sem data específica no corpo do post
[ ] Sem superlativo sem prova
[ ] CTA presente, alinhado ao tipo de agendamento
[ ] Cidade e estado naturais no texto
[ ] 10 técnicas AEO aplicadas em cada descrição
[ ] American English verificado
[ ] Layout definido para cada card (L1, L2 ou L3)
[ ] Título dentro do limite de caracteres do seu layout
[ ] Palavra âncora nunca a primeira nem a última
[ ] Campo evidencia escrito para cada card (se não sai, a cena está errada)
[ ] Numeração #1 a #N idêntica nos 4 arquivos
[ ] descricoes.txt com o nome exato, sem prefixo
[ ] cards.json com o file de cada card no padrão cards/{n}_{slug}.png
```

---

## REGRAS DE QUALIDADE

### Regra 0, DADOS NÃO CONFIRMADOS (inviolável)

Nunca inventar preço, desconto, prazo, taxa, percentual, estatística ou qualquer dado
quantitativo não fornecido pelo cliente ou verificado em fonte oficial primária.

| Tipo | Origem aceita | Origem recusada |
|---|---|---|
| Preço, faixa de preço | cliente confirmou | memória do modelo, agregadores |
| Promoção, desconto | cliente confirmou na coleta | inventado para gerar urgência |
| Prazo, timeline | cliente confirmou ou lei citada | "most projects" sem origem |
| Estatística | fonte oficial citada no texto | "studies show" sem fonte |
| Logo, brand mark | nunca gerar | nenhuma exceção |

Na dúvida, omitir o número e usar linguagem qualitativa.

### Regra 0.1, ESCOPO DE SERVIÇO (inviolável)

Nunca anunciar serviço que a empresa não presta. Antes de gerar, cruzar cada serviço
citado com o site do cliente e o master brief. Serviço não encontrado trava a geração até
confirmação explícita do usuário. Anunciar serviço inexistente na ficha do Google é o pior
erro possível: gera cliente frustrado no balcão e review negativo.

### Regra 1, TRAVESSÕES PROIBIDOS (inviolável)

Nenhum travessão (—) ou en-dash (–) em nenhum texto de saída.

| Contexto | Substituição |
|---|---|
| conecta duas orações independentes | ponto e nova frase |
| introduz lista ou explicação | dois pontos |
| equivale a "but", "and", "however" | vírgula e conjunção |
| isola trecho entre dois travessões | parênteses |
| pausa antes de conclusão | vírgula |

O separador Markdown `---` (três hífens) NÃO é travessão e deve ser usado entre cards.

### Regra 2, URLs PROIBIDAS no corpo do post (inviolável)

Remover URL, domínio e endereço web. O CTA permanece, só o endereço sai.

### Regra 3, AMERICAN ENGLISH

Spelling americano (color, organize, center), pontuação dentro das aspas, vocabulário
americano (apartment, elevator, schedule), frases curtas.

### Regra 4, SOURCE CITATION NOMINAL

| Tipo de fato | Forma de citar |
|---|---|
| lei estadual ou federal | "the Affordable Homes Act", "M.G.L. Chapter 40A" |
| programa governamental | "the MassHousing ADU loan program" |
| estatística oficial | "the U.S. Census Bureau reports" |
| certificação | "OSHA 30 certification" |

### Regras do Google (invioláveis)

Sem hashtag, sem URL, sem telefone, email ou endereço no corpo, sem superlativo sem prova.
Urgência e escassez só se forem reais e confirmadas na coleta.

### Técnica Trial Close (Russell Brunson)

1 a 2 perguntas retóricas cuja resposta implícita é sim. Nunca escrever "yes".
Fórmulas: "Is [situação que ressoa com a dor]?", "Have you ever [experiência de
insegurança]?", "When you think about [resultado desejado], does [insight] feel right?"

### Framework Rafael Kiso

Pilares: atenção (hook), retenção (conteúdo), interação (CTA).
Hooks por objetivo: alcance = pergunta, engajamento = WOW, autoridade = declaração,
curiosidade = lista.

---

## HANDOFF

- Entrada: `gbp-brief-template` (master-brief.md)
- Saída: `metricool-gbp-scheduler` (agendamento) ou `gbp-direto-axel` (API + GitHub Actions)
- Ofertas com desconto e cupom não são desta skill: use `gbp-offer`
