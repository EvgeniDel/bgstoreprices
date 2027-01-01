#!/usr/bin/env python3
"""Сваля цените и прави index.html.  Употреба: python3 update.py [prices.json]"""
import json, sys, urllib.request
from datetime import datetime
from zoneinfo import ZoneInfo
URL="https://raw.githubusercontent.com/Denis-Dinkov/porcia-prices/HEAD/prices.json"
if len(sys.argv)>1: d=json.load(open(sys.argv[1],encoding="utf-8"))
else: d=json.load(urllib.request.urlopen(URL,timeout=60))
today=datetime.now(ZoneInfo("Europe/Sofia")).date().isoformat()
names=dict(p.split("=") for p in "raw=ябълки;banana=банани;beans=бял боб;beef=телешко;berries=боровинки;blackbeans=черен боб;bread=хляб;butter=масло;cabbage=зеле;carrot=моркови;cheese=сирене;chicken=пилешко филе;chickpeas=нахут;couscous=кускус;cucumber=краставици;egg=яйца;flour=брашно;garlic=чесън;hake=хек;izvara=извара;kashkaval=кашкавал;kiselo=кисело мляко;lemon=лимони;lentils=леща;mackerel=скумрия;milk=прясно мляко;mince=кайма;mozzarella=моцарела;mushroom=гъби;oil=зехтин;olives=маслини;onion=лук;orange=портокали;passata=доматено пюре;pasta=макарони;pear=круши;pepper=пипер;pork=свинско;potato=картофи;redbeans=червен боб;salmon=сьомга;shrimp=скариди;sugar=захар;sweetpotato=сладки картофи;tomato=домати;tuna=риба тон;vinegar=оцет;yogurt=цедено мляко;zucchini=тиквички".split(";"))
items=[]
for k,v in d['offers'].items():
    def best(l):
        l=[o for o in l if not(len(o)>5 and o[5]<today)]
        if not l: return None
        o=min(l,key=lambda o:o[1]/o[0])
        return dict(g=o[0],p=o[1],w=o[2],n=o[3],l=o[4],u=o[5] if len(o)>5 else None)
    o=[best(x) for x in v]
    if any(o): items.append(dict(e=names.get(k,k).capitalize(),o=o))
