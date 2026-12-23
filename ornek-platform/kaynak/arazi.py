import numpy as np,json,re,sys
from PIL import Image,ImageDraw
from scipy import ndimage as N
src=open('fit.py').read();exec(src[src.index("d=json.load"):src.index("P=[q")].replace("S=2","S=2"));P={'land':polys(d['land']),**{k:polys(v) for k,v in d['il'].items()}}
def F(v):x,y=(v[...,0]-525)/500,(v[...,1]-365)/220;return np.stack([np.ones(x.shape),x,y,x*x,x*y,y*y,x**3,x*x*y,x*y*y,y**3],-1)
C=np.load('C.npy');H=np.load('dem.npy');TY=.74;S=2;X0,X1,Y0,Y1=-30,1090,20,486 # ekran birimi
W=(X1-X0)*S;Hh=(Y1-Y0)*S;R=2 # satır örnekleme
rows=np.arange(Hh*R);gx,gy=np.meshgrid(X0+(np.arange(W)+.5)/S,(Y0+(rows+.5)/S/R)/TY)
G=F(np.stack([gx,gy],-1).astype(np.float32))@C;elev=N.map_coordinates(N.gaussian_filter(H,.6),[G[...,1],G[...,0]],order=1,mode='nearest').astype(np.float32)
im=Image.new('L',(W,Hh*R));D=ImageDraw.Draw(im)
for q in sum(P.values(),[]):D.polygon([((x-X0)*S,(y*TY-Y0)*S*R) for x,y in q],fill=255,outline=255)
m=N.binary_closing(np.asarray(im)>0,iterations=2);h,n=N.label(~m);ar=N.sum(~m,h,range(n+1));fill=(ar<900)[h]&~m;m|=fill
lake=(~m)&(h!=h[0,0]);cc=N.find_objects(h);
for k in range(1,n+1):  # Marmara deniz, kalan büyük boşluklar göl
    if k!=h[0,0] and ar[k]>30000:lake[h==k]=False
