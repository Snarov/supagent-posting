# Рисует 2026-12-23-схема-агента.svg (стиль IBM Carbon, цвета этапов выбираются по seed).
# Запуск: python3 2026-12-23-схема-агента.py 224170 2026-12-23-схема-агента.svg
import random, sys
seed=int(sys.argv[1]); out=sys.argv[2]
rng=random.Random(seed)
# IBM Carbon: categorical data-viz palette (light theme) and gray scale
CAT=['#6929c4','#1192e8','#005d5d','#9f1853','#fa4d56','#198038','#002d9c','#ee538b','#b28600','#009d9a','#8a3800','#a56eff']
G={10:'#f4f4f4',20:'#e0e0e0',30:'#c6c6c6',50:'#8d8d8d',70:'#525252',100:'#161616'}
acc=rng.sample(CAT,3)
bg=rng.choice([G[10],'#e8e8e8',G[20]])
bar=rng.choice(['left','top'])
barw=rng.choice([4,6,8])
sw=rng.choice([1,1.5,2])
eyebrow=rng.choice([True,False])
head=rng.choice(['filled','open'])
title_w=rng.choice([300,600])
inner=rng.choice(['outline','tint'])
tile_border=rng.choice([True,False])
bg='#e6e6e6'  # polish: visibly grey background
eyebrow=False  # polish: no small print
print('seed',seed,dict(acc=acc,bg=bg,bar=bar,barw=barw,sw=sw,eyebrow=eyebrow,head=head,title_w=title_w,inner=inner,tile_border=tile_border))
SANS="'IBM Plex Sans', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO="'IBM Plex Mono', 'JetBrains Mono', 'DejaVu Sans Mono', Menlo, Consolas, monospace"
o=[]
def rect(x,y,w,h,fill,stroke=None,width=sw,dash=''):
    st=f' stroke="{stroke}" stroke-width="{width}"' if stroke else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"{st}{d}/>')
def t(x,y,s,size=13,fill=G[70],weight=400,anchor='start',mono=False,ls=0):
    f=f' font-family="{MONO}"' if mono else ''
    l=f' letter-spacing="{ls}"' if ls else ''
    o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" fill="{fill}"{f}{l}>{s}</text>')
def line(d,dash='',both=False):
    da=f' stroke-dasharray="{dash}"' if dash else ''
    ms=' marker-start="url(#a)"' if both else ''
    o.append(f'<path d="{d}" fill="none" stroke="{G[100]}" stroke-width="{sw}"{da}{ms} marker-end="url(#a)"/>')
def tile(x,y,w,h,color,n,title,lines):
    rect(x,y,w,h,'#ffffff',G[30] if tile_border else None,1)
    if bar=='left': rect(x,y,barw,h,color)
    else: rect(x,y,w,barw,color)
    px=x+(barw if bar=='left' else 0)+18
    py=y+(barw if bar=='top' else 0)
    if eyebrow: t(px,py+26,f'ЭТАП {n}',11,color,600,mono=True,ls=1.2)
    ty=py+(52 if eyebrow else 40)
    t(px,ty,title,20,G[100],600)
    for i,s in enumerate(lines): t(px,ty+26+i*19,s,13,G[70])
    return px,ty
