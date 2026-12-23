import base64,re
P='/mnt/project-files/ornek-platform/';h=open('q2.html').read().replace('/*MAP*/',open('map3.json').read());open(P+'index.html','w').write(h)
o=open('bp.py').read();exec(o[o.index("U={"):o.index("s,n=re.subn")])
s,n=re.subn(r'<link rel="stylesheet" href="https://fonts[^>]*>\n','',h);assert n==1
open(P+'vendor-performans-raporu.html','w').write(s.replace('<style>','<style>\n'+f,1));print(len(h),len(s))
