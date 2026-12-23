import re,base64
o=open('/mnt/project-files/ornek-platform/onceki/surum-2.html').read();y=open('y.html').read();h=open('p.html').read()
def cut(s,a,b): i=s.index(a);return s[i:s.index(b,i)]
R={'//DATA':cut(o,'/* ---------- uydurma ham veri','/* ikonlar: Lucide'),'//TANIM':cut(o,'/* ---------- metrik tanımları','/* ---------- hesap ve durum'),'/*MAP*/':open('map.json').read(),
'//ORTAK':re.sub(r'^const inp=.*\n','',cut(y,'/* ---------- ortak ---------- */','/* ---------- A: harita'),flags=re.M).replace('class="seg" role="group" aria-label="Rapor türü"','class="seg" role="group" aria-label="Rapor türü"'),
'//CIZGI':cut(y,'const cizgi=','const Harita='),'//ISLER':cut(y,'const IS={','const secL=')}
for k,v in R.items():
    assert h.count(k)==1,k; h=h.replace(k,v)
P='/mnt/project-files/ornek-platform/';open(P+'index.html','w').write(h)
U={'latin-ext':'U+0100-0130,U+0132-0151,U+0154-02BA,U+1E00-1E9F,U+20A0-20AB,U+20AD-20C0','latin':'U+0000-00FF,U+0131,U+0152-0153,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212'}
f=''.join("@font-face{font-family:Sora;font-weight:100 800;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}\n"%(base64.b64encode(open(f'node_modules/@fontsource-variable/sora/files/sora-{k}-wght-normal.woff2','rb').read()).decode(),u) for k,u in U.items())
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',h);assert n==1
open(P+'vendor-performans-raporu.html','w').write(s.replace('<style>','<style>\n'+f,1));print(len(h),len(s))
