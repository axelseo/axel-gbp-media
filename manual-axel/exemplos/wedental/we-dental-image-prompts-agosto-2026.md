# PROMPTS DE IMAGEM, We Dental, Agosto/2026

**Cliente:** We Dental (Boca Raton, Florida)
**Total de cards:** 31
**Formato final:** 1200x900 px, 4:3 horizontal
**Paleta da marca:** principal `#3C4D32` | acento `#92A67D` | texto `#FFFFFF`
**Paleta permitida na foto:** warm white, soft sage green, sand beige, pale linen, muted charcoal
**Fonte:** Barlow ExtraBold (ou Poppins Black como equivalente)

---

## COMO USAR

1. Cole **um prompt por vez** na LLM de imagem (GPT Image, Gemini, Midjourney v7 ou similar).
2. Peca sempre **landscape 4:3**.
3. Salve cada resultado em `cards/` com o nome exato indicado no card.
4. Rode o checklist de aceite antes de salvar. Se falhar, use o prompt de correcao
   correspondente. **Nunca reescreva o prompt inteiro**, isso gasta cota e muda a foto.

---

## CHECKLIST DE ACEITE (rodar em todo card)

```
[ ] texto escrito corretamente, sem letra trocada nem palavra inventada
[ ] apenas as linhas do titulo, nenhum texto extra em lugar nenhum
[ ] so a palavra ancora na cor de acento
[ ] rosto, cabeca e maos fora da area do texto
[ ] zona do texto limpa, sem detalhe competindo
[ ] degrade sem borda dura, sem caixa, sem faixa
[ ] ninguem cortado pela borda, nenhuma meia face
[ ] nenhum logo, marca, fachada ou uniforme com texto
[ ] cores da marca so no degrade e no texto
[ ] proporcao 4:3
```

---

## PROMPTS DE CORRECAO

**ROSTO SUBIU / TEXTO ENCOSTOU**
```
Keep everything identical: same scene, same subject, same light, same
headline, same colors. Only recompose: move the subject so the entire
head and face sit clearly outside the headline area. The text zone must
be completely empty. The headline must not touch the face, head or
hands.
```

**DESENHOU CAIXA OU FAIXA SOLIDA**
```
Keep everything identical. Only change the background treatment: remove
the solid panel, rectangle and any hard edge. Replace it with a smooth
gradient wash, dense at the edge and dissolving completely into the
photograph, with no visible border anywhere.
```

**ERROU O TEXTO OU INVENTOU PALAVRA**
```
Keep everything identical. Only fix the text. The image must contain
exactly these lines and no other words:
{COLE AS LINHAS DO CARD}
Every word in #FFFFFF except "{ANCORA}", which is #92A67D.
Remove any other letter, word, number or mark from the image.
```

**CORTOU ALGUEM NA BORDA**
```
Keep everything identical. Only recompose so that no person, limb or
hand is cut by the frame edge. Show complete hands with the full
gesture, and no half faces.
```

---

## CARDS


---