sea=~m&~lake;elev=np.where(m|lake,np.maximum(elev,0),0)
es=N.gaussian_filter(elev,(2.2*R/2,1.6));K=26/3000;disp=es*K*(m|lake)
rg=np.random.default_rng(4)
def noise(s,a=1):
    z=N.gaussian_filter(rg.standard_normal((Hh*R//2,W//2)),(s*R/2/2*TY,s/2),mode='wrap');z=N.zoom(z,2,order=1)[:Hh*R,:W];return (z/z.std()*a).astype(np.float32)
n1,n2,n3,sp=noise(14),noise(4),noise(1.6),rg.standard_normal((Hh*R,W)).astype(np.float32)
dS=N.distance_transform_edt(~sea,sampling=(1/S/R/TY,1/S));dL=N.distance_transform_edt(~m,sampling=(1/S/R/TY,1/S)) # birim
gyv,gxv=np.gradient(es);gyv=gyv*S*R*TY;gxv=gxv*S;Z=1/115.
nz=1/np.sqrt(1+(gxv*Z)**2+(gyv*Z)**2);lx,ly,lz=-.52,-.52,.68;shade=(-gxv*Z*lx-gyv*Z*ly+lz)*nz;slope=1-nz
ao=np.clip((es-N.gaussian_filter(es,(18,12)))/500,-1,1)
lat=gy;north=np.clip((330-lat)/120,0,1);wet=np.exp(-dS/42);east=np.clip((gx-620)/250,0,1)
forest=np.clip(wet*(.55+1.1*north)+.16*n1+.12*n2-.12-np.clip((elev-1900)/500,0,1.2)-.6*(elev<60),0,1);forest=np.clip((forest-.28)*2.6,0,1)
steppe=np.clip(1-wet*1.5+.12*n1,0,1)*np.clip(1-forest,0,1)
rock=np.clip((elev-1900+250*n2)/900,0,1)*.7+np.clip(slope*2.2-.55,0,.6)
c=lambda *a:np.array(a,np.float32);mix=lambda a,b,t:a+(b-a)*np.clip(t,0,1)[...,None]
def zemin(s):
    if s=='ilk':low,st,fo,fo2,rk,sl=c(118,186,72),c(158,196,92),c(52,124,58),c(84,154,62),c(150,140,116),2250
    if s=='yaz':low,st,fo,fo2,rk,sl=c(150,172,82),c(214,190,122),c(56,108,56),c(92,132,62),c(172,150,118),3500
    if s=='son':low,st,fo,fo2,rk,sl=c(176,158,84),c(204,164,102),c(196,104,38),c(222,158,52),c(160,136,108),2500
    if s=='kis':low,st,fo,fo2,rk,sl=c(226,234,240),c(240,244,250),c(120,146,150),c(176,194,200),c(190,200,214),-1
    o=mix(np.broadcast_to(low,(*elev.shape,3)),st,steppe);o=o*(1+.035*n1+.03*n2)[...,None]
    f=mix(np.broadcast_to(fo,o.shape),fo2,.5+.35*n3+.25*sp)
    if s=='son':f=mix(f,c(88,106,58),np.clip(.35+.5*n2+np.clip((elev-900)/900,0,.4),0,.8))
    o=mix(o,f*(1+.10*n3)[...,None],forest*(.92 if s!='kis' else .62));o=mix(o,rk*(1+.08*n3)[...,None],rock*(1 if s!='kis' else .45))
    if s=='ilk': # çiçek tarlaları
        fl=np.clip(n2*1.2-.75,0,1)*(sp>.35)*(1-forest)*(elev<1700);pk=n1>0;o=mix(o,np.where(pk[...,None],c(238,96,120),c(250,214,70)),fl*.95)
    if s=='son':o=mix(o,c(214,120,46),np.clip(n3*.6-.5,0,.5)*(1-forest))
    if s=='kis': # ılık kıyılarda kar incelir
        th=np.clip(wet*1.25-elev/420-.45*north+.22*n2-.25,0,1)*np.clip((lat-250)/120,0,1);o=mix(o,c(166,178,128)*(1+.05*n3)[...,None],th*.75)
    else:o=mix(o,c(250,252,255),np.clip((elev+180*n2+150*n3-sl)/260,0,1)*(.95))
    o=mix(o,c(232,214,164) if s!='kis' else c(214,214,204),np.clip(1.3-dS/1.1,0,.75)*(elev<90))
    k=shade/lz;wm=np.clip(k,0,2)[...,None]
    amb=c(.60,.68,.86) if s=='kis' else c(.50,.54,.62);sun=c(.44,.38,.24) if s=='kis' else c(.56,.50,.40)
    o=o*(amb+sun*wm)*(1+.16*ao)[...,None];return np.clip(o,0,255)
def deniz(s):
    dp,md,sh={'ilk':(c(18,70,214),c(28,122,206),c(110,212,214)),'yaz':(c(16,74,218),c(20,138,214),c(118,226,218)),'son':(c(20,62,190),c(34,104,176),c(120,186,190)),'kis':(c(26,62,176),c(58,104,164),c(158,196,212))}[s]
    o=mix(np.broadcast_to(dp,(*elev.shape,3)),md,np.exp(-dL/34));o=mix(o,sh,np.exp(-dL/5.5)*.85)
    wv=N.gaussian_filter(sp,(1.1*R,5));wv/=wv.std();o=o+(wv*4.2+n1*2.5)[...,None]*c(.7,1,1.1)
    o=mix(o,c(255,255,255),np.clip(1.15-np.abs(dL-.7)/.55,0,1)*.75);o=mix(o,c(255,255,255),np.clip(1-np.abs(dL-3.4-.5*n2)/.45,0,1)*.22)
    # güneydoğuya düşen kıyı gölgesi
    gol=N.gaussian_filter(N.shift(m.astype(np.float32),(10*R/2,5),order=0),(3*R/2,3));return np.clip(o*(1-.32*gol*(~m))[...,None],0,255)
def ciz(s):
    sr=deniz(s);col=np.where(m[...,None],zemin(s),sr);g=c(78,150,196) if s!='kis' else c(176,206,226)
    col=np.where(lake[...,None],g*(1+.02*n1)[...,None],col)
    out=sr[::R].copy()*.5+sr[1::R]*.5;xs=np.arange(W)
    for j in range(Hh*R):
        r=m[j]|lake[j]
        if not r.any():continue
        x=xs[r];t=j/R-disp[j][r];t0=np.floor(t).astype(int);cj=col[j][r]
        for k in range(3):
            y=t0+k;ok=(y>=0)&(y<Hh)&(y<=j/R+1);out[y[ok],x[ok]]=cj[ok]
    # kenarlar sayfa rengine erir
    ex=np.minimum(np.arange(W),np.arange(W)[::-1])/S;ey=np.minimum(np.arange(Hh),np.arange(Hh)[::-1])/S
    a=np.minimum(np.clip(ex/60,0,1)[None],np.clip(ey/50,0,1)[:,None]);u=np.clip((dL[::R]-26)/74,0,1);a=a*(1-u*u*(3-2*u));a=a*a*(3-2*a)
    return Image.fromarray(np.dstack([out,a*255]).round().astype('uint8'),'RGBA')
T=['kis','ilk','yaz','son'];tot=0
for s in T:
    i=ciz(s);i.save(f'z_{s}.webp',quality=70,method=6,alpha_quality=60);import os;print(s,os.path.getsize(f'z_{s}.webp'))
    b=Image.new('RGBA',i.size,(21,53,217,255));b.alpha_composite(i);b.convert('RGB').save(f'z_{s}.png')
# il sınırları ve sütun ayakları, araziyle birlikte yükselir
def yk(x,y):
    j=np.clip(((np.asarray(y)*TY-Y0)*S*R).astype(int),0,Hh*R-1);i=np.clip(((np.asarray(x)-X0)*S).astype(int),0,W-1);return disp[j,i]/S
il={}
for k in d['il']:
    q=P[k][0];pt=[]
    for a,b in zip(q,np.roll(q,-1,0)):
        nn=max(1,int(np.hypot(*(b-a))/3));pt+= [a+(b-a)*t/nn for t in range(nn)]
    pt=np.array(pt);y=pt[:,1]*TY-yk(pt[:,0],pt[:,1]);il[k]='M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in zip(pt[:,0],y))+'Z'
cc={k:list(v) for k,v in d['c'].items()};cc['Konya']=[338,442];cc['Ankara']=[404,300]
json.dump({'il':il,'c':{k:[v[0],round(float(v[1]*TY-yk([v[0]],[v[1]])[0]),1)] for k,v in cc.items()}},open('map2.json','w'),ensure_ascii=False)
