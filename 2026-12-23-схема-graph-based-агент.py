# Рисует 2026-12-23-схема-graph-based-агент.svg (нарочито раздутая схема для первого техпоста).
# Запуск: python3 2026-12-23-схема-graph-based-агент.py 2026-12-23-схема-graph-based-агент.svg
import random,sys
rng=random.Random(224170)
W,H=1420,640
SANS="'Comic Sans MS', 'Comic Neue', 'Trebuchet MS', Arial, sans-serif"
cols=['#ff2d95','#00e5ff','#ffe600','#7cff00','#ff7a00','#b400ff','#ff0033','#00ffa8']
labels=['Триггер: сообщение','LLM: определи интент','IF интент == "тариф"','IF интент == "оплата"','IF интент == "другое"','LLM: извлеки email','IF email валиден?','HTTP: биллинг','IF статус == 200','LLM: напиши ответ','IF клиент злой?','Сценарий 47б','ELSE','Retry x3','LLM: перепиши вежливо','IF длина > 500','Switch: канал','Telegram','Виджет','Тикет','Merge','IF рабочее время?','Позвать Васю','LLM: суммаризуй','Set variable','Code: костыль.js','Wait 5 сек','IF опять не то?','Fallback: "уточните"','Отправить ответ']
gx,gy=6,5
cw,ch=(W-80)/gx,(H-150)/gy
nodes=[]
for i,l in enumerate(labels):
    c,r=i%gx,i//gx
    x=40+c*cw+rng.uniform(-18,18)+14; y=96+r*ch+rng.uniform(-14,14)
    nodes.append((x,y,cw-46,46,l,rng.choice(cols),rng.uniform(-5,5)))
o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="{SANS}">',
'<defs><marker id="g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 Z" fill="#111"/></marker></defs>',
f'<rect width="{W}" height="{H}" fill="#fffbe0"/>',
'<text x="40" y="46" font-size="26" font-weight="700" fill="#111">Graph-based "агент": версия 14, финальная, точно финальная</text>',
'<text x="40" y="70" font-size="14" fill="#444">30 узлов, 5 вызовов LLM, каждый шаг расписан заранее. Клиент написал не по сценарию - рисуем ещё квадратик.</text>']
def center(n): return n[0]+n[2]/2,n[1]+n[3]/2
edges=[]
for i in range(len(nodes)-1):
    edges.append((i,i+1))
for _ in range(26):
    a,b=rng.sample(range(len(nodes)),2); edges.append((a,b))
for a,b in edges:
    x1,y1=center(nodes[a]); x2,y2=center(nodes[b])
    mx=(x1+x2)/2+rng.uniform(-90,90); my=(y1+y2)/2+rng.uniform(-70,70)
    col=rng.choice(['#111','#111','#ff0033','#0044ff','#b400ff'])
    dash=rng.choice(['','','6 4'])
    d=f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<path d="M{x1:.0f} {y1:.0f} Q{mx:.0f} {my:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="{col}" stroke-width="1.8"{d} marker-end="url(#g)" opacity="0.8"/>')
for x,y,w,h,l,c,rot in nodes:
    cx,cy=x+w/2,y+h/2
    tc='#111' if c in ('#ffe600','#7cff00','#00e5ff','#00ffa8','#ff7a00') else '#fff'
    o.append(f'<g transform="rotate({rot:.1f} {cx:.0f} {cy:.0f})"><rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h}" rx="10" fill="{c}" stroke="#111" stroke-width="2.5"/><text x="{cx:.0f}" y="{cy+5:.0f}" font-size="13" font-weight="700" text-anchor="middle" fill="{tc}">{l}</text></g>')
o.append(f'<g transform="rotate(-4 1180 600)"><rect x="1010" y="578" width="370" height="40" fill="#ff0033" stroke="#111" stroke-width="2.5"/><text x="1195" y="604" font-size="15" font-weight="700" text-anchor="middle" fill="#fff">TODO: клиент написал не по сценарию</text></g>')
o.append('</svg>')
open(sys.argv[1],'w',encoding='utf-8').write('\n'.join(o)+'\n')