### Card 1, One Lost Tooth Changes A Lot, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/1_one-lost-tooth-changes-a-lot.png`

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
Line 1: One Lost Tooth
Line 2: Changes A Lot

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Lost",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Clean minimal still life of a single titanium dental implant model resting on soft neutral linen, warm directional side light, shallow depth of field.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 2, What Real Veneers Look Like, layout L2
**Pilar:** Porcelain Veneers | **Keyword:** porcelain veneers Boca Raton
**Salvar como:** `cards/2_what-real-veneers-look-like.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: What Real
Line 2: Veneers
Line 3: Look Like

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Veneers", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Close up portrait of a woman with a natural even smile, looking toward the left of the frame, warm Florida window light, soft skin texture, no makeup heaviness.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 3, Teeth That Stay In All Day, layout L1
**Pilar:** Dental Implants | **Keyword:** full mouth dental implants
**Salvar como:** `cards/3_teeth-that-stay-in-all-day.png`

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
Line 1: Teeth That Stay
Line 2: In All Day

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Stay",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Two friends in their sixties laughing together at a bright outdoor table, natural summer light, candid moment, both fully in frame in the lower half.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 4, Why A Dentist For Botox, layout L2
**Pilar:** We Glow | **Keyword:** dental botox Boca Raton
**Salvar como:** `cards/4_why-a-dentist-for-botox.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: Why A
Line 2: Dentist
Line 3: For Botox

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Dentist", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Calm spa clinical portrait of a woman resting, eyes softly closed, face turned toward the left of the frame, soft diffused light, dewy natural skin.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 5, Veneers Or Bonding For You, layout L1
**Pilar:** Porcelain Veneers | **Keyword:** cosmetic dentist Boca Raton
**Salvar como:** `cards/5_veneers-or-bonding-for-you.png`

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
Line 1: Veneers Or
Line 2: Bonding For You

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Bonding",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Side by side macro of two front teeth on a neutral surface, one slightly chipped and one refined, soft studio light, no clinical coldness.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 6, Implant Or Bridge For You, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/6_implant-or-bridge-for-you.png`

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
Line 1: Implant Or
Line 2: Bridge For You

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Bridge",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Minimal still life on a warm neutral surface showing a single implant model beside a three unit bridge model, soft directional light, generous empty space above.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 7, A Cracked Tooth Will Not Heal, layout L1
**Pilar:** Full Mouth Rehabilitation | **Keyword:** dental crowns Boca Raton
**Salvar como:** `cards/7_a-cracked-tooth-will-not-heal.png`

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
Line 1: A Cracked Tooth
Line 2: Will Not Heal

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Tooth",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Clean macro of a single ceramic dental crown resting on a neutral matte surface, warm side light catching the glaze, soft shadow, generous empty space above.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 8, A Makeover Is A Real Plan, layout L1
**Pilar:** Porcelain Veneers | **Keyword:** smile makeover Boca Raton
**Salvar como:** `cards/8_a-makeover-is-a-real-plan.png`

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
Line 1: A Makeover Is
Line 2: A Real Plan

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Real",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Airy flat lay on a pale linen surface with a hand mirror, a folded soft towel and a sprig of eucalyptus, morning light, calm and uncluttered, wide clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 9, Implant Wait Is Healing Time, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/9_implant-wait-is-healing-time.png`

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
Line 1: Implant Wait
Line 2: Is Healing Time

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Healing",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Abstract minimal composition of three smooth stones of increasing size on a warm neutral surface, soft long shadows, calm editorial styling, clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 10, Botox That Softens Not Frozen, layout L3
**Pilar:** We Glow | **Keyword:** botox dentist Boca Raton
**Salvar como:** `cards/10_botox-that-softens-not-frozen.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

=== LAYOUT: RIGHT COLUMN (mandatory, highest priority) ===
The photographic subject occupies the LEFT two thirds of the frame,
positioned left of center. The RIGHT third of the frame is a plain,
uninterrupted, low-detail surface with no subject, no face, no hands
and no high-contrast detail. The subject faces and looks toward the
RIGHT, into the frame.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit inside the left two thirds, REFRAME the shot:
pull the camera back or shift the framing until the right third is
completely clear. A clear right third takes priority over how tightly
the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: Botox That
Line 2: Softens
Line 3: Not Frozen

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, RIGHT aligned,
vertically centered in the right column, ending about 7% from the right
edge.
Color #FFFFFF for every word EXCEPT "Softens", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, right aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the RIGHT edge of the frame. Dense
and nearly opaque at the right edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Natural soft focus portrait of a woman mid expression, gentle real smile lines visible, face turned toward the right of the frame, warm diffused light.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 11, Designed Around Your Face, layout L2
**Pilar:** Porcelain Veneers | **Keyword:** cosmetic dentist Boca Raton
**Salvar como:** `cards/11_designed-around-your-face.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: Designed
Line 2: Around
Line 3: Your Face

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Around", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Dentist and patient seated together reviewing a smile mockup on a tablet, both fully in frame on the right side, warm office light, genuine collaborative moment.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 12, Some Implants Start With Bone, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/12_some-implants-start-with-bone.png`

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
Line 1: Some Implants
Line 2: Start With Bone

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Start",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Premium minimalist macro of a small ceramic dish holding fine granular bone graft material on a warm neutral surface, soft light, clinical but calm, clear space above.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 13, Crown Or Bridge What Each Does, layout L1
**Pilar:** Full Mouth Rehabilitation | **Keyword:** dental crowns Boca Raton
**Salvar como:** `cards/13_crown-or-bridge-what-each-does.png`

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
Line 1: Crown Or Bridge
Line 2: What Each Does

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Bridge",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Two dental restoration models on a warm neutral surface, a single crown on the left and a three unit bridge on the right, soft studio light, wide clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 14, Do Veneers Ruin Your Real Teeth, layout L2
**Pilar:** Porcelain Veneers | **Keyword:** porcelain veneers Boca Raton
**Salvar como:** `cards/14_do-veneers-ruin-your-real-teeth.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: Do Veneers
Line 2: Ruin Your
Line 3: Real Teeth

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Ruin", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Detailed macro of a single healthy natural front tooth on a soft neutral background, vertical framing on the right side, delicate light showing enamel translucency.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 15, Too Old For Dental Implants, layout L3
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/15_too-old-for-dental-implants.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

=== LAYOUT: RIGHT COLUMN (mandatory, highest priority) ===
The photographic subject occupies the LEFT two thirds of the frame,
positioned left of center. The RIGHT third of the frame is a plain,
uninterrupted, low-detail surface with no subject, no face, no hands
and no high-contrast detail. The subject faces and looks toward the
RIGHT, into the frame.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit inside the left two thirds, REFRAME the shot:
pull the camera back or shift the framing until the right third is
completely clear. A clear right third takes priority over how tightly
the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: Too Old
Line 2: For Dental
Line 3: Implants

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, RIGHT aligned,
vertically centered in the right column, ending about 7% from the right
edge.
Color #FFFFFF for every word EXCEPT "Old", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, right aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the RIGHT edge of the frame. Dense
and nearly opaque at the right edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Warm portrait of an active man in his seventies smiling naturally outdoors, positioned on the left two thirds, looking toward the right of the frame, golden afternoon light.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 16, Aesthetics With A Clinical Eye, layout L1
**Pilar:** We Glow | **Keyword:** facial aesthetics Boca Raton
**Salvar como:** `cards/16_aesthetics-with-a-clinical-eye.png`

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
Line 1: Aesthetics With
Line 2: A Clinical Eye

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Clinical",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Serene spa clinical still life on a pale surface with a folded white linen towel, a small glass dropper bottle without any label and a single white orchid stem, soft morning light.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 17, Eat Laugh And Live Normally, layout L1
**Pilar:** Porcelain Veneers | **Keyword:** porcelain veneers Boca Raton
**Salvar como:** `cards/17_eat-laugh-and-live-normally.png`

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
Line 1: Eat Laugh And
Line 2: Live Normally

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Laugh",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Woman laughing at a sunlit outdoor table with a plate of fresh fruit in front of her, candid unposed moment, both hands visible, framed in the lower half.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 18, Chew Without Thinking Twice, layout L1
**Pilar:** Dental Implants | **Keyword:** full mouth dental implants
**Salvar como:** `cards/18_chew-without-thinking-twice.png`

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
Line 1: Chew Without
Line 2: Thinking Twice

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Without",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Warm candid scene of a family dinner table from a low angle, hands passing a bowl of salad, soft evening light, plenty of clear space in the upper third.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 19, Many Problems One Real Plan, layout L1
**Pilar:** Full Mouth Rehabilitation | **Keyword:** full mouth reconstruction Boca Raton
**Salvar como:** `cards/19_many-problems-one-real-plan.png`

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
Line 1: Many Problems
Line 2: One Real Plan

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "One",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Overhead flat lay of a neat clinical tray on a warm neutral surface holding a dental mirror, a small mirror handle and a study model, calm styling, wide clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 20, Whiten First Then Veneers, layout L1
**Pilar:** Porcelain Veneers | **Keyword:** teeth whitening Boca Raton
**Salvar como:** `cards/20_whiten-first-then-veneers.png`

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
Line 1: Whiten First
Line 2: Then Veneers

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Then",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Clean flat lay on a pale neutral surface with a professional whitening tray beside a ceramic shade tab set, soft even studio light, generous clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 21, Implants That Blend Right In, layout L2
**Pilar:** Dental Implants | **Keyword:** cosmetic implant dentist Boca Raton
**Salvar como:** `cards/21_implants-that-blend-right-in.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: Implants
Line 2: That Blend
Line 3: Right In

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Blend", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Very close macro of a natural even smile with healthy gums, framed on the right two thirds, subject turned toward the left, soft warm light showing enamel texture.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 22, Keep Your Real Expression, layout L3
**Pilar:** We Glow | **Keyword:** dental botox Boca Raton
**Salvar como:** `cards/22_keep-your-real-expression.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

=== LAYOUT: RIGHT COLUMN (mandatory, highest priority) ===
The photographic subject occupies the LEFT two thirds of the frame,
positioned left of center. The RIGHT third of the frame is a plain,
uninterrupted, low-detail surface with no subject, no face, no hands
and no high-contrast detail. The subject faces and looks toward the
RIGHT, into the frame.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit inside the left two thirds, REFRAME the shot:
pull the camera back or shift the framing until the right third is
completely clear. A clear right third takes priority over how tightly
the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: Keep Your
Line 2: Real
Line 3: Expression

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, RIGHT aligned,
vertically centered in the right column, ending about 7% from the right
edge.
Color #FFFFFF for every word EXCEPT "Real", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, right aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the RIGHT edge of the frame. Dense
and nearly opaque at the right edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Natural expressive portrait of a woman smiling genuinely, positioned on the left two thirds, looking toward the right, warm window light, visible authentic skin texture.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 23, Your Gum Line Matters Too, layout L1
**Pilar:** Porcelain Veneers | **Keyword:** gum contouring Boca Raton
**Salvar como:** `cards/23_your-gum-line-matters-too.png`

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
Line 1: Your Gum Line
Line 2: Matters Too

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Line",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Elegant macro of a smile focused on the gum line and tooth proportions, horizontal framing, soft even light, clean neutral background, clear space in the upper third.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 24, How To Care For An Implant, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/24_how-to-care-for-an-implant.png`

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
Line 1: How To Care
Line 2: For An Implant

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Care",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Simple flat lay on a warm neutral surface with a toothbrush, a small interdental brush and a coil of floss, soft morning light, uncluttered, wide clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 25, When Old Crowns Stop Matching, layout L1
**Pilar:** Full Mouth Rehabilitation | **Keyword:** dental crowns Boca Raton
**Salvar como:** `cards/25_when-old-crowns-stop-matching.png`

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
Line 1: When Old Crowns
Line 2: Stop Matching

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Crowns",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Macro still life of two ceramic crowns side by side on a neutral surface, one noticeably duller and grayer than the other, soft raking light revealing the difference.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 26, The Frame Around Your Smile, layout L2
**Pilar:** We Glow | **Keyword:** facial aesthetics Boca Raton
**Salvar como:** `cards/26_the-frame-around-your-smile.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: The Frame
Line 2: Around
Line 3: Your Smile

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Around", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Soft glowing portrait of a woman with healthy dewy skin and a calm natural smile, positioned on the right two thirds, looking toward the left, gentle diffused light.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 27, The Day It Stops Slipping, layout L1
**Pilar:** Dental Implants | **Keyword:** full mouth dental implants
**Salvar como:** `cards/27_the-day-it-stops-slipping.png`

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
Line 1: The Day It
Line 2: Stops Slipping

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Stops",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Candid warm scene of two people talking closely over coffee at a bright table, relaxed body language, both fully in frame in the lower half, soft natural light.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 28, The Smile You Keep Hiding, layout L3
**Pilar:** Porcelain Veneers | **Keyword:** cosmetic dentist Boca Raton
**Salvar como:** `cards/28_the-smile-you-keep-hiding.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

