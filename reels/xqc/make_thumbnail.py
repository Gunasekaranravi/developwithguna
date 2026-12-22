import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P=os.path.dirname(os.path.abspath(__file__))  # needs thumb/face_*.png, thumb/roll_*.png from ffmpeg
W,H=1080,1920; BG=(248,248,248); INK=(14,14,18); RED=(255,0,0); NAVY=(19,35,74); MUTE=(138,143,152)
SANS=lambda s: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Black.otf", s)
SER=lambda s: ImageFont.truetype(f"{P}/fonts/InstrumentSerif-Italic.ttf", s)
MONO=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf", s)
im=None
# face: bottom, fades into page
face=Image.open(f"{P}/thumb/face_12.0.png").convert("RGB")
wall=face.crop((10,150,90,260)).resize((1,1)).getpixel((0,0))
face=face.crop((0,150,720,1280)); fw=900; fh=int(face.height*fw/face.width); face=face.resize((fw,fh))
top=745
import numpy as np
yy=np.clip(np.arange(fh)/120,0,1)[:,None]; xx=np.minimum(np.clip(np.arange(fw)/160,0,1),np.clip((fw-1-np.arange(fw))/160,0,1))[None,:]
mask=Image.fromarray((255*np.minimum(yy,xx)).astype("uint8"))
im=Image.new('RGBA',(W,H),(*wall,255))
im.paste(face,((W-fw)//2,top),mask)
d=ImageDraw.Draw(im)
def track(x,y,s,f,fill,sp):
    for ch in s: d.text((x,y),ch,font=f,fill=fill,anchor="ls"); x+=f.getlength(ch)+sp
    return x
def tw(s,f,sp): return sum(f.getlength(c)+sp for c in s)-sp
L=70
# label
d.rounded_rectangle([L,250,L+170,292],radius=21,fill=NAVY)
d.text((L+85,271),"xQc × AI",font=MONO(22),fill=(255,255,255),anchor="mm")
track(L+190,281,"NO CODE. JUST TALKING.",MONO(24),NAVY,3)
# headline
f=SANS(118); sp=-5.5
track(L,420,"HE BUILT",f,INK,sp)
track(L,540,"A GAME BY",f,INK,sp)
d.text((L-4,690),"talking",font=SER(190),fill=RED,anchor="ls")
x=L+SER(190).getlength("talking")+10
d.text((x,690),"🎮",font=ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf",109),embedded_color=True,anchor="ls") if os.path.exists("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf") else None
# clip card, tilted slightly, right side
roll=Image.open(f"{P}/thumb/roll_23.5.png").convert("RGB")
cw,ch=540,304; roll=roll.resize((cw,ch))
card=Image.new("RGBA",(cw+20,ch+20),(255,255,255,255))
m=Image.new("L",(cw,ch),0); ImageDraw.Draw(m).rounded_rectangle([0,0,cw-1,ch-1],radius=20,fill=255)
card.paste(roll,(10,10),m)
cm=Image.new("L",card.size,0); ImageDraw.Draw(cm).rounded_rectangle([0,0,card.width-1,card.height-1],radius=28,fill=255); card.putalpha(cm)
card=card.rotate(-4,expand=True,resample=Image.BICUBIC)
sh=Image.new("RGBA",im.size,(0,0,0,0)); sh.paste((20,20,40,70),((W-card.width)//2,690+18),card.split()[3])
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20)))
im.alpha_composite(card,((W-card.width)//2,690))
d=ImageDraw.Draw(im)
# pill on the card
pw=300; px=(W-card.width)//2-20; py=905
d.rounded_rectangle([px,py,px+pw,py+70],radius=35,fill=RED)
d.text((px+pw/2,py+35),"Live on stream",font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf",32),fill=(255,255,255),anchor="mm")
im.convert("RGB").save(f"{P}/outputs/xqc-ai-game-thumbnail.png")
g=im.convert("RGB").crop((0,240,W,240+1440)).resize((540,720)); g.save(f"{P}/thumb/grid_preview.png")
im.convert("RGB").resize((540,960)).save(f"{P}/thumb/cover_small.png")
