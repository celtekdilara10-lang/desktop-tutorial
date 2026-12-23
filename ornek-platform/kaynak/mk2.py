import re
q=open('/mnt/project-files/ornek-platform/kaynak/q.html').read()
def r(a,b,n=1):
    global q
    assert q.count(a)==n,(q.count(a),a[:90]);q=q.replace(a,b)
i=q.index("/* zemin: gerçek");j=q.index("//ORTAK") if "//ORTAK" in q else q.index("/* ---------- ortak",i)
SAH=open('sahne.js').read();q=q[:i]+q[j:]
# sahne, st tanımından sonra gelsin
r("const canlan=()=>{",SAH+"const canlan=()=>{")
# renk düzeni
r(":root{color-scheme:light;--co:#1535d9;--dk:#0d27ab;--nv:#0b1a66;--li:#cdf551;--rd:#ff7a5c;--mu:#4d5890;--ln:#dbe0f5;--pl:#eef1ff}",":root{color-scheme:light;--bg:#d5e2ec;--co:#37698a;--dk:#ffffffb8;--nv:#213c4e;--li:#cfe9d6;--rd:#e68474;--mu:#4b6273;--ln:#dde6ec;--pl:#eff5f8}")
r("body{margin:0;background:var(--co)","body{margin:0;background:var(--bg);transition:background-color .9s")
R={'#1535d9':'#37698a','#07103f':'#213c4e','#0b1a66':'#213c4e','#dfe5ff':'#fff','#d5dcff':'#4b6273','#e3e8ff':'#33505f','#c3cdfb':'#4b6273','#4a66f0':'#a9bfcd','#8397f3':'#7d95a5','#8ea2ff':'#9cc0d3','#a9b7fb':'#b3c8d5','#6e86f5':'#b3c8d5','#0a1f94':'#9fb4c2','#e6eaff':'#e3ecf1','#ff6a3d':'#dd8457','#ee4a2b':'#d9705f','#7fb800':'#5aa983','#f2a900':'#e2a33c','#cdf551':'#7cc4a0','#ffb81c':'#f0bd69','#ff5a3c':'#e8897a','#ff7a5c':'#e8897a','#a9e4ff':'#8fb9d1','#e0ff7d':'#2b5672','#ffc6b8':'#f7d5cd','#ffd9cf':'#f7d5cd','#ffe08a':'#fbe5b8','#fff3cf':'#fdf1d8','#ffb300':'#e2a33c'}
for a,b in R.items():q=q.replace(a,b)
r("background:var(--li);color:var(--nv);font-weight:700;padding:8px 24px}","background:var(--co);color:#fff;font-weight:700;padding:8px 24px;border-radius:14px}")
q=q.replace("border-radius:4px;padding:10px 16px","border-radius:14px;padding:10px 16px")
r(".lg{color:#fff;",".lg{")
r("header{color:#fff;","header{");r(".ct{display:flex;gap:10px 14px;align-items:center;flex-wrap:wrap;color:#fff}",".ct{display:flex;gap:10px 14px;align-items:center;flex-wrap:wrap}")
q=q.replace("[aria-pressed=true]{background:#fff;color:var(--nv)}.","[aria-pressed=true]{background:#fff;color:var(--nv)}.")
r(".seg [aria-pressed=true]{background:#fff;color:var(--nv)}",".seg [aria-pressed=true]{background:var(--co);color:#fff}")
r("nav a[aria-current]{background:#fff;color:var(--nv);","nav a[aria-current]{background:var(--co);color:#fff;")
r("padding:4px 16px;color:#fff;font-weight:600;font-size:15px}.play{","padding:4px 16px;color:var(--nv);font-weight:600;font-size:15px}.play{")
r("background:var(--li);color:var(--nv);display:grid;place-items:center}","background:var(--co);color:#fff;display:grid;place-items:center}")
r(".mon button:hover{border-color:#fff}.mon [aria-pressed=true]{border-color:var(--li);color:#fff;",".mon button:hover{border-color:var(--mu)}.mon [aria-pressed=true]{border-color:var(--co);color:var(--nv);")
r(".hm .l{color:#fff;",".hm .l{");r(".top{color:#fff;",".top{")
r("color:#33505f;width:100%;display:flex","color:var(--nv);width:100%;display:flex");r(".dock button b{font-weight:600;color:#fff;",".dock button b{font-weight:600;")
r("aside{background:#fff;","aside{background:#fff;box-shadow:0 0 40px #213c4e14;")
i=q.index(".puan{");j=q.index("\n",i);print(q[i:j][:900])
q=re.sub(r"\.puan\{[^}]*\}","​.puan{border:0;background:var(--dk);color:var(--nv);border-radius:99px;min-height:40px;padding:4px 16px;font-size:14px}",q,count=1).replace("\u200b","")
q=re.sub(r"\.puan\[aria-pressed=true\]\{[^}]*\}",".puan[aria-pressed=true]{background:#fff;box-shadow:0 2px 10px #213c4e1f}",q,count=1)
i=q.index(".hrt{position:relative}");j=q.index(".kay{",i)
q=q[:i]+".hrt{position:relative}.hrt .map{position:relative}.zemin{position:absolute;pointer-events:none;width:108.738%;left:-3.8835%;top:-4.902%;height:114.216%}.zemin canvas{position:absolute;inset:0;width:100%;height:100%}.gir .zemin{top:0;height:105.909%}.il{fill:#37698a;fill-opacity:.17;stroke:#37698a;stroke-opacity:.6;stroke-width:1.3;stroke-linejoin:round;cursor:pointer;transition:fill-opacity .25s}.il:hover{fill-opacity:.3}.il.on{fill-opacity:.5}.il.yok{fill-opacity:.05;stroke-dasharray:4 4}.adl text,.us2{paint-order:stroke;stroke:#fff;stroke-opacity:.9;stroke-width:3.5px;stroke-linejoin:round}.har{position:absolute;right:0;top:0;z-index:2;border:0;background:var(--dk);color:var(--mu);border-radius:99px;font-size:12.5px;min-height:32px;padding:3px 13px}.har:hover{color:var(--nv)}.cip{fill:#fff;filter:drop-shadow(0 2px 4px #213c4e33)}.kol{cursor:pointer}.kol .g{filter:drop-shadow(0 4px 6px #213c4e30)}"+q[j:]
r('viewBox="10 ${login?20:44} 1030 ${login?440:404}"','viewBox="10 ${login?20:40} 1030 ${login?440:408}"')
# sütunlar
i=q.index("const kolS=");j=q.index("\n",i)
q=q[:i]+"const kolS=(x,y,h,c,w=10)=>{const t=y-h-w,b=h+w*1.5;return`<rect x=\"${x-w}\" y=\"${t}\" width=\"${2*w}\" height=\"${b}\" rx=\"${w}\" fill=\"${c}\"/><rect x=\"${x-w*.58}\" y=\"${t+w*.55}\" width=\"${w*.4}\" height=\"${Math.max(w*.4,b-w*1.4)}\" rx=\"${w*.2}\" fill=\"#fff\" opacity=\".42\"/>`};"+q[j:]
i=q.index("if(n.yok){");j=q.index("}).join('')}</svg></div>`",i)
q=q[:i]+"""const u=l=='Gümüşhane'?62:0;if(n.yok)return`<g data-loc="${l}" data-tip="${esc(l+'\\n'+yok(l))}" text-anchor="middle" fill="#4b6273" class="mapn adl" style="cursor:pointer">${u?`<path d="M${x} ${y-40}V${y}" stroke="#4b6273" stroke-dasharray="2 4" stroke-linecap="round"/>`:''}<text x="${x}" y="${y-u}" font-size="13.5" font-weight="600">${l}</text><text x="${x}" y="${y-u+15}" font-size="12.5">Veri yok</text></g>`;const cw=String(n.t??'').length*8.7+18;return`<g class="kol" data-kx="${x}" data-ky="${y}" data-kh="${20+n.h*108}" data-kc="${n.c}" data-kl="${l}" ${login?'':`data-loc="${l}" data-tip="${esc(n.tip)}"`}><ellipse cx="${x}" cy="${y+5}" rx="17" ry="6" fill="#213c4e" opacity=".16"/><g class="g"></g>${login?'':`<g class="${l==sel?'':'mapn'} et" text-anchor="middle" style="pointer-events:none"><rect class="cip" x="${x-cw/2}" y="-41" width="${cw}" height="25" rx="12.5"/><text x="${x}" y="-23.5" font-size="15" font-weight="700" fill="#213c4e">${n.t}</text>${u?`<text class="us2" x="${x}" y="-47" font-size="13.5" font-weight="600" fill="#213c4e">${l}</text>`:''}</g><g class="mapn adl" text-anchor="middle" fill="#213c4e">${u?'':`<text x="${x}" y="${y+24}" font-size="13.5" font-weight="600">${l}</text>`}</g>`}</g>`"""+q[j:]
# renkli metin ve karşılaştırma
i=q.index('aria-label="Puanlar"');j=q.index("</svg>",i);q=q[:i]+q[i:j].replace('fill="#fff"','fill="#213c4e"')+q[j:]
r("'<i style=\"background:#fff\"></i>1 saniyeden az'","'<i style=\"background:#b9cad6\"></i>1 saniyeden az'") if "'<i style=\"background:#fff\"></i>1 saniyeden az'" in q else r('<i style="background:#fff"></i>1 saniyeden az','<i style="background:#b9cad6"></i>1 saniyeden az')
r("<1?'#ffffff'","<1?'#b9cad6'")
r('<p class="kay" style="grid-column:1/-1;margin:0 8px">Arazi: Terrain Tiles (SRTM, GMTED2010, ETOPO1)</p>','')
r("<div class=\"hrt ${login?'gir':''}\">","<div class=\"hrt ${login?'gir':''}\">${login||AZ.matches?'':`<button class=\"har\" data-dur>${st.dur?'Hareketi başlat':'Hareketi durdur'}</button>`}")
r("else if(d.git)git(d.git);","else if('dur'in d){st.dur=!st.dur;render()}\n else if(d.git)git(d.git);")
r("let st={ld:","let st={dur:false,ld:")
q=q.replace("Kobalt mavi ve lime renkli","Sakin mavi tonlu, mevsimleri değişen animasyonlu haritalı")
r("Lime rengi satırın en iyi sonucudur.","Yeşil zemin satırın en iyi sonucudur.")
r("@media(max-width:560px){","@media(max-width:560px){.hrt:not(.gir){margin-bottom:38px}.har{top:calc(100% + 4px)}")
open('q2.html','w').write(q)
b=open('bq.py').read();b=b.replace("open('q.html')","open('q2.html')").replace("map2.json","map3.json");b=re.sub(r"\.replace\('/\*ZEMIN\*/'.*?\+'\}'\)","",b);open('bq2.py','w').write(b)
