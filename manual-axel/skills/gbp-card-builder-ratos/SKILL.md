---
name: gbp-card-builder-ratos
description: "Constrói cards/imagens para posts do Google Business Profile e redes sociais a partir de prompts + textos de título. Aplica um template fixo e profissional (título grande SEMPRE no topo, scrim de contraste garantido, fonte e cores da marca do cliente, palavra-âncora em destaque) sobre fotos geradas pela skill gpt-image2-ratos — usando fotos REAIS do cliente como referência quando disponíveis (carros, equipe, obras, produtos, ambientes). Use SEMPRE que mencionar: criar card GBP, montar imagem de post, card mensal, overlay de texto na imagem, aplicar identidade visual na imagem, thumbnail de post, 30 cards, imagem com título, compor card com a marca, gerar imagens de postagem. NÃO gera o texto/copy (isso é a gbp-social-content) nem é o motor de imagem cru (isso é a gpt-image2-ratos) — esta skill é a CAMADA DE MONTAGEM que junta os dois e aplica a marca."
---

# GBP Card Builder — Axel SEO (Ratos)

Camada de **montagem de cards** para Google Business Profile / redes sociais.
Pega a foto crua (gerada pela `gpt-image2-ratos`) e aplica o **template da marca**:
título grande no topo, scrim de contraste, fonte e cores do cliente, âncora em destaque.

Funciona para **qualquer cliente** — o que muda é o `brand.json` (cores, fontes, site) e as
**fotos reais** que o cliente tenha. O template de design é fixo e reaproveitável.

> Esta skill é a **3ª camada** de um fluxo de 3:
> 1. `gbp-social-content` → textos (título do card + posição + prompt da imagem + descrição)
> 2. `gpt-image2-ratos` → motor de imagem (gera a foto crua via OAuth ChatGPT)
> 3. **`gbp-card-builder-ratos` (esta)** → junta tudo e aplica a marca

---

## Regras FIXAS do template (não mudam entre clientes)

Descobertas e validadas em produção. Valem para todos os cards:

1. **Tamanho:** 1200×900 px (4:3) — formato de post GBP.
2. **Título SEMPRE no topo** (top-left ou top-right). NUNCA embaixo (o post corta a parte de baixo) nem no centro (cobre a imagem).
3. **Título grande** (Poppins Black ou a fonte da marca, ~126px auto-ajustável à largura) — chama atenção como thumbnail.
4. **Contraste garantido:** scrim da cor principal da marca com bordas borradas (Gaussian blur) que cobre TODO o bloco de texto e sangra para o canto. Nunca deixar texto "solto" sobre a foto.
5. **Palavra-âncora** em destaque (cor de acento da marca); resto do título em off-white.
6. **Texto composto via Pillow** com a **fonte real da marca** — NUNCA deixar a IA "desenhar" o texto (evita typo, corte e fonte errada).
7. **Pouco texto:** 4–7 palavras, 2–3 linhas. É headline, não parágrafo.
8. **2 estilos disponíveis:**
   - **B — Degradê (padrão):** scrim suave que sangra pro canto. Mais elegante.
   - **C — Painel sólido:** caixa arredondada atrás do texto. Contraste máximo.
   - Decisão automática: mede o brilho do canto; se muito claro, usa painel.

---

## O que muda por cliente (INPUTS)

### 1. `brand.json` — a identidade visual (o "feed do designer")

Cada cliente tem o seu. Modelo em `brand-template.json`. Campos:

```json
{
  "cliente": "Nome da Empresa",
  "cor_principal": "#1F2E35",   // scrim / fundo do texto (geralmente a cor escura da marca)
  "cor_acento":   "#C9A25C",    // palavra-âncora em destaque
  "cor_texto":    "#F5F3EE",    // texto normal (off-white)
  "fonte_titulo": "/caminho/Poppins-Black.ttf",
  "site": "https://...",        // opcional — dá pra extrair cores se faltar a paleta
  "assets_dir": "/caminho/fotos-reais-do-cliente",  // opcional (ver abaixo)
  "saida_dir": "/caminho/Postagens do mês/cards"
}
```

Se o cliente não tem manual de marca: pedir o **site** e extrair as cores dele, OU
amostrar as cores dos logos (Pillow). Sempre confirmar com o usuário.