=== LAYOUT: RIGHT COLUMN (mandatory, highest priority) ===
The photographic subject occupies the LEFT two thirds of the frame,
positioned left of center. The RIGHT third of the frame is a plain,
uninterrupted, low-detail surface with no subject, no face, no hands
and no high-contrast detail. The subject faces and looks toward the
RIGHT, into the frame.
The headline must NEVER overlap a face, a head, or hands.
If the subject cannot fit inside the left two thirds, REFRAME the shot:
pull the camera back or shift the framing until the right third is
completely clear. A clear right third takes priority over how tightly
the subject is framed.

=== HEADLINE (render exactly, no other words anywhere) ===
Line 1: The Smile
Line 2: You Keep
Line 3: Hiding

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, RIGHT aligned,
vertically centered in the right column, ending about 7% from the right
edge.
Color #FFFFFF for every word EXCEPT "Keep", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, right aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the RIGHT edge of the frame. Dense
and nearly opaque at the right edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Candid mid laugh moment of a woman lowering her hand away from her mouth, positioned on the left two thirds, turned toward the right, warm natural light, genuine joy.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 29, One Implant Now Or Three Later, layout L1
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/29_one-implant-now-or-three-later.png`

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
Line 1: One Implant Now
Line 2: Or Three Later

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Now",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Minimal editorial still life on a warm neutral surface showing one implant model on the left and three lined up on the right, soft directional light, clear space above.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 30, Skin Care That Fits Your Smile, layout L1
**Pilar:** We Glow | **Keyword:** facial aesthetics Boca Raton
**Salvar como:** `cards/30_skin-care-that-fits-your-smile.png`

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
Line 1: Skin Care That
Line 2: Fits Your Smile

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Two lines, left aligned,
starting about 15% from the left edge and about 11% from the top. Large
and dominant, the block spanning roughly 70% of the width.
Color #FFFFFF for every word EXCEPT the single word "Fits",
which is #92A67D. No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, offset slightly down and to the right. The shadow is
diffuse and soft, never a hard outline or a stroke.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, about 16% of the image width,
left aligned with the text, sits just below the second line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash flows down from the TOP edge of the frame. It
is dense and nearly opaque at the very top, then dissolves smoothly and
gradually into the photograph, fading completely to nothing around 55%
of the image height. The wash is slightly denser on the left side,
behind the text, and lighter on the right.
There is NO rectangle, NO panel, NO visible edge, NO border, NO banner,
NO ribbon. It is a soft atmospheric gradient blended into the
photograph, like a cinematic color grade. The transition is seamless.

=== PHOTOGRAPH ===
Quiet flat lay on a pale linen surface with a small unlabeled amber glass bottle, a folded white cloth and a single sprig of greenery, soft morning light, wide clear space at the top.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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


---

### Card 31, What You Learn In One Visit, layout L2
**Pilar:** Dental Implants | **Keyword:** dental implants Boca Raton
**Salvar como:** `cards/31_what-you-learn-in-one-visit.png`

```
Create a 4:3 horizontal marketing image, 1200x900 pixels. The image
contains BOTH the photograph and the headline, composed as one finished
editorial graphic. No flat boxes, no hard borders, no banner shapes.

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
Line 1: What You
Line 2: Learn In
Line 3: One Visit

