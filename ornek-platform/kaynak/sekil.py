import json
s=open('arazi.py').read();exec(s[:s.index("rg=np.random")])
import contourpy
def kontur(a,x0,y0,sx,sy,mn=60):
    o=[]
    for l in contourpy.contour_generator(z=a).lines(.5):
        p=np.c_[x0+l[:,0]*sx,y0+l[:,1]*sy];A=abs(np.dot(p[:,0],np.roll(p[:,1],1))-np.dot(p[:,1],np.roll(p[:,0],1)))/2
        if A<mn:continue
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];n=max(12,int(d[-1]/4.5));t=np.linspace(0,d[-1],n,endpoint=False);p=np.c_[np.interp(t,d,p[:,0]),np.interp(t,d,p[:,1])]
        # orta noktalardan geçen yumuşak eğri
        m_=(p+np.roll(p,-1,0))/2;o.append(f'M{m_[-1][0]:.1f} {m_[-1][1]:.1f}'+''.join(f'Q{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f}' for a,b in zip(p,m_))+'Z')
    return ''.join(o)
sm=lambda a,u:N.gaussian_filter(a.astype(np.float32),(u*S*R,u*S))
land=kontur(sm(m|lake,2.6)*1.04,X0,Y0,1/S,1/S/R,90);gol=kontur(sm(lake,1.6)*1.15,X0,Y0,1/S,1/S/R,70)
il={};c0=json.load(open('map.json'))['c'];c0['Konya']=[338,442];c0['Ankara']=[404,300]
for k in d['il']:
    im=Image.new('L',(W,Hh*R));D=ImageDraw.Draw(im);D.polygon([((x-X0)*S,(y*TY-Y0)*S*R) for x,y in P[k][0]],fill=255);il[k]=kontur(sm(np.asarray(im)>0,2.2),X0,Y0,1/S,1/S/R)
cc={k:[v[0],round(v[1]*TY,1)] for k,v in c0.items()}
def bos(x,y,p=0):
    for bx,by in cc.values():
        if abs(x-bx)<34+p and by-34<y<by+34+p:return False
        if abs(x-bx)<17+p and by-70<y<by:return False
    return True
at=lambda a,x,y:a[min(Hh*R-1,max(0,int((y-Y0)*S*R))),min(W-1,max(0,int((x-X0)*S)))]
ic=N.distance_transform_edt(m,sampling=(1/S/R,1/S));rel=N.gaussian_filter(elev,(24,16));rg=np.random.default_rng(8)
D_=[];pk=N.maximum_filter(rel,(60,60))==rel;ys,xs=np.nonzero(pk&m&(rel>900));cand=sorted([(rel[y,x],X0+x/S,Y0+y/S/R) for y,x in zip(ys,xs)],reverse=True)
for e,x,y in cand:
    w=22+e/3000*22
    if at(ic,x,y)>10 and bos(x,y,w/2) and all(abs(x-a)>(w+b)*.62 or abs(y-c)>17 for a,c,b,_ in D_):D_.append((round(x),round(y,1),round(w),int(e>2050)))
    if len(D_)>=34:break
dS=N.distance_transform_edt(~sea,sampling=(1/S/R/TY,1/S));A_=[]
for _ in range(9000):
    x=rg.uniform(30,1025);y=rg.uniform(100,430)
    if not at(m,x,y) or at(ic,x,y)<7 or not bos(x,y,3):continue
    w=np.exp(-at(dS,x,y)/45)*(1.3 if y<230 else .9)
    if rg.random()>w*.9+.05 or any(abs(x-a)<11 and abs(y-c)<7 for a,c,_ in A_) or any(abs(x-a)<w_*.55+5 and -w_*.7<y-c<5 for a,c,w_,_ in D_):continue
    A_.append((round(x),round(y,1),int(y<215 and rg.random()<.6)))
    if len(A_)>=120:break
print(len(land),len(gol),{k:len(v) for k,v in il.items()},len(D_),len(A_),cc)
json.dump({'land':land,'gol':gol,'il':il,'c':cc,'dag':D_,'agac':A_},open('map3.json','w'),ensure_ascii=False,separators=(',',':'))
