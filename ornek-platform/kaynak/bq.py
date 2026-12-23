import base64,re
P='/mnt/project-files/ornek-platform/';h=open('q.html').read().replace('/*MAP*/',open('map2.json').read()).replace('/*ZEMIN*/','{'+','.join(k+':"'+base64.b64encode(open(f'z_{k}.webp','rb').read()).decode()+'"' for k in ['kis','ilk','yaz','son'])+'}');open(P+'index.html','w').write(h)
o=open('bp.py').read();exec(o[o.index("U={"):o.index("s,n=re.subn")])
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',h);assert n==1
open(P+'vendor-performans-raporu.html','w').write(s.replace('<style>','<style>\n'+f,1));print(len(h),len(s))
