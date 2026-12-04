import json,sys,textwrap
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
F='/mnt/project-files/content/kit/fonts/'
f=lambda w,s:ImageFont.truetype(F+f'P-{w}.otf',s)
R='/home/user/case-files-media/rooms/'
def card(n,out):
    p=json.load(open(R+f'loop-{n}/notes/proof.json'))
    if 'options' not in p: p['options']=json.load(open(R+f'loop-{n}/loop.json'))['options']
    a=p['answer']; im=Image.open(f'/tmp/claude-0/ans/f{n}.png').convert('RGB')
    W,H=1080,1350; c=Image.new('RGB',(W,H),(13,24,44)); d=ImageDraw.Draw(c)
    # crop question+picture+options (y 270..1340) and scale to fit
    ys=[y for y in range(300,1920) if (lambda q:q[0]>220 and 150<q[1]<215 and q[2]<120)(im.getpixel((178,y)))]
    runs=[]
    for y in ys:
        if runs and y<=runs[-1][1]+1: runs[-1][1]=y
        else: runs.append([y,y])
    cs=[(a0+b0)//2 for a0,b0 in runs if b0-a0>20][:3]
    reg=im.crop((0,270,1080,cs[-1]+80))
    rd=ImageDraw.Draw(reg)
    for i in range(3):
        y0=cs[i]-63-270; box=(105,y0,965,y0+127)
        if i+1!=a:
            ov=Image.new('RGB',(860,127),(13,24,44)); reg.paste(Image.blend(reg.crop(box),ov,0.65),box[:2])
        else:
            rd.rounded_rectangle(box,radius=28,outline=(96,226,180),width=10)
            rd.text((900,y0+63),'✓',font=f('Black',70),fill=(96,226,180),anchor='mm')
    k=min(0.86,880/reg.height); reg=reg.resize((int(1080*k),int(reg.height*k)))
    c.paste(reg,((W-reg.width)//2,120))
    d.text((W//2,40),'퇴근 후 사건파일',font=f('SemiBold',36),fill=(200,210,230),anchor='mt')
    d.text((W//2,78),'정답 공개',font=f('Black',44),fill=(255,196,80),anchor='mt')
    y=120+reg.height+10
    d.rounded_rectangle((60,y,1020,H-40),radius=30,fill=(26,44,74))
    d.text((90,y+24),f'정답 {a}번 · {p["options"][a-1]}',font=f('ExtraBold',44),fill=(96,226,180))
    lines=textwrap.wrap(p['why'],36)
    for i,l in enumerate(lines[:3]): d.text((90,y+90+i*44),l,font=f('Medium',32),fill=(235,240,250))
    c.save(out)
def cover(out,date):
    W,H=1080,1350; c=Image.new('RGB',(W,H),(13,24,44)); d=ImageDraw.Draw(c)
    d.text((W//2,330),'퇴근 후 사건파일',font=f('SemiBold',40),fill=(200,210,230),anchor='mm')
    d.text((W//2,470),'오늘 문제',font=f('Black',120),fill=(255,255,255),anchor='mm')
    d.text((W//2,620),'정답 모음',font=f('Black',120),fill=(255,196,80),anchor='mm')
    d.text((W//2,760),date,font=f('Bold',44),fill=(150,170,200),anchor='mm')
    d.text((W//2,960),'몇 개 맞혔나요? 개수만 댓글로',font=f('ExtraBold',46),fill=(96,226,180),anchor='mm')
    d.text((W//2,1050),'매일 밤 9시 정답 공개 · 팔로우하고 맞혀 보기',font=f('Medium',34),fill=(200,210,230),anchor='mm')
    c.save(out)

import subprocess,os
days={'12-09':('12월 9일 (수)',['115','008','116'])}
for d,(lab,ns) in days.items():
    o=f'/mnt/project-files/growth/answer-posts/{d}/'; os.makedirs(o,exist_ok=True)
    cover(o+'0-cover.png',lab)
    for i,n in enumerate(ns,1):
        subprocess.run(['ffmpeg','-loglevel','error','-y','-ss','2','-i',R+f'loop-{n}/loop.mp4','-frames:v','1',f'/tmp/claude-0/ans/f{n}.png'],check=True)
        card(n,o+f'{i}-loop-{n}.png')