W,H=1420,668
o.append(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{SANS}">')
if head=='filled': m='<path d="M0,0 L10,5 L0,10 Z" fill="%s"/>'%G[100]
else: m='<path d="M1,1 L9,5 L1,9" fill="none" stroke="%s" stroke-width="1.6"/>'%G[100]
o.append(f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">{m}</marker></defs>')
rect(0,0,W,H,bg)
t(32,44,'Устройство ядра агента',26,G[100],title_w)
Y=150; TH=212
# message / answer
for x,a,b in [(32,'Сообщение','от клиента'),(1274,'Ответ','клиенту')]:
    rect(x,Y+76,114,60,G[100]); t(x+57,Y+111,a,15,'#ffffff',600,'middle')
# tiles
px,ty=tile(194,Y,240,TH,acc[0],1,'Роутер',['решает, как обработать','сообщение','','отдельная маленькая модель','свой короткий контекст','ответ: строгий JSON'])
gx,gy=tile(482,Y,406,TH,acc[1],2,'Генератор',['агентский цикл: думает, действует, отвечает'])
ex,ey=tile(936,Y,290,TH,acc[2],3,'Оценщик',['проверяет действие до выполнения','и сообщение до отправки'])
def innerbox(x,y,w,h,color,title,lines):
    if inner=='outline': rect(x,y,w,h,'#ffffff',color,sw)
    else: rect(x,y,w,h,bg,color,1)
    t(x+14,y+24,title,14,G[100],600)
    for i,s in enumerate(lines): t(x+14,y+45+i*18,s,13,G[70])
innerbox(gx,gy+44,406-(gx-482)-18,98,acc[1],'Сборщик контекста',['память, данные, история','и варианты возможных действий (tools)','собирает код, всегда одинаково'])
innerbox(ex,ey+62,290-(ex-936)-18,80,acc[2],'Свой сборщик контекста',['свой промпт, своя модель','рассуждений генератора не видит'])
# main arrows
my=Y+106
for a,b in [(146,192),(434,480),(888,934),(1226,1272)]: line(f'M{a} {my} L{b} {my}')
# retry: orthogonal dashed
line(f'M1081 {Y-2} L1081 {Y-40} L685 {Y-40} L685 {Y-2}','5 4')
t(883,Y-50,'доработка',13,G[100],600,'middle')
# small boxes
BY=Y+TH+50
def small(x,w,a,b,color=None):
    rect(x,BY,w,44,'#ffffff',color or G[50],sw)
    t(x+w/2,BY+27,a,13,G[100],600,'middle')
small(194,70,'Стоп','')
rect(276,BY,158,84,'#ffffff',G[50],sw)
t(292,BY+27,'Быстрый путь:',13,G[100],600)
for i,l in enumerate(['односложный ответ','по скрипту']): t(292,BY+49+i*19,l,13,G[100])
small(482,194,'Инструменты','встроенные и MCP'); small(694,194,'Субагенты','отдельные агенты',acc[1])
rect(936,BY,290,104,'#ffffff',G[50],sw)
t(954,BY+27,'Человеку, если:',13,G[100],600)
for i,l in enumerate(['не получилось обработать автоматически','есть проблема безопасности','клиент явно позвал человека']): t(954,BY+49+i*19,l,13,G[100])
BT=Y+TH
line(f'M229 {BT+2} L229 {BY-2}'); line(f'M355 {BT+2} L355 {BY-2}')
line(f'M579 {BT+2} L579 {BY-2}',both=True); line(f'M791 {BT+2} L791 {BY-2}',both=True)
line(f'M1081 {BT+2} L1081 {BY-2}')
# properties
PY=BY+104+34
o.append(f'<path d="M32 {PY} L{W-32} {PY}" stroke="{G[50]}" stroke-width="1"/>')
t(32,PY+32,'Что даёт',15,G[100],600)
for x,color,name,items in [
    (194,acc[0],'Роутер',['защита на входе','дешёвая модель','полный путь не тратится зря']),
    (482,acc[1],'Генератор',['права на инструменты выдаёт код','контекст всегда собран одинаково','каждый шаг виден в трассе']),
    (936,acc[2],'Оценщик',['проверяет не тот, кто писал','ответ верный и полный','без чужих данных в ответе'])]:
    rect(x,PY+20,12,12,color)
    t(x+22,PY+32,name,15,G[100],600)
    for i,l in enumerate(items):
        rect(x+3,PY+52+i*22,5,5,G[100])
        t(x+22,PY+58+i*22,l,13,G[100])
o.append('</svg>')
open(out,'w',encoding='utf-8').write('\n'.join(o)+'\n')