Heavy geometric sans-serif, similar to Poppins Black or Barlow
ExtraBold. Title Case exactly as written. Three lines, LEFT aligned,
vertically centered in the left column, starting about 7% from the left
edge.
Color #FFFFFF for every word EXCEPT "Learn", which is #92A67D.
No other word uses that color.
Each letter casts a soft, long, blurred drop shadow in a very dark tone
of #3C4D32, diffuse, never a hard outline.
Letters are crisp, perfectly spelled, evenly kerned, undistorted.
A short #92A67D horizontal rule, thin, left aligned, sits just below
the last line.

=== BACKGROUND TREATMENT (signature look) ===
A #3C4D32 gradient wash enters from the LEFT edge of the frame. Dense
and nearly opaque at the left edge, dissolving smoothly and completely
into the photograph around 58% of the image width.
NO rectangle, NO panel, NO visible edge, NO border, NO banner, NO
ribbon. A soft atmospheric gradient blended into the photograph, like a
cinematic color grade. Seamless transition.

=== PHOTOGRAPH ===
Bright welcoming portrait of a woman in her fifties with a fresh confident smile, positioned on the right two thirds, looking toward the left, warm summer light, relaxed posture.
Both hands, if visible, are fully shown with the complete gesture.
Nothing is cut off at the frame edges.

=== PHOTO STYLE ===
Photorealistic editorial photography. Soft warm diffused natural side
light, realistic soft shadows, shallow depth of field, 35mm lens,
magazine quality. Authentic and human, never stock-photo, never posed,
never AI-glossy. Natural Florida summer daylight.

=== COLOR ===
Photo palette: warm white, soft sage green, sand beige, pale linen, muted charcoal.
#3C4D32 and #92A67D appear ONLY in the gradient wash and in the
headline, never as a dominant color inside the photograph.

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