### 2. Fotos REAIS do cliente (assets) — usar quando existirem

**Muitos clientes têm material real que deixa o card muito melhor que uma foto 100% IA:**
carros da empresa, fotos da equipe, ambientes internos, obras sendo executadas,
produtos, acessórios, antes/depois reais, etc.

A `gpt-image2-ratos` aceita **imagem de referência** (modo image-edit). Então:
- Se o cliente tem assets, a skill **usa a foto real como base** e a IA só ajusta
  enquadramento/luz/limpeza, mantendo o produto/pessoa/ambiente reais.
- Se não tem, gera 100% via prompt (text-to-image).

---

## Fluxo conversacional (SEMPRE perguntar antes de gerar)

Na primeira vez que o usuário pedir cards de um cliente, **perguntar**:

1. **Marca:** "Tem o brand.json / manual de identidade? (cores, fontes) Ou me passa o site pra eu extrair?"
2. **Assets reais:** "Esse cliente tem **fotos reais** que devem entrar nos cards? (ex: carros, equipe, ambientes internos, obras em execução, produtos, acessórios). Se sim, me aponta a pasta — uso como referência. Se não, gero tudo por prompt."
3. **Quais cards usam quais assets:** quando houver fotos reais, confirmar **quais cards** devem usar referência real e quais podem ser 100% IA.
4. **Conteúdo:** "Já tem o output da `gbp-social-content` (títulos + prompts + descrições)? Me aponta o arquivo."

Só depois de ter (marca + decisão de assets + conteúdo) → gerar 1 card de teste,
validar com o usuário, e então o lote.

---

## Como rodar (scripts)

Todos em `scripts/`. Caminhos sempre absolutos.

### 1. Preparar o `cards.json` (manifesto do mês)
A partir do output da `gbp-social-content` (.md), gerar um manifesto:
```bash
python3 scripts/parse_content.py --md "/caminho/conteudo-do-mes.md" --out cards.json
```
Cada card no `cards.json`: número, linhas do título, palavra-âncora, lado (left/right),
prompt da imagem, e (opcional) `refs` = lista de fotos reais a usar como referência.

### 2. Gerar + compor o lote (resumível)
```bash
python3 scripts/batch.py --brand brand.json --cards cards.json --range 1-15
```
- Gera a foto (com referência real se o card tiver `refs`), recorta 1200×900,
  aplica o template e salva em `saida_dir`.
- **Resumível:** pula cards já prontos. Se a cota do ChatGPT estourar (429), para limpo.
- Por causa da cota do ChatGPT Plus (~6–30 imgs / 5h), rodar em 2 lotes: `1-15`, depois `16-30`.

### 3. Mosaico de revisão
```bash
python3 scripts/mosaic.py --dir "/caminho/cards" --out contact-sheet.png
```

> **Latência:** cada imagem leva 60–180s (overhead da gpt-image2-ratos). 15 cards ≈ 20–35 min.

---

## Checklist por cliente / mês

```
[ ] brand.json preenchido (cores, fonte, saida_dir)
[ ] Perguntado sobre fotos reais (assets_dir) e quais cards usam referência
[ ] Conteúdo da gbp-social-content disponível
[ ] parse_content.py -> cards.json (revisar títulos/âncoras)
[ ] Gerar 1 card de teste -> validar com o usuário (cor, fonte, contraste, título no topo)
[ ] Lote 1-15 -> revisar mosaico
[ ] (após ~5h de cota) Lote 16-30 -> revisar mosaico
[ ] Entregar cards na pasta do cliente
[ ] Próxima fase: publicação (skill/scripts de postagem via API + GitHub Actions)
```

---

## Dependências

- `gpt-image2-ratos` instalada e logada (`~/.codex/auth.json`) — é o motor de imagem.
- Python 3.9+ com Pillow (`pip3 install Pillow`).
- Node/npx (a gpt-image2-ratos sobe o proxy openai-oauth).

## Caso de referência

`examples/kadosh-brand.json` — Kadosh Flooring Store (Orlando), 30 cards/mês,
primeiro cliente que validou este template. Cores #1F2E35 / #C9A25C, fonte Poppins Black.
