---
name: gpt-image2-ratos
description: Gera imagens via gpt-image-2 (OpenAI) usando OAuth do plano ChatGPT do user — sem API key, sem custo direto. Lê ~/.codex/auth.json (login feito uma vez via Codex CLI) e dispara um proxy local openai-oauth que roteia pelo backend Codex. Suporta text-to-image e image-edit (até 16 imagens de referência), pelo script scripts/gen.py. Setup conversacional do estilo a cada uso. Latência 15-60s por imagem. Use quando o user paga ChatGPT Plus/Pro e não quer cobrar API. Pra iteração rápida ou usuários sem plano pago, usar image-gen-ratos (FAL) ou nanobanana-ratos (Gemini).
---

# gpt-image2-ratos

Skill de geração de imagens via **gpt-image-2** usando **OAuth do plano ChatGPT do user**. Sem API key, sem custo direto — queima limite do plano.

Pra usuários que pagam ChatGPT Plus/Pro/Business/Enterprise. Pra usuários sem plano, redirecionar pra [`/image-gen-ratos`](https://github.com/duduesh/image-gen-ratos) (FAL) ou [`/nanobanana-ratos`](https://github.com/duduesh/nanobanana-ratos) (Gemini).

## Aviso de latência (importante)

Antes de gerar, deixar claro pro user que cada imagem leva **15-60 segundos** (medido em 2026-10-28 com a chamada direta à Images API; o caminho antigo pela Responses API levava 60-180s e hoje não funciona mais).

Se o user quer 5+ variações pra escolher, sugerir usar `image-gen-ratos` (FAL) em vez disso. Aqui a skill brilha quando é "1 imagem boa final".

## Setup (primeira vez)

A skill **não tem .env**. Toda a auth vem do `~/.codex/auth.json` que o Codex CLI cria. O fluxo de setup é:

### 1. Verificar pré-requisitos

```bash
test -f ~/.codex/auth.json && echo "OK_AUTH" || echo "NO_AUTH"
which node npx && node --version
which python3
```

### 2. Se `~/.codex/auth.json` NÃO existe

Mostrar ao user:

> Pra usar essa skill tu precisa logar no Codex CLI uma vez (vai abrir o browser). Roda isso no terminal e me avisa quando terminar:
>
> ```bash
> npx @openai/codex login
> ```
>
> Depois disso o token fica salvo em `~/.codex/auth.json` e dura meses. Tu não precisa logar de novo.
>
> Se tu não tem plano ChatGPT pago, essa skill não funciona. Usa `/image-gen-ratos` (FAL, $0.06/imagem) ou `/nanobanana-ratos` (Gemini, grátis) em vez disso.

### 3. Se `~/.codex/auth.json` JÁ existe

Seguir direto pro fluxo de geração. Não precisa de setup adicional.

## Estilo visual (conversacional, NÃO hardcoded)

Igual a `image-gen-ratos`. A skill **não força** nenhum estilo. Cada projeto/marca/canal tem o seu.

No início de cada sessão (a primeira vez que o user pedir imagem na conversa atual), perguntar:

> Como tu quer o estilo? 4 caminhos:
>
> 1. **Livre** — descreve em palavras
> 2. **Brand guide** — cola aqui o teu DNA visual ou aponta pra um arquivo
> 3. **Usar exemplo** — tem exemplos em `~/.claude/skills/gpt-image2-ratos/examples/`
> 4. **Sem estilo** — gera puro, sem calibração

Aplicar o estilo escolhido como contexto/prefixo no prompt em inglês. Não perguntar isso a cada imagem da mesma sessão — só na primeira.

## Modos de operação

### Modo direto

User cola um prompt pronto em inglês. Claude só roda.

### Modo assistido (default quando user só passa tema)

User dá um tema curto. Claude:

1. Se ainda não definiu estilo nesta sessão, pergunta
2. Sugere **3 conceitos distintos** em 2-3 linhas cada
3. Pergunta qual vai
4. Quando user escolher: escreve o prompt em **inglês** com detalhes (lighting, câmera, composição, etc)
5. Roda
6. Mostra

## Aspect ratio e quality

| Aspect | Width x Height | Pra quê |
|---|---|---|
| `1:1` (default) | 1024x1024 | Feed quadrado |
| `4:5` | 1024x1280 | Feed vertical |
| `9:16` | 1024x1792 | Stories, Reels, Shorts |
| `16:9` | 1792x1024 | Thumbnail YouTube, landscape |

> **Atenção (2026-10-28):** pelo proxy, o `size` pedido é **ignorado**: a imagem volta no formato que o modelo escolher
> (ex.: pedido 1536x1024 voltou 1157x1360; pedido 1024x1024 voltou 1374x1145). Descreva o enquadramento no prompt
> ("wide landscape composition", "vertical portrait framing") e recorte depois se precisar de proporção exata.

**Quality** — afeta latência mais que custo (que é flat dentro do limite do plano):

| Quality | Latência medida | Quando usar |
|---|---|---|
| `low` | ~15s | Rascunho |
| `medium` (default) | ~20-40s | Produção padrão |
| `high` | ~20-60s | Final final |

## Comando (text-to-image e image edit)

Tudo passa pelo script `scripts/gen.py` da skill. Ele sobe o proxy `openai-oauth` na porta 10531 se
ainda não estiver no ar, chama a **Images API** direto com o modelo `gpt-image-2` e salva o PNG.

```bash
SKILL=~/.claude/skills/gpt-image2-ratos
OUT_DIR="${OUT_DIR:-/tmp/gpt-image2-out}"; mkdir -p "$OUT_DIR"

# prompt em arquivo (evita problema de aspas/quebras no shell)
cat > "$OUT_DIR/prompt.txt" <<'EOF'
PROMPT_AQUI
EOF

# text-to-image  ->  POST /v1/images/generations
python3 "$SKILL/scripts/gen.py" "$OUT_DIR/imagem.png" "$OUT_DIR/prompt.txt" --quality medium

# image edit com referências (logo, produto, foto)  ->  POST /v1/images/edits (multipart, image[])
python3 "$SKILL/scripts/gen.py" "$OUT_DIR/imagem.png" "$OUT_DIR/prompt.txt" --quality high \
  --ref /caminho/logo.png /caminho/outra-ref.png
```

- As referências são reduzidas para 1024 px no lado maior antes do envio (pedido leve, sem perda visível).
- Até 16 referências por imagem.
- **Não matar o proxy** ao final. Deixa rodando pra reusar nas próximas imagens da sessão.
  Pra parar manualmente: `lsof -ti:10531 | xargs kill`.

### Por que não usar mais a Responses API (histórico, 2026-10-28)

A versão anterior desta skill mandava `POST /v1/responses` com `model: gpt-5.4-mini` e a tool
`image_generation`. Isso quebrou:
1. `gpt-5.4-mini` → `400 model_not_found` ("not supported when using Codex with a ChatGPT account").
   Os modelos aceitos aparecem em `curl -s http://127.0.0.1:10531/v1/models` (inclui `gpt-image-2`).
2. Mesmo com um modelo aceito, o proxy **descarta a tool** (`tools: []` na resposta): `tool_choice: required`
   dá 400 e `auto` devolve só texto vazio, sem imagem.

A chamada direta à Images API com `model: gpt-image-2` funciona nos dois modos e é mais rápida.

### Logo e marca em mockups

Pra mockup com logo do cliente, mande o logo **como referência** (`--ref`) e descreva no prompt as formas
exatas ("the monogram M inside a thin double-line oval, then the word ..."), mais
"Reproduce the logo EXACTLY... do not redraw or restyle any letter". Testado: o gpt-image-2 manteve o logo fiel
em placa, papelaria, sacola, frascos, bordado e cartão. Sempre amplie a imagem e confira letras e números
(telefone, endereço) antes de entregar. Nunca gere o **arquivo do logo** em si por IA: logo é vetor.

## Princípios pra escrever o prompt

1. **Em inglês.** O modelo entende PT mas responde melhor a direção técnica em EN. Texto literal na imagem pode ser em PT.
2. **Texto em quotes.** Pra renderizar verbatim: `reads "[texto em português]"`. ~99% accuracy.
3. **Composição, não intenção.** "Medium shot, subject centered, banker lamp backlighting" > "dramatic portrait".
4. **Listar negativos.** "No emojis, no gradients, no stock photo aesthetic".
5. **Specificity vence.** "Space-black MacBook Pro 16-inch M3" > "a laptop".
6. **Referências cinematográficas (se o estilo pedir).** "In the visual style of Severance office scenes".

## Pós-geração

Mostrar a imagem ao user. Por causa da latência, perguntar **antes** de fazer outra:
- Aprovou? → pergunta onde salvar/publicar
- Quer variação? → ajusta 1 detalhe e roda de novo (avisa que vai levar mais 1-3 min)
- Quer mesma ideia em outro aspect/quality? → rerodar

Não gerar 3 variações em paralelo sem perguntar — cada uma queima quota Codex do plano dele.

## Troubleshooting

**`~/.codex/auth.json` não existe**
User não logou no Codex CLI. Mostrar: `npx @openai/codex login`.

**Proxy não sobe (timeout em 30s)**
Ver `$OUT_DIR/proxy.log`. Causas comuns:
- Porta 10531 ocupada por outro processo: `lsof -i :10531` e matar
- Rede lenta no primeiro download do `openai-oauth` (npx baixa antes de rodar)
- Token expirado e refresh falhou: rodar `npx @openai/codex login` de novo

**`401` ou `403` do proxy**
Token OAuth expirou ou foi revogado. User precisa relogar: `npx @openai/codex login`.

**`429` do proxy**
Limite Codex do plano ChatGPT esgotado. Esperar reset (geralmente a cada 5h).

**Imagem não veio (`sem imagem na resposta`)**
Modelo recusou a request (moderation, prompt ambíguo). Ler a resposta que o script imprime e reescrever o prompt.

**`400 model_not_found` ou resposta só com texto**
Algo está chamando a Responses API antiga. Usar `scripts/gen.py` (Images API com `gpt-image-2`).

**Imagem veio em outra proporção**
Normal: o proxy ignora `size`. Pedir o enquadramento no prompt e recortar depois.

**Latência muito maior que 60s**
Status do plano ChatGPT pode estar com fila. Verificar [status.openai.com](https://status.openai.com).

**Imagem em PT com acentos quebrados**
Encurtar a string. Confirmar que tá em quotes: `reads "texto"`.

## Custos reais (atenção)

A skill é "free" no sentido de não cobrar API extra, mas **queima limite do plano ChatGPT**. Por doc oficial da OpenAI, image generation consome limite Codex **3-5x mais rápido** que turn de texto.

Avisar o user no setup:

> Heads up: cada imagem aqui usa parte da tua quota Codex do plano ChatGPT. Se tu também usa Codex CLI pra coding, isso compete pelo mesmo limite. No Plus ($20/mês), tu provavelmente consegue gerar ~6-30 imagens medium em cada janela de 5h, mas isso vai depender do uso normal do Codex.

## Referências

- Exemplos de estilo: `~/.claude/skills/gpt-image2-ratos/examples/`
- [Pacote openai-oauth (proxy local)](https://github.com/EvanZhouDev/openai-oauth)
- [Codex CLI Authentication (OpenAI)](https://developers.openai.com/codex/auth)
- [Codex CLI Features (image generation)](https://developers.openai.com/codex/cli/features)
- Skill complementar (FAL, paga): `/image-gen-ratos`
- Skill complementar (Gemini, grátis): `/nanobanana-ratos`
