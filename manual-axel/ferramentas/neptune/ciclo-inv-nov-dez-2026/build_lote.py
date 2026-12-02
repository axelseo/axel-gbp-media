import sys,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter
N=sys.argv[1]; only=sys.argv[2:] ; W,H=1200,900; M=56
NAVY=(13,42,91); YEL=(254,230,0); WHITE=(255,255,255)
FB=N+'/site/fonts/BarlowSemiCondensed-ExtraBold.ttf'
LOGO=Image.open(N+'/site/logo.png').convert('RGBA'); LOGO=LOGO.crop(LOGO.getbbox())
cfg=json.load(open(N+'/lote/cards_cfg.json'))
def scrim(im,box,side,alpha=210,blur=60,pad=26):
    x0,y0,x1,y1=box; L=Image.new('L',im.size,0); b=200
    l=-b if side=='left' else x0-pad; r=x1+pad if side=='left' else W+b
    ImageDraw.Draw(L).rounded_rectangle([l,-b,r,y1+pad+30],60,fill=alpha)
    L=L.filter(ImageFilter.GaussianBlur(blur)); c=Image.new('RGBA',im.size,NAVY+(0,)); c.putalpha(L)
    return Image.alpha_composite(im,c)
for k,c in cfg.items():
    if only and k not in only: continue
    im=Image.open(f"{N}/src/{c['src']}.jpg").convert('RGB'); w,h=im.size
    for b in c['blur']:
        bx=(int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h)); im.paste(im.crop(bx).filter(ImageFilter.GaussianBlur(45)),bx)
    cr=c['crop']; im=im.crop((int(cr[0]*w),int(cr[1]*h),int(cr[2]*w),int(cr[3]*h))).resize((W,H),Image.LANCZOS).convert('RGBA')
    d=ImageDraw.Draw(im); size=112
    while True:
        f=ImageFont.truetype(FB,size); ws=[d.textlength(l,font=f) for l in c['lines']]
        if max(ws)<=c['maxw'] or size<=56: break
        size-=2
    lh=int(size*1.02); bw=int(max(ws)); bh=lh*len(c['lines'])
    x0=M+10 if c['side']=='left' else W-M-10-bw; y0=c['ytop']
    lw=230; lg=LOGO.resize((lw,int(LOGO.height*lw/LOGO.width)),Image.LANCZOS)
    px=W-M-lw-20 if c['logo']=='right' else M+20; py=M-12
    box=(min(x0,px-20),y0,max(x0+bw,px+lw+20),y0+bh) if c['logo']==c['side'] else (x0,y0,x0+bw,y0+bh)
    im=scrim(im,box,c['side'])
    pill=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(pill).rounded_rectangle([px-20,py-14,px+lw+20,py+lg.height+14],20,fill=NAVY+(238,))
    im=Image.alpha_composite(im,pill); im.alpha_composite(lg,(px,py))
    d=ImageDraw.Draw(im); acc=set(c['accent'].lower().split()); y=y0
    for ln in c['lines']:
        lwid=d.textlength(ln,font=f); x=x0 if c['side']=='left' else x0+bw-lwid
        for wd in ln.split(' '):
            col=YEL if wd.lower().strip('.,!?') in acc else WHITE
            d.text((x+2,y+3),wd,font=f,fill=(0,0,0,120)); d.text((x,y),wd,font=f,fill=col); x+=d.textlength(wd+' ',font=f)
        y+=lh
    ux=x0 if c['side']=='left' else x0+bw-90
    d.rectangle([ux,y+20,ux+90,y+26],fill=YEL)
    im.convert('RGB').save(f"{N}/lote/card_{k}.jpg",quality=92); print(k,size)