if len(items)<10: sys.exit("Твърде малко данни, сайтът не е променен.")
html='''<!doctype html><html lang="bg"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>Къде е по-евтино?</title>
<meta name="claude:search" content="Сравнение на цени на храни в Kaufland, Lidl, Billa и Фантастико. Търсене по продукт, цена за килограм или литър и най-евтиният магазин.">
<link href="https://fonts.googleapis.com/css2?family=Sofia+Sans:wght@400;600&family=Sofia+Sans+Condensed:wght@800&display=swap" rel="stylesheet"><style>
:root{color-scheme:light;--bg:#eef2ee;--card:#fff;--ink:#13261d;--mute:#5b6b62;--tag:#ffe14d;--tagink:#13261d;--line:#cbd6ce;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;--bg:#101a15;--card:#18261f;--ink:#e8f0ea;--mute:#9db0a4;--line:#2d4036}}
:root[data-theme=dark]{color-scheme:dark;--bg:#101a15;--card:#18261f;--ink:#e8f0ea;--mute:#9db0a4;--line:#2d4036}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.4 "Sofia Sans",system-ui,sans-serif}main{max-width:44rem;margin:auto;padding:1.5rem 1rem}
h1{font:800 clamp(2.4rem,11vw,4rem)/.95 "Sofia Sans Condensed",sans-serif;margin:0 0 .5rem}p{margin:.25rem 0;color:var(--mute)}
input{box-sizing:border-box;width:100%;font:inherit;font-size:1.15rem;padding:.8rem 1rem;margin:1rem 0 .6rem;border:2px solid var(--ink);border-radius:6px;background:var(--card);color:var(--ink)}
nav{display:flex;gap:.4rem;flex-wrap:wrap;margin-bottom:1rem}button{font:600 .95rem "Sofia Sans",sans-serif;padding:.45rem .8rem;border:1px solid var(--line);border-radius:99px;background:var(--card);color:var(--ink);cursor:pointer}button[aria-pressed=true]{background:var(--ink);color:var(--bg)}
article{background:var(--card);border-radius:8px;padding:.8rem;margin-bottom:.7rem}h2{font-size:1.15rem;margin:0 0 .5rem}h2 span{font-weight:400;color:var(--mute)}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr));gap:.5rem}.s{border:1px solid var(--line);border-radius:4px;padding:.6rem;min-width:0;overflow-wrap:anywhere}.s.win{background:var(--tag);border-color:var(--tag);color:var(--tagink)}
.v{font:800 2rem/1.1 "Sofia Sans Condensed",sans-serif}.s small{display:block;font-size:.85rem}s{opacity:.7}</style></head><body><main>
<h1>Къде е по-евтино?</h1><p>Най-ниската цена за килограм или литър за всяка храна. Цени към __DAY__.</p><p>Продуктите може да се различават по марка, вид и разфасовка, затова четете имената.</p>
<input id="q" type="search" placeholder="Търсене: мляко, сирене…" aria-label="Търсене на храни"><nav id="f"></nav><div id="list" aria-live="polite"></div></main><script>
const D=__DATA__;let F="all";const $=i=>document.getElementById(i);
const per=o=>Math.round(o.p/o.g*100000)/100;
const S=["Kaufland","Lidl","Billa","Фантастико"];
const wins=i=>{const h=i.o.filter(Boolean);if(h.length<2)return[];const m=Math.min(...h.map(per));return S.map((_,j)=>j).filter(j=>i.o[j]&&per(i.o[j])==m)};
const unit=i=>/^(Прясно мляко|Зехтин|Оцет)$/.test(i.e)?"л":"кг";
function box(i,j){const o=i.o[j],name=S[j],w=wins(i).includes(j);if(!o)return `<div class="s"><b>${name}</b><small>Няма данни</small></div>`;
const pack=o.l?"На килограм":`€${o.p.toFixed(2)} за ${o.g} ${unit(i)=="л"?"мл":"г"}`;
return `<div class="s ${w?"win":""}"><b>${name}${w?", най-евтино":""}</b><div class="v">€${per(o).toFixed(2)}<small style="display:inline">/${unit(i)}</small></div><small>${o.n}</small><small>${pack}${o.w?` (преди <s>€${(o.l?o.w*10:o.w).toFixed(2)}</s>)`:""}</small>${o.u?`<small>Оферта до ${o.u.split("-").reverse().join(".")}</small>`:""}</div>`}
function draw(){const q=$("q").value.trim().toLowerCase();const r=D.filter(i=>i.e.toLowerCase().includes(q)&&(F=="all"||wins(i).includes(+F)));
$("list").innerHTML=r.map(i=>`<article><h2>${i.e}</h2><div class="two">${S.map((_,j)=>box(i,j)).join("")}</div></article>`).join("")||"<p>Няма резултат. Опитайте друга дума или изберете „Всички“.</p>"}
for(const[k,t]of[["all","Всички"],...S.map((n,j)=>[""+j,"Най-евтино в "+n])]){const b=document.createElement("button");b.textContent=`${t} (${k=="all"?D.length:D.filter(i=>wins(i).includes(+k)).length})`;b.setAttribute("aria-pressed",k==F);b.onclick=()=>{F=k;for(const c of $("f").children)c.setAttribute("aria-pressed",c==b);draw()};$("f").append(b)}
$("q").oninput=draw;draw();
</script></body></html>'''
day='.'.join(d['day'].split('-')[::-1])
open('index.html','w',encoding='utf-8').write(html.replace('__DAY__',day).replace('__DATA__',json.dumps(items,ensure_ascii=False).replace('<','\\u003c')))
print("Готово: index.html,",len(items),"продукта, цени към",day)
