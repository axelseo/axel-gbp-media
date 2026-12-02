import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N=sys.argv[1]; W,H=1200,900; SCRIM_BLUR=None
NAVY=(13,42,91); YEL=(254,230,0); WHITE=(255,255,255)
FB=N+'/site/fonts/BarlowSemiCondensed-ExtraBold.ttf'
logo=Image.open(N+'/site/logo.png').convert('RGBA'); logo=logo.crop(logo.getbbox())
def scrim(im,box,side,alpha=215,blur=80,bleed=200,pad=60):
    global SCRIM_BLUR
    if SCRIM_BLUR: blur,pad=SCRIM_BLUR,18
    x0,y0,x1,y1=box; L=Image.new('L',im.size,0)
    l=-bleed if side=='left' else x0-pad; r=x1+pad if side=='left' else W+bleed
    ImageDraw.Draw(L).rounded_rectangle([l,-bleed,r,y1+pad+40],70,fill=alpha)
    L=L.filter(ImageFilter.GaussianBlur(blur)); c=Image.new('RGBA',im.size,NAVY+(0,)); c.putalpha(L)
    return Image.alpha_composite(im,c)
def card(src,crop,out,lines,accent,side,logo_side,maxw=640,ytop=None):
    im=Image.open(src).convert('RGB').crop(crop).resize((W,H),Image.LANCZOS).convert('RGBA')
    d=ImageDraw.Draw(im); size=112
    while True:
        f=ImageFont.truetype(FB,size); ws=[d.textlength(l,font=f) for l in lines]
        if max(ws)<=maxw or size<70: break
        size-=2
    lh=int(size*1.02); bw=int(max(ws)); bh=lh*len(lines); M=56
    x0=M if side=='left' else W-M-bw; y0=M-10 if ytop is None else ytop
    im=scrim(im,(x0,y0,x0+bw,y0+bh),side)
    # logo: pill navy no canto oposto, topo
    lw=250; lg=logo.resize((lw,int(logo.height*lw/logo.width)),Image.LANCZOS)
    px=W-M-lw-22 if logo_side=='right' else M+22
    py=M-14
    pill=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle([px-22,py-16,px+lw+22,py+lg.height+16],22,fill=NAVY+(235,))
    im=Image.alpha_composite(im,pill); im.alpha_composite(lg,(px,py))
    d=ImageDraw.Draw(im); acc=set(accent.lower().split()); y=y0
    for ln in lines:
        x=x0
        for w in ln.split(' '):
            c=YEL if w.lower().strip('.,!') in acc else WHITE
            d.text((x+2,y+3),w,font=f,fill=(0,0,0,120)); d.text((x,y),w,font=f,fill=c)
            x+=d.textlength(w+' ',font=f)
        y+=lh
    # sublinhado amarelo curto (assinatura dos cards de agosto)
    d.rectangle([x0,y+22,x0+90,y+28],fill=YEL)
    im.convert('RGB').save(out,quality=92); print(out,size)
R=N+'/real/full/'
# A: foto 4032x3024 (ja 4:3) -> usa a versao 1200x900
SCRIM_BLUR=32
card(R+'IMG_2035_orig.jpg',(0,0,4032,3024),N+'/amostra/CARD_A.jpg',['Laundry','Picked Up','At Your','Door'],'picked up','right','right',maxw=280,ytop=168)
SCRIM_BLUR=None
# B: 1200x668 -> recorte 4:3 sem o numero da casa (x 150..1040)
card(R+'029A9037_orig.jpg',(213,0,2113,1425),N+'/amostra/CARD_B.jpg',['$20 Off','Your First','Pickup'],'$20 off','left','left',maxw=400,ytop=170)
